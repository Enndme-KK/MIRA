<!-- src/views/Interview/TextInterview/index.vue -->
<template>
  <div class="text-interview">
    <NavBar />
    
    <!-- 上传简历弹窗 -->
    <transition name="fade">
      <div v-if="showResumeModal" class="modal-overlay">
        <div class="modal-container">
          <!-- 第一步：上传简历 -->
          <div v-if="!resumeUploaded" class="modal-step">
            <h3 class="modal-title">上传简历</h3>
            
            <div 
              class="upload-area"
              @dragover.prevent
              @dragenter.prevent
              @dragleave="dragLeave"
              @drop="handleDrop"
              :class="{ 'drag-over': isDragOver }"
            >
              <i class="fas fa-cloud-upload-alt upload-icon"></i>
              <p class="upload-text">点击或拖拽文件到此区域上传</p>
              <p class="upload-hint">支持 PDF、DOC、DOCX 格式，文件大小不超过10MB</p>
              
              <input 
                type="file" 
                ref="fileInput"
                class="file-input"
                accept=".pdf,.doc,.docx"
                @change="handleFileSelect"
              >
              
              <button class="select-file-btn" @click="triggerFileSelect">选择文件</button>
            </div>
            
            <div v-if="uploadProgress > 0" class="progress-bar">
              <div class="progress-fill" :style="{ width: uploadProgress + '%' }"></div>
              <span class="progress-text">{{ uploadProgress }}%</span>
            </div>
            
            <div v-if="uploadError" class="error-message">
              <i class="fas fa-exclamation-circle"></i> {{ uploadError }}
            </div>
            
            <!-- 跳过按钮 -->
            <div class="skip-section">
              <button class="skip-btn" @click="skipUpload">
                跳过，直接开始面试
              </button>
            </div>
          </div>
          
          <!-- 第二步：准备就绪 -->
          <div v-else class="modal-step ready-step">
            <div class="success-icon">
              <i class="fas fa-check-circle"></i>
            </div>
            <h3 class="modal-title">准备就绪</h3>
            <p class="file-info">{{ uploadedFileName || '已跳过上传' }}</p>
            <button class="start-btn-large" @click="closeModal">上传完成，去面试页面</button>
          </div>
        </div>
      </div>
    </transition>

    <div class="main-content">
      <div class="container">
        <!-- 顶部信息栏 -->
        <div class="top-bar">
          <div class="left-section">
            <div class="job-info">
              <span class="label">岗位：</span>
              <span class="value">{{ jobName }}</span>
            </div>
            
            <div class="timer">
              <i class="far fa-clock"></i>
              <span class="time">{{ formattedTime }}</span>
            </div>
            <div v-if="interviewStarted" class="timer">
              <i class="fas fa-list-ol"></i>
              <span class="time">{{ backendQuestionCount }}/{{ totalQuestions }}问</span>
            </div>
          </div>
          
          <div class="action-buttons">
            <!-- 加6题按钮 -->
            <button 
              class="add-questions-btn" 
              @click="addSixQuestions"
            >
              <i class="fas fa-plus-circle"></i> 加6题
            </button>
            
            <!-- 开始面试按钮 - 只在面试开始前显示 -->
            <button 
              v-if="!interviewStarted"
              class="start-btn" 
              @click="startInterview"
              :disabled="!canStartInterview"
            >
              <i class="fas fa-play"></i> {{ canStartInterview ? '开始面试' : '请先上传简历' }}
            </button>
            
            <!-- 结束面试按钮 - 只在面试进行中显示 -->
            <button 
              v-if="interviewStarted"
              class="end-btn" 
              @click="endInterview"
              :disabled="isEnding"
            >
              <i class="fas fa-stop"></i> {{ isEnding ? '结束中…' : '结束面试' }}
            </button>
          </div>
        </div>
        
        <!-- 主要内容区域：左边数字人 + 右边聊天 -->
        <div class="main-content-area">
          <!-- 隐藏的摄像头视频流（用于表情截帧，不展示给用户） -->
          <video ref="cameraVideoRef" style="display:none" muted playsinline></video>

          <!-- 左侧：AI面试官（数字人） -->
          <div class="video-container">
            <div class="video-label">AI面试官</div>
            <div class="video-stage">
              <!-- 数字人挂载点 -->
              <div ref="avatarWrapperRef" class="sdk-wrapper"></div>

              <!-- 未连接时的占位图 -->
              <div v-if="!avatarReady" class="video-placeholder">
                <div class="avatar-icon">🤖</div>
                <p>{{ jobName }} 面试官</p>
              </div>

              <span class="status-tag" :class="{ active: avatarReady && interviewStarted }">
                {{ interviewStarted ? avatarStatusText : '等待开始' }}
              </span>

              <!-- 表情识别徽章 -->
              <transition name="fade">
                <div v-if="interviewStarted" class="emotion-badge" :class="{ inactive: !emotionEnabled }">
                  <span class="emotion-dot" :style="{ background: emotionEnabled ? '#52c41a' : '#aaa' }"></span>
                  <span class="emotion-text">
                    {{ emotionEnabled ? (emotionLabel || '分析中…') : '摄像头未开启' }}
                  </span>
                </div>
              </transition>

              <!-- 数字人字幕 -->
              <transition name="subtitle-fade">
                <div v-if="avatarSubtitle" class="avatar-subtitle">
                  <span>{{ avatarSubtitle }}</span>
                </div>
              </transition>
            </div>
          </div>
          
          <!-- 右侧：聊天区域 -->
          <div class="chat-container">
            <div class="messages-list" ref="messagesContainer">
              <!-- 欢迎消息（面试已开始且还没有历史时显示） -->
              <div v-if="messages.length === 0 && interviewStarted" class="message-item ai">
                <div class="message-avatar">🤖</div>
                <div class="message-bubble">
                  <div class="message-sender">AI面试官</div>
                  <div class="message-text">{{ welcomeMessage }}</div>
                  <div class="message-time">{{ currentTime }}</div>
                </div>
              </div>
              
              <!-- 消息列表 -->
              <div 
                v-for="(msg, index) in messages" 
                :key="index"
                class="message-item"
                :class="msg.type"
              >
                <div class="message-avatar">{{ msg.type === 'ai' ? '🤖' : '👤' }}</div>
                <div class="message-bubble">
                  <div class="message-sender">{{ msg.type === 'ai' ? 'AI面试官' : '我' }}</div>
                  <div class="message-text">{{ msg.content }}</div>
                  <div class="message-time">{{ msg.time }}</div>
                </div>
              </div>
              
              <!-- AI正在输入提示 -->
              <div v-if="aiTyping" class="message-item ai">
                <div class="message-avatar">🤖</div>
                <div class="message-bubble typing-bubble">
                  <div class="typing-indicator">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                </div>
              </div>
            </div>
            
            <!-- 输入区域 -->
            <div class="input-area">
              <textarea 
                v-model="currentAnswer"
                class="answer-input"
                :placeholder="interviewStarted ? '输入你的回答...' : '请先开始面试'"
                :disabled="!interviewStarted || aiTyping"
                @keydown.enter.prevent="sendMessage"
              ></textarea>
              <button 
                class="send-btn" 
                @click="sendMessage"
                :disabled="!interviewStarted || !currentAnswer.trim() || aiTyping || isEnding"
              >
                <i class="fas fa-paper-plane"></i> 发送
              </button>
            </div>
            <div v-if="interviewError" class="error-row">{{ interviewError }}</div>
          </div>
        </div>
      </div>
    </div>
    <FooterSection />
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import NavBar from '@/views/Home/components/NavBar.vue'
import FooterSection from '@/views/Home/components/FooterSection.vue'
import { addInterviewRecord, getStoredAuthToken } from '@/shared/data.js'
import { chatInterview, createSessionId, endInterviewSession, extendInterview, finalizeInterview } from '@/api/interview.js'
import AvatarPlatform, {
  SDKEvents,
  PlayerEvents
} from '../../../../../avatar-sdk-web_demo/avatar-sdk-web_demo/src/testSdk/3.1.2.1002/avatar-sdk-web_3.1.2.1002/index.js'

