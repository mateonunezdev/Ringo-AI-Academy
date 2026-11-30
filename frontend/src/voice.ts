// Codex implemented bounded browser capture, local decoding, and single-player audio.
import { useEffect, useRef, useState } from 'react'

import type { AcademyApi, Language } from './api'
import type { Copy } from './copy'

const captureSeconds = 15
const pcmRate = 16_000

type VoiceCopy = Pick<
  Copy,
  | 'voiceUnavailable'
  | 'voiceChecking'
  | 'voiceActive'
  | 'voiceNoResult'
  | 'voiceReady'
  | 'voiceError'
  | 'voiceDenied'
  | 'voiceCanceled'
  | 'voiceDecoding'
  | 'reading'
  | 'readEnded'
  | 'readError'
  | 'readBusy'
>

async function pcm16(chunks: Float32Array[], frames: number, rate: number) {
  const length = Math.min(pcmRate * captureSeconds, Math.floor(frames * pcmRate / rate))
  if (length < pcmRate / 5) return null
  const context = new OfflineAudioContext(1, length, pcmRate)
  const recording = context.createBuffer(1, frames, rate)
  const channel = recording.getChannelData(0)
  let offset = 0
  for (const chunk of chunks) {
    channel.set(chunk, offset)
    offset += chunk.length
  }
  const source = context.createBufferSource()
  source.buffer = recording
  source.connect(context.destination)
  source.start()
  const samples = (await context.startRendering()).getChannelData(0)
  const pcm = new DataView(new ArrayBuffer(length * 2))
  let peak = 0
  samples.forEach((sample, index) => {
    const bounded = Math.max(-1, Math.min(1, sample))
    pcm.setInt16(index * 2, Math.round(bounded * 32767), true)
    peak = Math.max(peak, Math.abs(bounded))
  })
  console.info(`[Academy voice] capture samples=${length} peak=${peak.toFixed(4)}`)
  return pcm.buffer
}

