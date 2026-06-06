import { ref, onUnmounted } from 'vue'

export function useSpeechRecognition({ lang = 'zh-CN', onFinalText, onInterimText, onStateChange } = {}) {
  const listening = ref(false)
  const hasSpeechApi =
    typeof window !== 'undefined' &&
    !!(window.SpeechRecognition || window.webkitSpeechRecognition)
  const supported = ref(hasSpeechApi)
  const errorText = ref('')
  const statusText = ref(hasSpeechApi ? '浏览器语音识别待启动' : '当前浏览器不支持语音识别')
  let recognition = null
  let shouldListen = false   // 用户是否期望持续监听
  let restartTimer = null    // 防止重连过快
  let noSpeechCount = 0

  /** 销毁当前实例，避免 InvalidStateError */
  const _destroyRecognition = () => {
    if (!recognition) return
    try {
      recognition.onresult = null
      recognition.onerror = null
      recognition.onend = null
      recognition.stop()
    } catch (_) {}
    recognition = null
  }

  /** 每次都创建全新实例并启动 */
  const _startEngine = () => {
    _destroyRecognition()

    const Ctor = window.SpeechRecognition || window.webkitSpeechRecognition
    if (!Ctor) {
      supported.value = false
      errorText.value = '当前浏览器不支持语音识别，请使用文本输入。'
      statusText.value = '未检测到 SpeechRecognition / webkitSpeechRecognition'
      return
    }

    const engine = new Ctor()
    engine.lang = lang
    engine.continuous = true
    engine.interimResults = true
    statusText.value = `浏览器语音识别已创建（lang=${lang}）`

    engine.onresult = (event) => {
      let finalText = ''
      let interimText = ''
      for (let i = event.resultIndex; i < event.results.length; i += 1) {
        const result = event.results[i]
        if (result.isFinal) {
          finalText += result[0]?.transcript || ''
        } else {
          interimText += result[0]?.transcript || ''
        }
      }
      if (finalText && typeof onFinalText === 'function') {
        onFinalText(finalText)
      }
      if (typeof onInterimText === 'function') {
        onInterimText(interimText)
      }
      statusText.value = finalText || interimText
        ? `已收到识别结果：final=${finalText.length} 字，interim=${interimText.length} 字`
        : '识别回调已触发，但当前片段为空'
      noSpeechCount = 0
    }

    engine.onerror = (event) => {
      const err = event?.error || ''
      if (err === 'no-speech') {
        noSpeechCount += 1
        statusText.value = `未检测到清晰语音输入（no-speech，第 ${noSpeechCount} 次）`
      } else if (err === 'aborted') {
        statusText.value = '语音识别已停止'
      } else {
        errorText.value = `语音识别异常：${err || '未知错误'}`
        statusText.value = `语音识别出错：${err || '未知错误'}`
      }
      listening.value = false
      if (typeof onStateChange === 'function') {
        onStateChange({ listening: false, error: err || '', noSpeechCount })
      }
    }

    engine.onend = () => {
      listening.value = false
      statusText.value = shouldListen ? '语音识别已结束，准备自动重连' : '语音识别已停止'
      if (typeof onStateChange === 'function') {
        onStateChange({ listening: false, ended: true })
      }
      // 用户仍期望监听时，用全新实例重连
      if (shouldListen) {
        if (restartTimer) clearTimeout(restartTimer)
        restartTimer = setTimeout(() => {
          if (shouldListen) _startEngine()
        }, 400)
      }
    }

    recognition = engine
    try {
      engine.start()
      listening.value = true
      errorText.value = ''
      statusText.value = '浏览器语音识别已启动，请开始说话'
      if (typeof onStateChange === 'function') {
        onStateChange({ listening: true })
      }
      return true
    } catch (e) {
      errorText.value = e?.message || '启动语音识别失败'
      statusText.value = `启动失败：${errorText.value}`
      listening.value = false
      if (typeof onStateChange === 'function') {
        onStateChange({ listening: false, error: errorText.value })
      }
      return false
    }
  }

  const start = () => {
    if (!hasSpeechApi) {
      supported.value = false
      errorText.value = '当前浏览器不支持语音识别，请使用文本输入。'
      statusText.value = '当前环境未提供浏览器语音识别能力'
      return false
    }
    shouldListen = true
    const started = _startEngine()
    if (!started) {
      shouldListen = false
    }
    return started
  }

  const stop = () => {
    shouldListen = false
    if (restartTimer) {
      clearTimeout(restartTimer)
      restartTimer = null
    }
    _destroyRecognition()
    listening.value = false
    statusText.value = '语音识别已手动停止'
    if (typeof onStateChange === 'function') {
      onStateChange({ listening: false, stopped: true })
    }
  }

  onUnmounted(() => {
    stop()
  })

  return {
    listening,
    supported,
    errorText,
    statusText,
    start,
    stop
  }
}
