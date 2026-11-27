"""Local Academy voice integration, implemented with Codex.

Vosk's chunk/result/final-result pattern follows the authorized Ringo
voice/adapters_vosk.py snapshot 76090800dd74a3f131f079374305b3141a2234b1.
Academy adds separate locale models and a fresh recognizer per recording.
"""

import asyncio
import io
import json
import shutil
import subprocess
import sys
import wave
from array import array
from collections.abc import Awaitable, Callable
from contextlib import suppress
from functools import lru_cache
from importlib.util import find_spec
from pathlib import Path

VOICE_DATA = Path(__file__).resolve().parents[2] / "data" / "voice"
RATE = 16_000
MAX_PCM = RATE * 2 * 15
PIPER_VOICES = {"en": ("en_US-ljspeech-medium", 22_050), "es": ("es_ES-carlfm-x_low", RATE)}
VOSK_MODELS = {"en": "vosk-model-small-en-us-0.15", "es": "vosk-model-small-es-0.42"}


class VoiceUnavailable(RuntimeError):
    pass


def bounded_wav(raw: bytes, rate: int) -> bytes:
    if not raw or len(raw) % 2 or len(raw) > rate * 2 * 120:
        raise VoiceUnavailable("Invalid synthesized audio")
    samples = array("h")
    samples.frombytes(raw)
    if sys.byteorder != "little":
        samples.byteswap()
    peak = max(abs(sample) for sample in samples)
    if peak == 0:
        raise VoiceUnavailable("Synthesized silence")
    if peak > 23_000:
        samples = array("h", (round(sample * (23_000 / peak)) for sample in samples))
    if sys.byteorder != "little":
        samples.byteswap()
    output = io.BytesIO()
    with wave.open(output, "wb") as audio:
        audio.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        audio.writeframes(samples.tobytes())
    return output.getvalue()


def synthesize_reply(reply: str, language: str) -> bytes:
    name, rate = PIPER_VOICES[language]
    model = VOICE_DATA / "piper" / f"{name}.onnx"
    executable = shutil.which("piper")
    if not executable or not model.is_file() or not model.with_suffix(".onnx.json").is_file():
        raise VoiceUnavailable("Piper voice unavailable")
    # A known local model, bounded text via stdin, and no shell or host playback.
    command = [
        executable, "--model", str(model), "--output-raw", "--length-scale",
        "1.10" if language == "es" else "1.06", "--sentence-silence", "0.28",
        "--noise-scale", "0.60", "--noise-w-scale", "0.70", "--volume", "0.70",
    ]
    try:
        result = subprocess.run(  # noqa: S603
            command, input=reply.encode(), capture_output=True, check=True, timeout=25,
        )
    except (OSError, subprocess.SubprocessError) as error:
        raise VoiceUnavailable("Piper could not synthesize the reply") from error
    return bounded_wav(result.stdout, rate)


async def play_host(wav: bytes, disconnected: Callable[[], Awaitable[bool]]) -> bool:
    player = shutil.which("pw-play")
    if not player:
        return False
    with wave.open(io.BytesIO(wav), "rb") as audio:
        rate = audio.getframerate()
        pcm = audio.readframes(audio.getnframes())
    if await disconnected():
        return True
    try:
        process = await asyncio.create_subprocess_exec(
            player, "--rate", str(rate), "--channels", "1", "--format", "s16", "-",
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.DEVNULL,
            stderr=asyncio.subprocess.DEVNULL,
        )
    except OSError as error:
        raise VoiceUnavailable("PipeWire playback unavailable") from error
    playing = asyncio.create_task(process.communicate(pcm))
    try:
        async with asyncio.timeout(len(pcm) / (rate * 2) + 5):
            while not playing.done():
                if await disconnected():
                    return True
                await asyncio.wait({playing}, timeout=0.15)
            await playing
            if process.returncode != 0:
                raise VoiceUnavailable("PipeWire playback failed")
            return True
    except TimeoutError as error:
        raise VoiceUnavailable("PipeWire playback timed out") from error
    finally:
        if process.returncode is None:
            with suppress(ProcessLookupError):
                process.kill()
        await playing


def dictation_available(language: str) -> bool:
    folder = VOICE_DATA / "vosk" / VOSK_MODELS[language]
    return find_spec("vosk") is not None and (folder / "am" / "final.mdl").is_file()


@lru_cache(maxsize=2)
def _vosk_model(language: str):
    if not dictation_available(language):
        raise VoiceUnavailable("Local dictation model unavailable")
    from vosk import Model, SetLogLevel

    SetLogLevel(-1)
    return Model(str(VOICE_DATA / "vosk" / VOSK_MODELS[language]))


def transcribe_pcm(pcm: bytes, language: str) -> str:
    try:
        from vosk import KaldiRecognizer

        recognizer = KaldiRecognizer(_vosk_model(language), RATE)
        phrases = []
        for offset in range(0, len(pcm), 8000):
            if recognizer.AcceptWaveform(pcm[offset:offset + 8000]):
                phrases.append(json.loads(recognizer.Result()).get("text", ""))
        phrases.append(json.loads(recognizer.FinalResult()).get("text", ""))
        return " ".join(phrase for phrase in phrases if phrase)
    except (ImportError, OSError, ValueError, RuntimeError) as error:
        raise VoiceUnavailable("Local dictation failed") from error