export function useVoice(api: AcademyApi, language: Language, copy: VoiceCopy,
  onTranscript: (text: string) => void) {
  const [status, setStatus] = useState('')
  const [dictating, setDictating] = useState(false)
  const [capturing, setCapturing] = useState(false)
  const [reading, setReading] = useState(false)
  const capture = useRef<{ cancel: () => void; finish: () => void } | null>(null)
  const playback = useRef<(() => void) | null>(null)

  useEffect(() => {
    function stop() {
      capture.current?.cancel()
      playback.current?.()
    }
    window.addEventListener('pagehide', stop)
    return () => {
      window.removeEventListener('pagehide', stop)
      stop()
    }
  }, [])

  async function start() {
    if (capture.current || playback.current) return
    if (!navigator.mediaDevices?.getUserMedia || !window.AudioWorkletNode || !window.AudioContext) {
      setStatus(copy.voiceUnavailable)
      return
    }
    const controller = new AbortController()
    let stream: MediaStream | undefined
    let context: AudioContext | undefined
    let node: AudioWorkletNode | undefined
    let frames = 0
    let chunks: Float32Array[] = []
    let timer: number | undefined
    let finishing = false

    function closeInput() {
      window.clearTimeout(timer)
      if (node) {
        node.port.onmessage = null
        node.port.close()
        node.disconnect()
        node = undefined
      }
      stream?.getTracks().forEach((track) => track.stop())
      if (context && context.state !== 'closed') void context.close()
      context = undefined
      setCapturing(false)
    }
    function end(status: string) {
      if (capture.current !== session) return
      capture.current = null
      controller.abort()
      closeInput()
      chunks = []
      setDictating(false)
      setStatus(status)
    }
    async function finish() {
      if (finishing || !context || capture.current !== session) return
      finishing = true
      const rate = context.sampleRate
      closeInput()
      setStatus(copy.voiceDecoding)
      timer = window.setTimeout(() => end(copy.voiceError), 20_000)
      try {
        const pcm = await pcm16(chunks, frames, rate)
        chunks = []
        if (controller.signal.aborted) return
        const text = pcm && await api.transcribeAudio(language, pcm, controller.signal)
        if (controller.signal.aborted) return
        if (text) onTranscript(text)
        end(text ? copy.voiceReady : copy.voiceNoResult)
      } catch {
        end(copy.voiceError)
      }
    }
    const session = { cancel: () => end(copy.voiceCanceled), finish: () => void finish() }
    capture.current = session
    setDictating(true)
    setStatus(copy.voiceChecking)
    timer = window.setTimeout(() => end(copy.voiceUnavailable), 15_000)
    try {
      if (!await api.dictationAvailable(language, controller.signal)) {
        end(copy.voiceUnavailable)
        return
      }
      if (controller.signal.aborted) return
      stream = await navigator.mediaDevices.getUserMedia({
        audio: { channelCount: 1, echoCancellation: false, noiseSuppression: false },
      })
      if (controller.signal.aborted) {
        stream.getTracks().forEach((track) => track.stop())
        return
      }
      context = new AudioContext()
      await context.audioWorklet.addModule('/academy-voice-capture.js')
      if (controller.signal.aborted) return
      node = new AudioWorkletNode(context, 'academy-voice-capture', {
        channelCount: 1,
        channelCountMode: 'explicit',
      })
      const maxFrames = context.sampleRate * captureSeconds
      node.port.onmessage = (event: MessageEvent<Float32Array>) => {
        if (finishing || controller.signal.aborted) return
        const slice = event.data.subarray(0, maxFrames - frames)
        chunks.push(slice)
        frames += slice.length
        if (frames >= maxFrames) void finish()
      }
      stream.getAudioTracks().forEach((track) => {
        track.addEventListener('ended', () => end(copy.voiceError), { once: true })
      })
      node.onprocessorerror = () => end(copy.voiceError)
      context.createMediaStreamSource(stream).connect(node).connect(context.destination)
      await context.resume()
      if (controller.signal.aborted) return
      window.clearTimeout(timer)
      timer = window.setTimeout(() => void finish(), captureSeconds * 1000)
      setCapturing(true)
      setStatus(copy.voiceActive)
    } catch (error) {
      end(error instanceof DOMException && error.name === 'NotAllowedError'
        ? copy.voiceDenied : copy.voiceError)
    }
  }

  function playAudio(
    load: (signal: AbortSignal) => Promise<Blob | null>,
    startStatus: string,
  ): Promise<boolean> {
    if (playback.current || capture.current) return Promise.resolve(false)
    const controller = new AbortController()
    let player: HTMLAudioElement | undefined
    let url: string | undefined
    let timer: number | undefined
    return new Promise<boolean>((resolve) => {
      let settled = false
      function finish(status: string, completed: boolean) {
        if (settled) return
        settled = true
        playback.current = null
        controller.abort()
        window.clearTimeout(timer)
        if (player) {
          player.onended = null
          player.onerror = null
          player.pause()
        }
        if (url) URL.revokeObjectURL(url)
        setReading(false)
        setStatus(status)
        resolve(completed)
      }
      const cancel = () => finish('', false)
      playback.current = cancel
      setReading(true)
      setStatus(startStatus)
      async function play() {
        try {
          const wav = await load(controller.signal)
          if (controller.signal.aborted) return
          if (!wav) {
            finish(copy.readEnded, true)
            return
          }
          url = URL.createObjectURL(wav)
          player = new Audio(url)
          player.onended = () => finish(copy.readEnded, true)
          player.onerror = () => finish(copy.readError, false)
          await player.play()
          if (controller.signal.aborted) return
          window.clearTimeout(timer)
          timer = window.setTimeout(() => finish(copy.readError, false), 45_000)
        } catch {
          if (!controller.signal.aborted) finish(copy.readError, false)
        }
      }
      if (navigator.locks) {
        void navigator.locks.request('academy-tutor-audio', { ifAvailable: true }, async (lock) => {
          if (lock) await play()
          else finish(copy.readBusy, false)
        })
      } else {
        void play()
      }
    })
  }

  function read(reply: string) {
    return playAudio(
      (signal) => api.readTutorReplyLocally(reply, signal),
      copy.reading,
    )
  }

  function readText(text: string, textLanguage: Language = language) {
    return playAudio(
      (signal) => api.readText(text, textLanguage, signal),
      copy.reading,
    )
  }

  return {
    status, dictating, capturing, reading, start, read, readText,
    finish: () => capture.current?.finish(),
    cancel: () => capture.current?.cancel(),
    stopReading: () => playback.current?.(),
  }
}