const route = useRoute()
const router = useRouter()

const JOB_NAME_MAP = {
  frontend: 'Web前端',
  java: 'Java后端',
  python: 'Python算法'
}
const normalizeJobId = (raw) => {
  const v = String(raw || '').toLowerCase()
  if (v.includes('java') || v.includes('backend')) return 'java'
  if (v.includes('python') || v.includes('algorithm')) return 'python'
  return 'frontend'
}
const jobId = ref(normalizeJobId(route.query.job))
const jobName = ref(String(route.query.jobName || JOB_NAME_MAP[jobId.value] || 'Web前端'))

// 数字人鉴权配置（从 .env 读取）
const AVATAR_API_INFO = {
  serverUrl: import.meta.env.VITE_AVATAR_SERVER_URL || 'wss://avatar.cn-huadong-1.xf-yun.com/v1/interact',
  appId: import.meta.env.VITE_AVATAR_APP_ID || '',
  apiKey: import.meta.env.VITE_AVATAR_API_KEY || '',
  apiSecret: import.meta.env.VITE_AVATAR_API_SECRET || '',
  sceneId: import.meta.env.VITE_AVATAR_SCENE_ID || ''
}

// ==================== 弹窗状态 ====================
const showResumeModal = ref(false)
const isDragOver = ref(false)
const fileInput = ref(null)
const uploadProgress = ref(0)
const uploadError = ref('')
const resumeUploaded = ref(false)
const uploadedFileName = ref('')

