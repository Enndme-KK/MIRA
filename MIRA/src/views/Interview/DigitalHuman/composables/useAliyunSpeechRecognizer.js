import { ref, onUnmounted } from 'vue'

function createHexId() {
  const bytes = new Uint8Array(16)
  if (typeof crypto !== 'undefined' && crypto.getRandomValues) {
    crypto.getRandomValues(bytes)
  } else {
    for (let i = 0; i < bytes.length; i += 1) {
      bytes[i] = Math.floor(Math.random() * 256)
    }
  }
  return Array.from(bytes, (value) => value.toString(16).padStart(2, '0')).join('')
}

export function useAliyunSpeechRecognizer({
  sampleRate = 16000,
  onInterimText,
  onFinalText,
  onStateChange,
  getTokenBundle,
} = {}) {
  const supported = ref(typeof window !== 'undefined' && typeof WebSocket !== 'undefined')
  const listening = ref(false)
  const errorText = ref('')
  const statusText = ref(supported.value ? '阿里云实时识别待启动' : '当前浏览器不支持 WebSocket')

  let socket = null
  let taskId = ''
  let started = false
  let manuallyStopping = false
  let pendingChunks = []
  let currentAppKey = ''

  const emitState = (extra = {}) => {
    if (typeof onStateChange === 'function') {
      onStateChange({
        listening: listening.value,
        started,
        ...extra,
      })
    }
  }

  const flushPendingChunks = () => {
    if (!socket || socket.readyState !== WebSocket.OPEN || !started || !pendingChunks.length) return
    pendingChunks.forEach((chunk) => socket.send(chunk))
    pendingChunks = []
  }

  const closeSocket = () => {
    const ws = socket
    socket = null
    if (!ws) return
    ws.onopen = null
    ws.onmessage = null
    ws.onerror = null
    ws.onclose = null
    try {
      if (ws.readyState === WebSocket.OPEN || ws.readyState === WebSocket.CONNECTING) {
        ws.close()
      }
    } catch (_) {
      // noop
    }
  }

  const resetState = () => {
    started = false
    listening.value = false
    pendingChunks = []
  }

  const handleServerMessage = (message) => {
    let parsed = null
    try {
      parsed = JSON.parse(message?.data || '{}')
    } catch (_) {
      return
    }
    const header = parsed.header || {}
    const payload = parsed.payload || {}
    const eventName = String(header.name || '')
    const status = Number(header.status || 0)
    const statusMessage = String(header.status_message || '')

    if (status && status !== 20000000) {
      errorText.value = statusMessage || `阿里云识别失败：${status}`
      statusText.value = errorText.value
      resetState()
      emitState({ error: errorText.value, status })
      closeSocket()
      return
    }

    if (eventName === 'TranscriptionStarted') {
      started = true
      listening.value = true
      statusText.value = '阿里云实时识别已连接，请开始说话'
      flushPendingChunks()
      emitState({ started: true })
      return
    }

    if (eventName === 'TranscriptionResultChanged') {
      const text = String(payload.result || '').trim()
      if (text && typeof onInterimText === 'function') {
        onInterimText(text, payload)
      }
      statusText.value = text || '识别中'
      return
    }

    if (eventName === 'SentenceEnd') {
      const text = String(payload.result || '').trim()
      if (text && typeof onFinalText === 'function') {
        onFinalText(text, payload)
      }
      statusText.value = text || '本句识别完成'
      return
    }

    if (eventName === 'TranscriptionCompleted') {
      statusText.value = '阿里云实时识别已完成'
      resetState()
      emitState({ completed: true })
      closeSocket()
    }
  }

  const start = async () => {
    if (!supported.value) {
      errorText.value = '当前浏览器不支持 WebSocket，请改用文本输入。'
      statusText.value = errorText.value
      return false
    }
    if (socket || listening.value) return true
    manuallyStopping = false
    errorText.value = ''
    statusText.value = '正在获取阿里云识别凭证...'

    const bundle = await getTokenBundle?.()
    const token = String(bundle?.token || '').trim()
    const appKey = String(bundle?.app_key || '').trim()
    const wsUrl = String(bundle?.ws_url || '').trim()
    if (!token || !appKey || !wsUrl) {
      throw new Error('阿里云识别凭证不完整，请检查后端配置。')
    }

    taskId = createHexId()
    currentAppKey = appKey
    const url = `${wsUrl}?token=${encodeURIComponent(token)}`

    await new Promise((resolve, reject) => {
      const ws = new WebSocket(url)
      socket = ws

      ws.onopen = () => {
        const messageId = createHexId()
        ws.send(JSON.stringify({
          header: {
            appkey: appKey,
            message_id: messageId,
            task_id: taskId,
            namespace: 'SpeechTranscriber',
            name: 'StartTranscription',
          },
          payload: {
            format: 'PCM',
            sample_rate: sampleRate,
            enable_intermediate_result: true,
            enable_punctuation_prediction: true,
            enable_inverse_text_normalization: true,
            max_sentence_silence: 800,
          },
        }))
        statusText.value = '已连接阿里云网关，等待识别服务就绪'
        resolve(true)
      }

      ws.onmessage = (event) => {
        handleServerMessage(event)
      }

      ws.onerror = () => {
        errorText.value = '阿里云实时识别连接失败'
        statusText.value = errorText.value
        resetState()
        emitState({ error: errorText.value })
        reject(new Error(errorText.value))
      }

      ws.onclose = () => {
        const shouldReport = !manuallyStopping && listening.value
        resetState()
        if (shouldReport) {
          statusText.value = '阿里云识别连接已断开'
          emitState({ closed: true, error: statusText.value })
        }
      }
    })

    return true
  }

  const sendAudioChunk = (pcm16Buffer) => {
    if (!pcm16Buffer) return
    if (!socket || socket.readyState !== WebSocket.OPEN || !started) {
      pendingChunks.push(pcm16Buffer)
      return
    }
    socket.send(pcm16Buffer)
  }

  const stop = () => {
    manuallyStopping = true
    const ws = socket
    if (!ws) {
      resetState()
      return
    }
    if (ws.readyState === WebSocket.OPEN) {
      try {
        ws.send(JSON.stringify({
          header: {
            appkey: currentAppKey,
            message_id: createHexId(),
            task_id: taskId,
            namespace: 'SpeechTranscriber',
            name: 'StopTranscription',
          },
        }))
      } catch (_) {
        // noop
      }
      setTimeout(() => {
        closeSocket()
        resetState()
      }, 1000)
      return
    }
    closeSocket()
    resetState()
  }

  onUnmounted(() => {
    stop()
  })

  return {
    supported,
    listening,
    errorText,
    statusText,
    start,
    stop,
    sendAudioChunk,
  }
}
