import { ref, onUnmounted } from 'vue'

function downsampleBuffer(source, sourceRate, targetRate) {
  if (targetRate >= sourceRate) return source
  const ratio = sourceRate / targetRate
  const length = Math.round(source.length / ratio)
  const result = new Float32Array(length)
  let offsetResult = 0
  let offsetSource = 0
  while (offsetResult < result.length) {
    const nextOffsetSource = Math.round((offsetResult + 1) * ratio)
    let accum = 0
    let count = 0
    for (let i = offsetSource; i < nextOffsetSource && i < source.length; i += 1) {
      accum += source[i]
      count += 1
    }
    result[offsetResult] = count ? accum / count : 0
    offsetResult += 1
    offsetSource = nextOffsetSource
  }
  return result
}

function floatTo16BitPCM(float32Array) {
  const pcm = new Int16Array(float32Array.length)
  for (let i = 0; i < float32Array.length; i += 1) {
    const sample = Math.max(-1, Math.min(1, float32Array[i]))
    pcm[i] = sample < 0 ? sample * 0x8000 : sample * 0x7fff
  }
  return pcm
}

function concatFloat32(chunks, totalLength) {
  const result = new Float32Array(totalLength)
  let offset = 0
  for (const chunk of chunks) {
    result.set(chunk, offset)
    offset += chunk.length
  }
  return result
}

function pcm16ToBase64(pcm16Array) {
  const bytes = new Uint8Array(pcm16Array.buffer)
  let binary = ''
  const chunkSize = 0x8000
  for (let i = 0; i < bytes.length; i += chunkSize) {
    binary += String.fromCharCode(...bytes.subarray(i, i + chunkSize))
  }
  return btoa(binary)
}

export function useAudioRecorder({
  targetSampleRate = 16000,
  silenceThreshold = 0.012,
  silenceDurationMs = 1800,
  minRecordMs = 1200,
  onSilenceStop,
  onLevel,
  onChunk,
} = {}) {
  const supported =
    typeof window !== 'undefined' &&
    !!window.MediaStream &&
    !!(window.AudioContext || window.webkitAudioContext) &&
    !!navigator.mediaDevices?.getUserMedia
  const recording = ref(false)
  const errorText = ref('')
  const currentLevel = ref(0)
  const durationMs = ref(0)

  let mediaStream = null
  let audioContext = null
  let sourceNode = null
  let processorNode = null
  let chunks = []
  let totalLength = 0
  let sourceSampleRate = 44100
  let startedAt = 0
  let silenceSince = 0
  let stopping = false

  const cleanup = async () => {
    try {
      processorNode?.disconnect?.()
    } catch (_) {}
    try {
      sourceNode?.disconnect?.()
    } catch (_) {}
    if (mediaStream) {
      mediaStream.getTracks().forEach((track) => track.stop())
    }
    if (audioContext && audioContext.state !== 'closed') {
      await audioContext.close().catch(() => {})
    }
    mediaStream = null
    audioContext = null
    sourceNode = null
    processorNode = null
    chunks = []
    totalLength = 0
    sourceSampleRate = 44100
    currentLevel.value = 0
    durationMs.value = 0
    startedAt = 0
    silenceSince = 0
    stopping = false
    recording.value = false
  }

  const start = async () => {
    if (!supported) {
      errorText.value = '当前浏览器不支持麦克风录音，请改用文本输入。'
      return false
    }
    await cleanup()
    try {
      mediaStream = await navigator.mediaDevices.getUserMedia({
        audio: {
          channelCount: 1,
          echoCancellation: true,
          noiseSuppression: true,
          autoGainControl: true,
        },
        video: false,
      })
      const AudioCtx = window.AudioContext || window.webkitAudioContext
      audioContext = new AudioCtx()
      if (audioContext.state === 'suspended') {
        await audioContext.resume().catch(() => {})
      }
      sourceSampleRate = audioContext.sampleRate || 44100
      sourceNode = audioContext.createMediaStreamSource(mediaStream)
      processorNode = audioContext.createScriptProcessor(4096, 1, 1)
      chunks = []
      totalLength = 0
      startedAt = Date.now()
      silenceSince = 0
      processorNode.onaudioprocess = (event) => {
        const input = event.inputBuffer.getChannelData(0)
        const copy = new Float32Array(input.length)
        copy.set(input)
        chunks.push(copy)
        totalLength += copy.length
        const downsampledChunk = downsampleBuffer(copy, sourceSampleRate, targetSampleRate)
        const pcm16Chunk = floatTo16BitPCM(downsampledChunk)
        if (pcm16Chunk.length && typeof onChunk === 'function') {
          onChunk({
            pcm16Buffer: pcm16Chunk.buffer.slice(0),
            pcmByteLength: pcm16Chunk.byteLength,
            sampleRate: targetSampleRate,
            durationMs: durationMs.value,
          })
        }
        let sumSquares = 0
        for (let i = 0; i < input.length; i += 1) {
          sumSquares += input[i] * input[i]
        }
        const rms = Math.sqrt(sumSquares / Math.max(1, input.length))
        currentLevel.value = rms
        durationMs.value = Date.now() - startedAt
        if (typeof onLevel === 'function') {
          onLevel({
            level: rms,
            durationMs: durationMs.value,
          })
        }
        if (durationMs.value < minRecordMs || stopping) return
        if (rms >= silenceThreshold) {
          silenceSince = 0
          return
        }
        if (!silenceSince) {
          silenceSince = Date.now()
          return
        }
        if (Date.now() - silenceSince >= silenceDurationMs) {
          stopping = true
          if (typeof onSilenceStop === 'function') {
            onSilenceStop({
              durationMs: durationMs.value,
              level: rms,
            })
          }
        }
      }
      sourceNode.connect(processorNode)
      processorNode.connect(audioContext.destination)
      recording.value = true
      errorText.value = ''
      return true
    } catch (error) {
      errorText.value = error?.name === 'NotAllowedError'
        ? '麦克风权限被拒绝，请在浏览器地址栏允许录音权限。'
        : (error?.message || '麦克风启动失败')
      await cleanup()
      return false
    }
  }

  const stop = async () => {
    if (!recording.value) return null
    stopping = true
    const localChunks = chunks
    const localLength = totalLength
    const localSampleRate = sourceSampleRate
    const localDurationMs = durationMs.value
    await cleanup()
    if (!localChunks.length || !localLength) return null
    const merged = concatFloat32(localChunks, localLength)
    const downsampled = downsampleBuffer(merged, localSampleRate, targetSampleRate)
    const pcm16 = floatTo16BitPCM(downsampled)
    return {
      pcm16leBase64: pcm16ToBase64(pcm16),
      sampleRate: targetSampleRate,
      durationMs: localDurationMs || Math.round((downsampled.length / targetSampleRate) * 1000),
      pcmByteLength: pcm16.byteLength,
    }
  }

  onUnmounted(() => {
    cleanup()
  })

  return {
    supported,
    recording,
    errorText,
    currentLevel,
    durationMs,
    start,
    stop,
    cleanup,
  }
}