// ==================== 面试状态 ====================
const interviewStarted = ref(false)
const canStartInterview = ref(false)
const startTime = ref(null)
const timerInterval = ref(null)
const elapsedSeconds = ref(0)
const aiTyping = ref(false)
const currentAnswer = ref('')
const messages = ref([])
const messagesContainer = ref(null)
const currentSessionId = ref('')
const backendQuestionCount = ref(0)
const totalQuestions = ref(6)
const interviewError = ref('')
const isSubmitting = ref(false)
const isEnding = ref(false)

// ==================== 数字人相关 ====================
const avatarWrapperRef = ref(null)
const avatarReady = ref(false)         // 播放器当前是否 playing（用于状态显示）
const avatarInitialized = ref(false)   // 数字人是否已成功初始化过（用于控制发送权限）
const avatarStatusText = ref('等待初始化')
const avatarSubtitle = ref('')         // 数字人当前正在播报的字幕文本
let subtitleTimer = null               // 字幕自动清除定时器
let avatarSdkInstance = null

// ==================== 表情识别相关 ====================
const emotionCounts = ref({})          // { label: count, ... }
const emotionLabel = ref('')           // 当前帧识别到的表情标签
const emotionEnabled = ref(false)      // 摄像头权限是否已获取
const cameraVideoRef = ref(null)       // 隐藏的 <video> 元素
let emotionTimer = null                // setInterval 句柄
let cameraStream = null                // MediaStream

// ==================== 计时器格式化 ====================
const formattedTime = computed(() => {
  const hours = Math.floor(elapsedSeconds.value / 3600)
  const minutes = Math.floor((elapsedSeconds.value % 3600) / 60)
  const seconds = elapsedSeconds.value % 60
  
  if (hours > 0) {
    return `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`
  } else {
    return `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`
  }
})

const currentTime = computed(() => {
  const now = new Date()
  return `${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}`
})

const welcomeMessage = computed(() => {
  return `你好，我是${jobName.value}面试官。请先做自我介绍，再开始正式问答。`
})

// ==================== 数字人：初始化 / 销毁 / 播报 ====================

const initAvatarScene = async () => {
  if (!avatarWrapperRef.value) return

  // 先销毁旧实例
  if (avatarSdkInstance) {
    try {
      avatarSdkInstance.stop?.()
      avatarSdkInstance.destroy?.()
    } catch (_) {}
    avatarSdkInstance = null
  }

  avatarReady.value = false
  avatarStatusText.value = '初始化中'

  try {
    const instance = new AvatarPlatform({
      useInlinePlayer: true,
      binaryData: false
    })

    instance
      .on?.(SDKEvents.connected, () => {
        avatarStatusText.value = '已连接'
      })
      .on?.(SDKEvents.stream_start, () => {
        avatarStatusText.value = '播放中'
      })
      .on?.(SDKEvents.error, (error) => {
        console.error('数字人 SDK 错误', error)
        avatarStatusText.value = '连接失败'
        interviewError.value = error?.message || '数字人连接失败'
      })
      .on?.(SDKEvents.disconnected, () => {
        avatarReady.value = false
        avatarStatusText.value = '已断开'
      })

    // 简化版全局参数（使用一组固定 avatar_id + vcn）
    instance.setApiInfo(AVATAR_API_INFO)
    instance.setGlobalParams({
      avatar_dispatch: { interactive_mode: 1, content_analysis: 0 },
      stream: {
        protocol: 'xrtc',
        alpha: 0,
        bitrate: 1000000,
        fps: 25
      },
      avatar: {
        avatar_id: '110264001', // 你在数字人页确认可用的形象 ID
        width: 720,
        height: 1280,
        mask_region: [0, 0, 1080, 1920],
        scale: 1,
        move_h: 0,
        move_v: 0,
        audio_format: 1
      },
      tts: {
        vcn: 'x4_yiting',      // 你在数字人页确认可用的声音 ID
        speed: 50,
        pitch: 50,
        volume: 100
      },
      subtitle: {
        subtitle: 0,
        font_color: '#ffffff'
      }
    })

    await instance.start({ wrapper: avatarWrapperRef.value })

    instance.player
      ?.on?.(PlayerEvents.playing, () => {
        avatarReady.value = true
        avatarInitialized.value = true   // 初始化成功，永久有效
        avatarStatusText.value = '面试进行中'
      })
      ?.on?.(PlayerEvents.error, (error) => {
        console.error('数字人播放器错误', error)
        avatarStatusText.value = '播放异常'
      })

    avatarSdkInstance = instance
  } catch (e) {
    console.error('数字人初始化失败', e)
    avatarStatusText.value = '初始化失败'
    interviewError.value = e?.message || '数字人初始化失败，可继续使用文字面试'
  }
}

