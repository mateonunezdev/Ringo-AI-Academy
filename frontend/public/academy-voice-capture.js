// Codex authored this local microphone tap. Its output channels remain silent.
/* global AudioWorkletProcessor, registerProcessor */
class AcademyVoiceCapture extends AudioWorkletProcessor {
  process(inputs) {
    const channel = inputs[0]?.[0]
    if (channel?.length) {
      const samples = channel.slice()
      this.port.postMessage(samples, [samples.buffer])
    }
    return true
  }
}

registerProcessor('academy-voice-capture', AcademyVoiceCapture)