const destroyAvatarScene = () => {
  if (!avatarSdkInstance) return
  try {
    avatarSdkInstance.stop?.()
    avatarSdkInstance.destroy?.()
  } catch (e) {
    console.warn('销毁数字人失败', e)
  } finally {
    avatarSdkInstance = null
    avatarReady.value = false
    avatarInitialized.value = false
    avatarStatusText.value = '等待初始化'
    if (avatarWrapperRef.value) {
      avatarWrapperRef.value.innerHTML = ''
    }
  }
}

const speakAsAvatar = async (text) => {
  const raw = String(text || '').trim()
  if (!raw) return
  const pureText = raw.replace(/\n+/g, '。').trim()
  // 更新字幕，并在估算播报时长后自动清除（约 200ms/字）
  avatarSubtitle.value = pureText
  if (subtitleTimer) clearTimeout(subtitleTimer)
  subtitleTimer = setTimeout(() => { avatarSubtitle.value = '' }, Math.max(3000, pureText.length * 220))
  if (!avatarSdkInstance) return
  try {
    await avatarSdkInstance.writeText(pureText)
  } catch (e) {
    console.warn('数字人播报失败', e)
  }
}

// ==================== 表情识别方法 ====================

/** 请求摄像头权限并开始持续推帧 */
const startEmotionCapture = async () => {
  try {
    cameraStream = await navigator.mediaDevices.getUserMedia({ video: true, audio: false })
    if (cameraVideoRef.value) {
      cameraVideoRef.value.srcObject = cameraStream
      await cameraVideoRef.value.play()
    }
    emotionEnabled.value = true
    emotionCounts.value = {}
    emotionLabel.value = ''
    // 每 5 秒截帧一次
    emotionTimer = setInterval(captureAndAnalyzeEmotion, 5000)
  } catch (e) {
    console.warn('表情识别：获取摄像头失败，跳过', e)
    emotionEnabled.value = false
  }
}

/** 停止摄像头与推帧计时器 */
const stopEmotionCapture = () => {
  if (emotionTimer) {
    clearInterval(emotionTimer)
    emotionTimer = null
  }
  if (cameraStream) {
    cameraStream.getTracks().forEach(t => t.stop())
    cameraStream = null
  }
  if (cameraVideoRef.value) {
    cameraVideoRef.value.srcObject = null
  }
  emotionEnabled.value = false
}

/** 截取当前摄像头帧并 POST 到后端 emotion_frame 接口 */
const captureAndAnalyzeEmotion = async () => {
  const video = cameraVideoRef.value
  if (!video || video.readyState < 2) return

  const canvas = document.createElement('canvas')
  canvas.width = 320
  canvas.height = 240
  const ctx = canvas.getContext('2d')
  ctx.drawImage(video, 0, 0, canvas.width, canvas.height)

  canvas.toBlob(async (blob) => {
    if (!blob) return
    try {
      const API_BASE = import.meta.env.VITE_API_BASE || '/api'
      const token = getStoredAuthToken()
      const form = new FormData()
      form.append('frame', blob, 'frame.jpg')
      const res = await fetch(`${API_BASE}/evaluation/emotion_frame`, {
        method: 'POST',
        headers: token ? { Authorization: `Bearer ${token}` } : {},
        body: form
      })
      if (!res.ok) return
      const data = await res.json()
      const label = data.label || 'unknown'
      if (label && label !== 'unknown') {
        emotionLabel.value = label
        emotionCounts.value[label] = (emotionCounts.value[label] || 0) + 1
      }
    } catch (e) {
      // 静默失败，不影响面试流程
    }
  }, 'image/jpeg', 0.8)
}

// ==================== 弹窗方法 ====================

// 关闭弹窗
const closeModal = () => {
  showResumeModal.value = false
}

// 触发文件选择
const triggerFileSelect = () => {
  fileInput.value.click()
}

// 处理文件选择
const handleFileSelect = (e) => {
  const file = e.target.files[0]
  if (file) {
    uploadFile(file)
  }
}

// 处理拖拽
const handleDrop = (e) => {
  e.preventDefault()
  isDragOver.value = false
  
  const file = e.dataTransfer.files[0]
  if (file) {
    uploadFile(file)
  }
}

const dragLeave = () => {
  isDragOver.value = false
}

const uploadFile = (file) => {
  const validTypes = ['application/pdf', 'application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document']
  if (!validTypes.includes(file.type)) {
    uploadError.value = '请上传 PDF 或 Word 格式的简历'
    return
  }
  
  if (file.size > 10 * 1024 * 1024) {
    uploadError.value = '文件大小不能超过 10MB'
    return
  }
  
  uploadError.value = ''
  uploadedFileName.value = file.name
  
  uploadProgress.value = 0
  const interval = setInterval(() => {
    if (uploadProgress.value < 100) {
      uploadProgress.value += 20
    } else {
      clearInterval(interval)
      setTimeout(() => {
        resumeUploaded.value = true
        canStartInterview.value = true
      }, 100)
    }
  }, 100)
}

// 跳过上传
const skipUpload = () => {
  uploadedFileName.value = '已跳过上传'
  resumeUploaded.value = true
  canStartInterview.value = true
}

const addSixQuestions = () => {
  if (!currentSessionId.value) return
  extendInterview(currentSessionId.value, 6)
    .then((res) => {
      totalQuestions.value = Number(res.total_questions || totalQuestions.value + 6)
      const text = `已为你追加 6 题，当前总题数上限：${totalQuestions.value}。请继续作答。`
      messages.value.push({
        type: 'ai',
        content: text,
        time: currentTime.value
      })
      scrollToBottom()
      speakAsAvatar(text)
    })
    .catch((e) => {
      interviewError.value = e.message || '追加题目失败'
    })
}

const startInterview = () => {
  if (!canStartInterview.value) return
  currentSessionId.value = createSessionId('text')
  interviewStarted.value = true
  startTime.value = Date.now()
  backendQuestionCount.value = 0
  totalQuestions.value = 6
  interviewError.value = ''
  messages.value = [{
    type: 'ai',
    content: welcomeMessage.value,
    time: currentTime.value
  }]
  
  timerInterval.value = setInterval(() => {
    if (startTime.value) {
      elapsedSeconds.value = Math.floor((Date.now() - startTime.value) / 1000)
    }
  }, 1000)

  // 初始化数字人并播报欢迎语
  initAvatarScene().then(() => {
    speakAsAvatar(welcomeMessage.value)
  })

  // 启动表情识别（静默失败，不阻塞面试）
  startEmotionCapture()
}

const sendMessage = async () => {
  if (
    !currentAnswer.value.trim() ||
    !interviewStarted.value ||
    aiTyping.value ||
    isSubmitting.value ||
    isEnding.value
  )
    return
  
  interviewError.value = ''
  const userMessage = {
    type: 'user',
    content: currentAnswer.value.trim(),
    time: currentTime.value
  }
  messages.value.push(userMessage)
  currentAnswer.value = ''
  scrollToBottom()
  aiTyping.value = true
  isSubmitting.value = true

  const transcript = messages.value.map((msg) => ({
    role: msg.type === 'ai' ? 'assistant' : 'user',
    content: msg.content
  }))

  try {
    const res = await chatInterview({
      session_id: currentSessionId.value,
      mode: 'interview',
      job: jobName.value,
      messages: transcript
    })
    backendQuestionCount.value = Number(res.question_count || backendQuestionCount.value)
    totalQuestions.value = Number(res.total_questions || totalQuestions.value)

    const reply = res.reply || '已收到你的回答，请继续。'
    messages.value.push({
      type: 'ai',
      content: reply,
      time: currentTime.value
    })
    scrollToBottom()
    // 数字人口播当前轮的问题/反馈
    speakAsAvatar(reply)
  } catch (e) {
    interviewError.value = e.message || '发送失败，请稍后重试'
  } finally {
    aiTyping.value = false
    isSubmitting.value = false
  }
}

// 滚动到底部
const scrollToBottom = () => {
  nextTick(() => {
    if (messagesContainer.value) {
      messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
    }
  })
}

const endInterview = async () => {
  if (!interviewStarted.value || !currentSessionId.value || isEnding.value) return
  isEnding.value = true
  if (timerInterval.value) {
    clearInterval(timerInterval.value)
  }

  const transcript = messages.value.map((msg) => ({
    role: msg.type === 'ai' ? 'assistant' : 'user',
    content: msg.content,
    time: msg.time || currentTime.value
  }))

  try {
    const userAnswers = transcript
      .filter((item) => item.role === 'user')
      .map((item) => item.content)
      .join('\n')
    // 停止表情识别，收集本轮 counts
    stopEmotionCapture()
    const snapshotCounts = { ...emotionCounts.value }

    const finalRes = await finalizeInterview({
      session_id: currentSessionId.value,
      interview_source: 'text_chat',
      interview_type: 'text',
      job: jobName.value,
      transcript,
      fluency_text: userAnswers,
      duration_sec: elapsedSeconds.value,
      emotion_counts: Object.keys(snapshotCounts).length ? snapshotCounts : undefined,
      generate_pdf: true
    })
    const total100 = Number(finalRes.total || 0)
    const status = String(finalRes.status || 'ok')
    addInterviewRecord({
      sessionId: currentSessionId.value,
      type: 'text',
      date: new Date().toLocaleDateString('zh-CN'),
      time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' }),
      topic: `${jobName.value}文字面试`,
      duration: Math.max(1, Math.round(elapsedSeconds.value / 60)),
      rounds: transcript.filter((item) => item.role === 'user').length,
      score: Number((total100 / 20).toFixed(1)),
      score100: total100,
      tags: [jobName.value, '文字面试'],
      strengths: ['已接入真实评分与岗位匹配分析'],
      weaknesses: ['可继续通过“加6题”进行深挖训练'],
      conversation: transcript,
      dimensions: finalRes.dimensions || {},
      reasoning: finalRes.reasoning || '',
      pdfPath: finalRes.pdf_path || '',
      status
    })
  } catch (e) {
    interviewError.value = e.message || '生成评分失败'
  } finally {
    await endInterviewSession(currentSessionId.value).catch(() => {})
    interviewStarted.value = false
    canStartInterview.value = false
    resumeUploaded.value = false
    elapsedSeconds.value = 0
    destroyAvatarScene()
    isEnding.value = false
    // 分析完成，跳转到面试记录页
    router.push('/profile/interviews')
  }
}

// 组件卸载时清除计时器 + 销毁数字人 + 停止摄像头
onUnmounted(() => {
  if (timerInterval.value) clearInterval(timerInterval.value)
  if (subtitleTimer) clearTimeout(subtitleTimer)
  destroyAvatarScene()
  stopEmotionCapture()
})

// 组件挂载时自动弹出上传简历弹窗
onMounted(() => {
  jobId.value = normalizeJobId(route.query.job)
  jobName.value = String(route.query.jobName || JOB_NAME_MAP[jobId.value] || 'Web前端')
  setTimeout(() => {
    showResumeModal.value = true
  }, 200)
})
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.text-interview {
  background: $bg-body;
  min-height: 100vh;
  display: flex;
  flex-direction: column;

  .main-content {
    flex: 1;
    display: flex;
    align-items: center;
    padding: 20px 0;
  }

  .container {
    max-width: 1400px;
    margin: 0 auto;
    padding: 0 20px;
    width: 100%;
    
    // 顶部信息栏
    .top-bar {
      background: white;
      border-radius: 12px;
      padding: 16px 24px;
      margin-bottom: 30px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
      
      .left-section {
        display: flex;
        align-items: center;
        gap: 30px;
        
        .job-info {
          .label {
            color: $text-secondary;
            font-size: 14px;
          }
          .value {
            color: $primary;
            font-size: 16px;
            font-weight: 600;
            margin-left: 4px;
          }
        }
        
        .timer {
          padding: 6px 16px;
          border-radius: 30px;
          display: flex;
          align-items: center;
          
          i {
            color: $primary;
            margin-right: 8px;
            font-size: 14px;
          }
          
          .time {
            color: $text-primary;
            font-size: 16px;
            font-weight: 600;
            font-family: monospace;
          }
        }
      }
      
      .action-buttons {
        display: flex;
        gap: 12px;
        
        button {
          padding: 8px 24px;
          border-radius: 30px;
          font-size: 14px;
          font-weight: 500;
          cursor: pointer;
          display: flex;
          align-items: center;
          gap: 6px;
          transition: all 0.3s;
          border: none;
          
          i {
            font-size: 14px;
          }
          
          &:disabled {
            opacity: 0.5;
            cursor: not-allowed;
          }
        }
        
        .add-questions-btn {
          background: transparent;
          border: 2px solid $primary;
          color: $primary;
          
          &:hover:not(:disabled) {
            background: rgba($primary, 0.1);
          }
        }
        
        .start-btn {
          background: $primary;
          color: white;
          
          &:hover {
            background: $primary-dark;
          }
        }
        
        .end-btn {
          background: $danger;
          color: white;
          
          &:hover {
            background: #d9363e;
          }
        }
      }
    }
    
    // 主要内容区域
    .main-content-area {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 30px;
      height: 450px;
      min-height: 450px;
      
      // 左侧数字人区域
      .video-container {
        background: #2A2A2A;
        border-radius: 16px;
        overflow: hidden;
        position: relative;
        height: 100%;
        
        .video-label {
          position: absolute;
          top: 16px;
          left: 16px;
          background: rgba(0, 0, 0, 0.5);
          color: white;
          padding: 4px 12px;
          border-radius: 20px;
          font-size: 13px;
          z-index: 10;
          backdrop-filter: blur(4px);
        }

        .video-stage {
          width: 100%;
          height: 100%;
          background: linear-gradient(145deg, #2A2A2A 0%, #1A1A1A 100%);
          position: relative;
          overflow: hidden;
        }

        .sdk-wrapper {
          width: 100%;
          height: 100%;
        }
        
        .video-placeholder {
          position: absolute;
          inset: 0;
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
          background: linear-gradient(145deg, #2A2A2A 0%, #1A1A1A 100%);
          color: white;
          
          .avatar-icon {
            font-size: 64px;
            margin-bottom: 16px;
            opacity: 0.7;
          }
          
          p {
            font-size: 18px;
            opacity: 0.8;
            margin-bottom: 8px;
          }
        }

        .status-tag {
          position: absolute;
          top: 16px;
          right: 16px;
          background: rgba(255, 255, 255, 0.15);
          padding: 4px 12px;
          border-radius: 20px;
          font-size: 12px;
          transition: all 0.3s;
          z-index: 11;
          
          &.active {
            background: rgba($primary, 0.3);
            color: #7fb0ff;
          }
        }

        // 表情识别状态徽章
        .emotion-badge {
          position: absolute;
          bottom: 16px;
          left: 16px;
          background: rgba(0, 0, 0, 0.55);
          backdrop-filter: blur(6px);
          color: #fff;
          padding: 4px 12px 4px 8px;
          border-radius: 20px;
          font-size: 12px;
          display: flex;
          align-items: center;
          gap: 6px;
          z-index: 11;
          pointer-events: none;

          &.inactive .emotion-dot {
            background: #aaa;
            animation: none;
          }

          .emotion-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #52c41a;
            animation: pulse-green 1.8s ease-in-out infinite;
          }

          .emotion-text {
            max-width: 100px;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
          }
        }

        @keyframes pulse-green {
          0%, 100% { opacity: 1; transform: scale(1); }
          50%       { opacity: 0.4; transform: scale(0.7); }
        }

        // 数字人字幕
        .avatar-subtitle {
          position: absolute;
          bottom: 0;
          left: 0;
          right: 0;
          background: linear-gradient(transparent, rgba(0,0,0,0.72));
          padding: 28px 16px 14px;
          z-index: 12;
          pointer-events: none;

          span {
            display: block;
            color: #fff;
            font-size: 15px;
            line-height: 1.6;
            text-align: center;
            text-shadow: 0 1px 4px rgba(0,0,0,0.8);
            word-break: break-all;
          }
        }
      }
      
      // 右侧聊天区域
      .chat-container {
        background: white;
        border-radius: 16px;
        display: flex;
        flex-direction: column;
        overflow: hidden;
        height: 100%;
        
        .messages-list {
          flex: 1;
          padding: 20px;
          overflow-y: auto;
          display: flex;
          flex-direction: column;
          gap: 20px;
          scrollbar-width: none;
          -ms-overflow-style: none;
          
          &::-webkit-scrollbar {
            display: none;
          }
          
          .message-item {
            display: flex;
            gap: 12px;
            
            &.user {
              flex-direction: row-reverse;
              
              .message-bubble {
                background: $primary;
                color: #ffffff;
                
                .message-text {
                  color: white;
                }
                
                .message-sender {
                  color: rgba(255, 255, 255, 0.8);
                }
                
                .message-time {
                  color: rgba(255, 255, 255, 0.6);
                }
              }
            }
            
            .message-avatar {
              width: 40px;
              height: 40px;
              border-radius: 50%;
              background: $bg-gray;
              display: flex;
              align-items: center;
              justify-content: center;
              font-size: 20px;
            }
            
            .message-bubble {
              background: #f5f7ff;
              border-radius: 16px;
              padding: 10px 14px;
              max-width: 100%;
              box-shadow: 0 2px 6px rgba(0, 0, 0, 0.03);
              
              .message-sender {
                font-size: 13px;
                color: $text-secondary;
                margin-bottom: 4px;
              }
              
              .message-text {
                font-size: 14px;
                color: $text-primary;
                line-height: 1.6;
              }
              
              .message-time {
                font-size: 12px;
                color: $text-placeholder;
                margin-top: 4px;
                text-align: right;
              }
            }

            &.ai .typing-bubble {
              background: #f0f2f5;
              
              .typing-indicator {
                display: flex;
                gap: 4px;
                
                span {
                  width: 6px;
                  height: 6px;
                  border-radius: 50%;
                  background: #c0c4cc;
                  animation: blink 1.4s infinite both;
                  
                  &:nth-child(2) {
                    animation-delay: 0.2s;
                  }
                  &:nth-child(3) {
                    animation-delay: 0.4s;
                  }
                }
              }
            }
          }
        }
        
        .input-area {
          padding: 12px 16px;
          border-top: 1px solid $border-color;
          display: flex;
          gap: 12px;
          align-items: flex-end;
          
          .answer-input {
            flex: 1;
            min-height: 60px;
            max-height: 120px;
            overflow-y: auto;
            border-radius: 12px;
            border: 1px solid $border-color;
            padding: 8px 12px;
            font-size: 14px;
            resize: none;
            
            &:focus {
              outline: none;
              border-color: $primary;
              box-shadow: 0 0 0 2px rgba(64, 158, 255, 0.2);
            }
          }
          
          .send-btn {
            padding: 8px 18px;
            border-radius: 20px;
            border: none;
            background: $primary;
            color: white;
            font-size: 14px;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 6px;
            cursor: pointer;
            
            i {
              font-size: 14px;
            }
            
            &:disabled {
              opacity: 0.6;
              cursor: not-allowed;
            }
            
            &:not(:disabled):hover {
              background: $primary-dark;
            }
          }
        }

        .error-row {
          padding: 0 16px 12px;
          font-size: 13px;
          color: $danger;
        }
      }
    }
  }
}

// 打字机动画
@keyframes blink {
  0% {
    opacity: 0.2;
  }
  20% {
    opacity: 1;
  }
  100% {
    opacity: 0.2;
  }
}

// 弹窗样式（沿用原有）
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.6);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  backdrop-filter: blur(5px);
  
  .modal-container {
    background: white;
    width: 90%;
    max-width: 500px;
    border-radius: 20px;
    padding: 40px;
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
    
    .modal-step {
      text-align: center;
      
      .modal-title {
        color: $text-primary;
        font-size: 24px;
        font-weight: 600;
        margin-bottom: 30px;
      }
      
      .upload-area {
        border: 2px dashed $border-color;
        border-radius: 12px;
        padding: 40px 20px;
        margin-bottom: 20px;
        cursor: pointer;
        transition: all 0.3s;
        
        &:hover {
          border-color: $primary;
          background: rgba($primary, 0.05);
        }
        
        &.drag-over {
          border-color: $primary;
          background: rgba($primary, 0.1);
        }
        
        .upload-icon {
          font-size: 48px;
          color: $primary;
          margin-bottom: 16px;
        }
        
        .upload-text {
          color: $text-primary;
          font-size: 16px;
          margin-bottom: 8px;
        }
        
        .upload-hint {
          color: $text-secondary;
          font-size: 13px;
        }
        
        .file-input {
          display: none;
        }
        
        .select-file-btn {
          margin-top: 20px;
          padding: 8px 24px;
          background: $primary;
          border: none;
          border-radius: 30px;
          color: white;
          font-size: 14px;
          cursor: pointer;
          
          &:hover {
            background: $primary-dark;
          }
        }
      }
      
      .progress-bar {
        height: 6px;
        background: $bg-gray;
        border-radius: 3px;
        overflow: hidden;
        margin: 20px 0;
        position: relative;
        
        .progress-fill {
          height: 100%;
          background: $primary;
          transition: width 0.3s;
        }
        
        .progress-text {
          position: absolute;
          right: 0;
          top: -20px;
          font-size: 12px;
          color: $text-secondary;
        }
      }
      
      .error-message {
        color: $danger;
        font-size: 14px;
        margin-top: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 6px;
      }
      
      .skip-section {
        margin-top: 20px;
        text-align: center;
        
        .skip-btn {
          background: transparent;
          border: 1px solid $border-color;
          color: $text-regular;
          padding: 8px 24px;
          border-radius: 30px;
          font-size: 14px;
          cursor: pointer;
          transition: all 0.3s;
          
          &:hover {
            border-color: $primary;
            color: $primary;
          }
        }
      }
    }
    
    .ready-step {
      .success-icon {
        font-size: 64px;
        color: $success;
        margin-bottom: 20px;
        
        i {
          animation: scaleIn 0.5s;
        }
      }
      
      .file-info {
        color: $text-regular;
        font-size: 15px;
        margin: 20px 0;
        padding: 12px;
        background: $bg-gray;
        border-radius: 8px;
      }
      
      .start-btn-large {
        width: 100%;
        padding: 14px;
        background: $primary;
        border: none;
        border-radius: 30px;
        color: white;
        font-size: 18px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s;
        
        &:hover {
          background: $primary-dark;
          transform: translateY(-2px);
        }
      }
    }
  }
}

@keyframes scaleIn {
  from {
    transform: scale(0);
  }
  to {
    transform: scale(1);
  }
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.subtitle-fade-enter-active,
.subtitle-fade-leave-active {
  transition: opacity 0.4s ease;
}
.subtitle-fade-enter-from,
.subtitle-fade-leave-to {
  opacity: 0;
}

// 手机适配
@media (max-width: 768px) {
  .text-interview {
    .container {
      .top-bar {
        flex-direction: column;
        gap: 15px;
        
        .left-section {
          width: 100%;
          justify-content: space-between;
        }
        
        .action-buttons {
          width: 100%;
          flex-wrap: wrap;
          justify-content: center;
          
          button {
            flex: 1;
            justify-content: center;
          }
        }
      }
      
      .main-content-area {
        grid-template-columns: 1fr;
        gap: 20px;
        height: auto;
        min-height: 420px;
      }
    }
  }

}
</style>
