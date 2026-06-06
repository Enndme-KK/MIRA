<!-- src/views/Interview/DigitalHuman/index.vue -->
<template>
  <div class="digital-human-interview">
    <NavBar />

    <div v-if="isEnding" class="ending-overlay" aria-live="polite">
      <div class="ending-overlay-card">
        <p class="ending-overlay-title">正在生成综合评分报告</p>
        <p class="ending-overlay-hint">请稍候，完成后将跳转到面试记录</p>
      </div>
    </div>
    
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
          </div>
          
          <div class="action-buttons">
            <button class="add-questions-btn" :disabled="isEnding" @click="showAvatarConfig = !showAvatarConfig">
              <i class="fas fa-user-cog"></i> 形象配置
            </button>

            <button 
              v-if="interviewStarted"
              class="add-questions-btn"
              @click="sendCandidateAnswer"
              :disabled="isEnding || !candidateTranscript.trim() || aiTyping || isSubmitting || isVoiceBusy"
            >
              <i class="fas fa-paper-plane"></i> 提交本轮回答
            </button>

            <button
              v-if="interviewStarted && speechSupported"
              class="add-questions-btn"
              :disabled="isEnding || aiTyping || isSubmitting || voiceState === 'answering' || voiceState === 'speaking'"
              @click="speechListening ? stopBrowserSpeechInput() : startBrowserSpeechInput()"
            >
              <i class="fas" :class="speechListening ? 'fa-microphone-slash' : 'fa-microphone'"></i>
              {{ speechListening ? '停止语音输入' : '开始语音输入' }}
            </button>
            
            <!-- 开始面试按钮 - 只在面试开始前显示 -->
            <button 
              v-if="!interviewStarted"
              class="start-btn" 
              @click="startInterview"
              :disabled="isEnding || !canStartInterview"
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
              <i class="fas fa-stop"></i> 结束面试
            </button>
          </div>
        </div>

        <div v-if="runtimeBannerText" class="runtime-banner" :class="runtimeBannerType">
          <span>{{ runtimeBannerText }}</span>
        </div>

        <div v-if="showAvatarConfig" class="avatar-config-panel">
          <div class="config-grid">
            <div class="config-item">
              <label>推荐方案</label>
              <select v-model="avatarPresetId" @change="applyPresetProfile">
                <option v-for="item in AVATAR_PRESETS" :key="item.id" :value="item.id">{{ item.name }}</option>
              </select>
            </div>
            <div class="config-item">
              <label>形象ID（avatar_id）</label>
              <select v-model="avatarSelectValue" class="config-select">
                <option value="">场景默认</option>
                <option v-for="item in AVATAR_ID_OPTIONS" :key="item.value" :value="item.value">
                  {{ item.value }}
                </option>
                <option value="__custom__">自定义输入</option>
              </select>
              <input
                v-if="avatarSelectValue === '__custom__'"
                v-model="avatarIdInput"
                placeholder="请输入自定义 avatar_id"
              />
            </div>
            <div class="config-item">
              <label>声音ID（vcn）</label>
              <select v-model="voiceSelectValue" class="config-select">
                <option value="">场景默认</option>
                <option v-for="item in VOICE_ID_OPTIONS" :key="item.value" :value="item.value">
                  {{ item.label }}
                </option>
                <option value="__custom__">自定义输入</option>
              </select>
              <input
                v-if="voiceSelectValue === '__custom__'"
                v-model="voiceIdInput"
                placeholder="请输入自定义 vcn"
              />
            </div>
          </div>
          <p class="config-hint">可随时切换形象/声音，修改后点击下方「应用并重连数字人」生效</p>
          <div class="config-actions">
            <button class="add-questions-btn" @click="applyJobRecommendedAvatar">按岗位一键推荐</button>
            <button class="start-btn" :disabled="!interviewStarted" @click="applyAvatarConfig">应用并重连数字人</button>
          </div>
        </div>
        
        <!-- 视频区域 -->
        <div class="video-section">
          <!-- 左侧：数字人面试官 -->
          <div class="video-container left">
            <div class="video-label">AI面试官</div>
            <div class="video-stage avatar-stage">
              <div ref="avatarWrapperRef" class="sdk-wrapper"></div>
              <div v-if="!avatarReady" class="video-fallback">
                <div class="avatar-icon">AI</div>
                <p>{{ jobName }} 数字面试官</p>
              </div>
              <div class="status-tag" :class="{ active: avatarReady }">
                {{ interviewStarted ? avatarStatusText : '等待开始' }}
              </div>

              <!-- 数字人字幕 -->
              <transition name="subtitle-fade">
                <div v-if="avatarSubtitle" class="avatar-subtitle">
                  <span>{{ avatarSubtitle }}</span>
                </div>
              </transition>
            </div>
          </div>
          
          <!-- 右侧：面试者视频 -->
          <div class="video-container right">
            <div class="video-label">我</div>
            <div class="video-stage candidate-stage">
              <video
                v-show="cameraEnabled && cameraReady"
                ref="candidateVideoRef"
                class="candidate-video"
                autoplay
                muted
                playsinline
              ></video>
              <div v-if="!cameraReady || !cameraEnabled" class="video-fallback">
                <div class="avatar-icon">ME</div>
                <p>{{ cameraEnabled ? '摄像头准备中' : '摄像头已关闭' }}</p>
              </div>
              <div class="status-tag" :class="{ active: cameraReady && cameraEnabled }">
                {{ cameraStatusText }}
              </div>

              <div v-if="interviewStarted" class="voice-status-tag" :class="voiceStateClass">
                {{ voiceStatusText }}
              </div>

              <div v-if="interviewStarted && emotionEnabled" class="emotion-hint-tag">
                {{ emotionLabel ? `表情：${emotionLabel}` : '表情分析中…' }}
              </div>

              <!-- 面试者当前回答（可编辑） -->
              <div v-if="interviewStarted" class="candidate-answer-overlay">
                <textarea
                  v-model="candidateTranscript"
                  class="candidate-answer-textarea"
                  placeholder="语音识别结果会出现在这里，你可以直接修改后提交…"
                  :disabled="isEnding || aiTyping || isSubmitting || voiceState === 'answering' || voiceState === 'speaking'"
                  @keydown.enter.ctrl.prevent="sendCandidateAnswer"
                ></textarea>
                <div class="candidate-answer-meta">
                  <span>{{ voiceSourceLabel }}</span>
                  <span v-if="asrLiveLine" class="asr-live-line">{{ asrLiveLine }}</span>
                  <span v-if="voiceDebugText" class="voice-debug">{{ voiceDebugText }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="transcript-panel" v-if="false">
          <div class="panel-title">
            实时转文字（仅本场会话展示，不保留历史）
            <span class="progress-text">已完成 {{ backendQuestionCount }}/{{ totalQuestions }} 问</span>
          </div>
          <div class="transcript-grid">
            <div class="transcript-box">
              <div class="box-title">面试官转写</div>
              <textarea :value="interviewerTranscript" readonly></textarea>
            </div>
            <div class="transcript-box">
              <div class="box-title">考生转写</div>
              <textarea
                v-model="candidateTranscript"
                placeholder="请输入（或接入语音转写）你的本轮回答"
                :disabled="aiTyping || isSubmitting"
              ></textarea>
            </div>
          </div>
          <div class="panel-actions">
            <button class="start-btn" @click="sendCandidateAnswer" :disabled="!candidateTranscript.trim() || aiTyping || isSubmitting">
              <i class="fas fa-paper-plane"></i> 提交本轮回答
            </button>
            <button
              v-if="speechSupported"
              class="add-questions-btn"
              :disabled="!interviewStarted"
              @click="speechListening ? speech.stop() : speech.start()"
            >
              <i class="fas" :class="speechListening ? 'fa-microphone-slash' : 'fa-microphone'"></i>
              {{ speechListening ? '停止识别' : '语音输入' }}
            </button>
            <span v-if="interviewError" class="error-text">{{ interviewError }}</span>
            <span v-if="speechErrorText" class="error-text">{{ speechErrorText }}</span>
          </div>
        </div>
      </div>
    </div>
    <FooterSection />
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, nextTick, markRaw } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import NavBar from '@/views/Home/components/NavBar.vue'
import FooterSection from '@/views/Home/components/FooterSection.vue'
import { addInterviewRecord, getStoredAuthToken } from '@/shared/data.js'
import { chatInterview, createSessionId, endInterviewSession, extendInterview, fetchAliyunRealtimeAsrToken, finalizeInterview } from '@/api/interview.js'
import AvatarPlatform, {
  SDKEvents,
  PlayerEvents
} from '../../../../../avatar-sdk-web_demo/avatar-sdk-web_demo/src/testSdk/3.1.2.1002/avatar-sdk-web_3.1.2.1002/index.js'
import { useAudioRecorder } from './composables/useAudioRecorder.js'
import { useAliyunSpeechRecognizer } from './composables/useAliyunSpeechRecognizer.js'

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

// 数字人鉴权与场景：在 MIRA/.env 配置 VITE_AVATAR_*；换账号或新场景时改 env 并重启 dev。
// 形象/音色 ID 列表见下方 AVATAR_ID_OPTIONS、VOICE_ID_OPTIONS（控制台新授权的形象把 value 加进数组即可）。
const AVATAR_API_INFO = {
  serverUrl: import.meta.env.VITE_AVATAR_SERVER_URL || 'wss://avatar.cn-huadong-1.xf-yun.com/v1/interact',
  appId: import.meta.env.VITE_AVATAR_APP_ID || '',
  apiKey: import.meta.env.VITE_AVATAR_API_KEY || '',
  apiSecret: import.meta.env.VITE_AVATAR_API_SECRET || '',
  sceneId: import.meta.env.VITE_AVATAR_SCENE_ID || ''
}

const AVATAR_PRESETS = [
  { id: 'default', name: '场景默认（推荐）', avatarId: '', voiceId: '' },
  { id: 'frontend', name: '前端岗位推荐', avatarId: '', voiceId: 'x4_yezi' },
  { id: 'backend', name: '后端岗位推荐', avatarId: '', voiceId: 'x4_yiting' },
  { id: 'algorithm', name: '算法岗位推荐', avatarId: '', voiceId: 'x4_lingxiaoqi_oral' }
]
// 前 4 项为接口服务「形象列表」里已确认的；其余为账号已授权，是否在本场景可用需实际尝试
const AVATAR_ID_OPTIONS = [
  { value: '110264001', label: '晓雯（110264001）' },
  { value: '111165001', label: '昭昭（111165001）' },
  { value: '111181001', label: '易声（111181001）' },
  { value: '110332016', label: '沐沐（110332016）' },
  { value: '110335005', label: 'Linna（110335005）' },
  { value: '110022005', label: '晓云（110022005）' },
  { value: '110314007', label: '晓宁（110314007）' },
  { value: '110022010', label: '晓云（110022010）' },
  { value: '110022006', label: '晓云（110022006）' },
  { value: '111204007', label: '安怡（111204007）' }
]
const VOICE_ID_OPTIONS = [
  { value: 'x4_yezi', label: '小蕾 - x4_yezi' },
  { value: 'x4_lingxiaoqi_oral', label: '聆小琪 - x4_lingxiaoqi_oral' },
  { value: 'x4_yiting', label: '小娟-温情4.0 - x4_yiting' },
  { value: 'x4_yuexiaoni_assist', label: '悦小妮 - x4_yuexiaoni_assist' },
  { value: 'x4_lingxiaoyu_assist', label: '聆小瑜 - x4_lingxiaoyu_assist' },
  { value: 'x4_lingxiaoying_assist', label: '聆小璎-助理 - x4_lingxiaoying_assist' },
  { value: 'x4_mingge', label: '天明 - x4_mingge' }
]
const AVATAR_ID_VALUE_SET = new Set(AVATAR_ID_OPTIONS.map((item) => item.value))
const VOICE_ID_VALUE_SET = new Set(VOICE_ID_OPTIONS.map((item) => item.value))

// ==================== 弹窗状态 ====================
const showResumeModal = ref(false)
const isDragOver = ref(false)
const fileInput = ref(null)
const uploadProgress = ref(0)
const uploadError = ref('')
const resumeUploaded = ref(false)
const uploadedFileName = ref('')

const interviewStarted = ref(false)
const canStartInterview = ref(false)
const startTime = ref(null)
const timerInterval = ref(null)
const elapsedSeconds = ref(0)
const currentSessionId = ref('')
const interviewerTranscript = ref('')
const candidateTranscript = ref('')
const backendQuestionCount = ref(0)
const totalQuestions = ref(6)
const aiTyping = ref(false)
const isSubmitting = ref(false)
const interviewError = ref('')
const isEnding = ref(false)

const transcriptMessages = ref([])
const emotionCounts = ref({})
const emotionLabel = ref('')
const emotionEnabled = ref(false)
let emotionTimer = null
const avatarWrapperRef = ref(null)
const candidateVideoRef = ref(null)
const avatarReady = ref(false)
const cameraReady = ref(false)
const cameraEnabled = ref(true)
const avatarStatusText = ref('等待初始化')
const avatarSubtitle = ref('')         // 数字人字幕
let subtitleTimer = null
let avatarSdkInstance = null
let candidateStream = null
const avatarPresetId = ref('default')
const avatarSelectValue = ref('')
const avatarIdInput = ref('')
const voiceSelectValue = ref('')
const voiceIdInput = ref('')
const showAvatarConfig = ref(false)
const voiceState = ref('idle')
const voiceSource = ref('manual')
const voiceDebugText = ref('')
const browserSpeechCommitted = ref('')
const browserSpeechInterim = ref('')
/** 仅底部展示的实时识别预览；定稿写入 browserSpeechCommitted 后再同步到 textarea */
const asrLiveLine = ref('')
let autoSubmitTimer = null

const applyCommittedToTextarea = () => {
  candidateTranscript.value = String(browserSpeechCommitted.value || '').trim()
}

const appendSpeechText = (text) => {
  const clean = String(text || '').trim()
  if (!clean) return
  voiceSource.value = 'aliyun'
  voiceDebugText.value = '阿里云已识别到当前语句，静音后会自动提交给 AI，也可以手动编辑后提交'
  browserSpeechCommitted.value = browserSpeechCommitted.value
    ? `${browserSpeechCommitted.value}${browserSpeechCommitted.value.endsWith(' ') ? '' : ' '}${clean}`
    : clean
  browserSpeechInterim.value = ''
  asrLiveLine.value = ''
  applyCommittedToTextarea()
}
const speech = useAliyunSpeechRecognizer({
  getTokenBundle: fetchAliyunRealtimeAsrToken,
  onFinalText: appendSpeechText,
  onInterimText: (text) => {
    browserSpeechInterim.value = String(text || '').trim()
    asrLiveLine.value = browserSpeechInterim.value
    if (browserSpeechInterim.value) {
      voiceSource.value = 'aliyun'
      voiceDebugText.value = '实时字稿见下方横条，整句确认后会写入上方编辑框'
    }
  },
  onStateChange: ({ listening, error }) => {
    if (voiceState.value !== 'answering' && voiceState.value !== 'speaking') {
      voiceState.value = listening ? 'recording' : 'idle'
    }
    if (error) {
      voiceDebugText.value = `阿里云实时识别已中断：${error}`
    }
  }
})
const recorder = useAudioRecorder({
  targetSampleRate: 16000,
  silenceThreshold: 0.01,
  silenceDurationMs: 40000,
  minRecordMs: 1000,
  onChunk: ({ pcm16Buffer }) => {
    speech.sendAudioChunk(pcm16Buffer)
  },
  onSilenceStop: () => {
    stopBrowserSpeechInput({ autoSubmit: true })
  },
})
const speechSupported = computed(() => speech.supported.value)
const speechListening = computed(() => speech.listening.value)
const speechErrorText = computed(() => speech.errorText.value)
const speechStatusText = computed(() => speech.statusText.value)
const voiceStatusMap = {
  idle: '等待作答',
  recording: '语音输入中',
  recognizing: '识别中',
  answering: 'AI 生成中',
  speaking: '数字人播报中'
}
const voiceStatusText = computed(() => voiceStatusMap[voiceState.value] || '等待作答')
const voiceStateClass = computed(() => `is-${voiceState.value}`)
const isVoiceBusy = computed(() => ['answering', 'speaking'].includes(voiceState.value))
const voiceSourceLabel = computed(() => {
  if (voiceSource.value === 'aliyun') return '当前输入来源：阿里云实时语音识别'
  return '当前输入来源：手动输入'
})
const runtimeBannerText = computed(() => {
  const text = String(interviewError.value || speechErrorText.value || speechStatusText.value || '').trim()
  return text
})
const runtimeBannerType = computed(() => {
  if (interviewError.value) return 'is-error'
  if (speechErrorText.value) return 'is-warning'
  return 'is-neutral'
})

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

const cameraStatusText = computed(() => {
  if (!interviewStarted.value) return '未开启'
  if (!cameraEnabled.value) return '已关闭'
  return cameraReady.value ? '连接中' : '初始化中'
})

const safeStringifyError = (error) => {
  try {
    return JSON.stringify(error, Object.getOwnPropertyNames(error || {}), 2)
  } catch (_) {
    return String(error || '')
  }
}

const normalizeAvatarError = (error, fallback = '数字人连接失败') => {
  const message = String(
    error?.message ||
    error?.msg ||
    error?.errorMsg ||
    error?.reason ||
    fallback
  )
  const code = error?.code || error?.errorCode || error?.status || ''
  const details = safeStringifyError(error)
  let userMessage = message
  if (/avatar_id\s*is\s*invalid/i.test(message)) userMessage = '当前场景不支持该数字人形象，请更换 avatar_id 或调整 scene 配置。'
  else if (/scene|场景/i.test(message)) userMessage = '数字人场景配置异常，请检查 sceneId 与场景可用形象。'
  else if (/auth|token|signature|鉴权|permission|403/i.test(message)) userMessage = '数字人鉴权失败，请检查 appId、apiKey、apiSecret。'
  else if (/connect|websocket|network|timeout|连接/i.test(message)) userMessage = '数字人服务连接失败，请检查网络、服务地址或场景状态。'
  return {
    message,
    code,
    details,
    userMessage,
  }
}

const applyAvatarError = (label, error, fallback = '数字人连接失败') => {
  const normalized = normalizeAvatarError(error, fallback)
  console.error(`${label}`, normalized)
  interviewError.value = normalized.code
    ? `${normalized.userMessage}（${normalized.code}）`
    : normalized.userMessage
  voiceDebugText.value = `${label}: ${normalized.message}`
  return normalized
}

/**
 * 从用户输入中提取纯 vcn ID（如 "小娟-温情4.0 - x4_yiting" → "x4_yiting"）
 * 支持 "名字 - id" / "名字(id)" 两种格式，否则直接返回原值。
 */
const sanitizeVcnId = (raw) => {
  const s = String(raw || '').trim()
  // 格式: "XXX - x4_yyy"
  const dashMatch = s.match(/[-－]\s*(x\d+_\S+)\s*$/)
  if (dashMatch) return dashMatch[1]
  // 格式: "XXX（x4_yyy）" or "(x4_yyy)"
  const parenMatch = s.match(/[（(](x\d+_\S+)[）)]/)
  if (parenMatch) return parenMatch[1]
  // 纯 ID 本身（x4_xxx）
  const pureMatch = s.match(/^(x\d+_\S+)$/)
  if (pureMatch) return pureMatch[1]
  return ''
}

/**
 * 从用户输入中提取纯数字 avatar_id（去掉括号/中文说明）
 */
const sanitizeAvatarId = (raw) => {
  const s = String(raw || '').trim()
  // 格式: "晓云（11022010）"
  const parenMatch = s.match(/[（(](\d+)[）)]/)
  if (parenMatch) return parenMatch[1]
  // 纯数字
  const numMatch = s.match(/^(\d+)$/)
  if (numMatch) return numMatch[1]
  return ''
}

const normalizeAvatarConfigSelection = () => {
  const profile = AVATAR_PRESETS.find((x) => x.id === avatarPresetId.value) || AVATAR_PRESETS[0]
  if (avatarSelectValue.value !== '__custom__' && avatarSelectValue.value && !AVATAR_ID_VALUE_SET.has(avatarSelectValue.value)) {
    avatarSelectValue.value = profile.avatarId || ''
  }
  if (voiceSelectValue.value !== '__custom__' && voiceSelectValue.value && !VOICE_ID_VALUE_SET.has(voiceSelectValue.value)) {
    voiceSelectValue.value = profile.voiceId || ''
  }
  if (avatarSelectValue.value !== '__custom__') avatarIdInput.value = ''
  if (voiceSelectValue.value !== '__custom__') voiceIdInput.value = ''
}

const buildAvatarGlobalParams = (override = {}) => {
  normalizeAvatarConfigSelection()
  const profile = AVATAR_PRESETS.find((x) => x.id === avatarPresetId.value) || AVATAR_PRESETS[0]
  const hasAvatarOverride = Object.prototype.hasOwnProperty.call(override, 'avatarId')
  const hasVoiceOverride = Object.prototype.hasOwnProperty.call(override, 'voiceId')
  const selectAvatarId = hasAvatarOverride
    ? override.avatarId
    : (avatarSelectValue.value === '__custom__' ? avatarIdInput.value : avatarSelectValue.value)
  const selectVoiceId = hasVoiceOverride
    ? override.voiceId
    : (voiceSelectValue.value === '__custom__' ? voiceIdInput.value : voiceSelectValue.value)
  // Keep avatar_id opt-in only: if not explicitly selected/input, do not infer from preset.
  const avatarSource = hasAvatarOverride
    ? selectAvatarId
    : (selectAvatarId || '')
  const voiceSource = hasVoiceOverride
    ? selectVoiceId
    : (selectVoiceId || profile.voiceId || '')
  let finalAvatarId = sanitizeAvatarId(String(avatarSource || '').trim())
  let finalVoiceId = sanitizeVcnId(String(voiceSource || '').trim())
  // SDK start() 要求 avatar_id 与 vcn 均为非空（truthy），否则抛 InvalidParam: 必要参数缺失
  if (!finalAvatarId) finalAvatarId = AVATAR_ID_OPTIONS[0].value
  if (!finalVoiceId) finalVoiceId = VOICE_ID_OPTIONS[0].value
  // 与 avatar-sdk-web_demo 一致：avatar 含 mask_region，tts 必须始终带 vcn
  const avatar = {
    avatar_id: finalAvatarId,
    width: 720,
    height: 1280,
    mask_region: [0, 0, 1080, 1920],
    scale: 1,
    move_h: 0,
    move_v: 0,
    audio_format: 1
  }
  const tts = {
    vcn: finalVoiceId,
    speed: 50,
    pitch: 50,
    volume: 100
  }

  return {
    avatar_dispatch: { interactive_mode: 1, content_analysis: 0 },
    stream: {
      protocol: 'xrtc',
      alpha: 0,
      bitrate: 1000000,
      fps: 25
    },
    avatar,
    tts,
    subtitle: {
      subtitle: 0,
      font_color: '#ffffff'
    }
  }
}

const applyJobRecommendedAvatar = () => {
  const j = String(jobId.value || '').toLowerCase()
  if (j.includes('java') || j.includes('backend')) avatarPresetId.value = 'backend'
  else if (j.includes('python') || j.includes('algorithm')) avatarPresetId.value = 'algorithm'
  else avatarPresetId.value = 'frontend'
  applyPresetProfile()
}

const applyPresetProfile = () => {
  const profile = AVATAR_PRESETS.find((x) => x.id === avatarPresetId.value) || AVATAR_PRESETS[0]
  avatarSelectValue.value = profile.avatarId || ''
  voiceSelectValue.value = profile.voiceId || ''
  avatarIdInput.value = ''
  voiceIdInput.value = ''
}

const applyAvatarConfig = async () => {
  if (!interviewStarted.value) return
  await resetRealtimePanels()
}

const destroyAvatarScene = () => {
  try {
    avatarSdkInstance?.stop?.()
    avatarSdkInstance?.destroy?.()
  } catch (e) {
    console.warn('销毁数字人实例失败', e)
  } finally {
    avatarSdkInstance = null
    avatarReady.value = false
    avatarStatusText.value = '等待初始化'
    if (avatarWrapperRef.value) {
      avatarWrapperRef.value.innerHTML = ''
    }
  }
}

const stopEmotionCapture = () => {
  if (emotionTimer) {
    clearInterval(emotionTimer)
    emotionTimer = null
  }
  emotionEnabled.value = false
  emotionLabel.value = ''
}

const captureAndAnalyzeEmotion = async () => {
  const video = candidateVideoRef.value
  if (!video || video.readyState < 2 || !cameraEnabled.value) return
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
    } catch (_) {
      // 静默失败
    }
  }, 'image/jpeg', 0.8)
}

const startEmotionCapture = () => {
  stopEmotionCapture()
  emotionCounts.value = {}
  emotionLabel.value = ''
  if (!interviewStarted.value || !cameraReady.value || !cameraEnabled.value) {
    emotionEnabled.value = false
    return
  }
  emotionEnabled.value = true
  emotionTimer = setInterval(captureAndAnalyzeEmotion, 5000)
}

const destroyCandidateCamera = () => {
  stopEmotionCapture()
  try {
    candidateStream?.getTracks?.().forEach((track) => track.stop())
  } catch (e) {
    console.warn('关闭摄像头失败', e)
  } finally {
    candidateStream = null
    cameraReady.value = false
    if (candidateVideoRef.value) {
      candidateVideoRef.value.srcObject = null
    }
  }
}

const initCandidateCamera = async () => {
  if (!cameraEnabled.value) return
  destroyCandidateCamera()
  const stream = await navigator.mediaDevices.getUserMedia({
    video: true,
    audio: false
  })
  candidateStream = stream
  if (candidateVideoRef.value) {
    candidateVideoRef.value.srcObject = stream
    await candidateVideoRef.value.play().catch(() => {})
  }
  cameraReady.value = true
}

const initAvatarScene = async () => {
  if (!avatarWrapperRef.value) return
  destroyAvatarScene()
  let instance = null
  try {
    instance = markRaw(new AvatarPlatform({
      useInlinePlayer: true,
      binaryData: false
    }))
    instance.removeAllListeners?.()
    instance
      .on?.(SDKEvents.connected, () => {
        avatarStatusText.value = '已连接'
      })
      .on?.(SDKEvents.stream_start, () => {
        avatarStatusText.value = '播放中'
      })
      .on?.(SDKEvents.error, (error) => {
        applyAvatarError('数字人 SDK 错误', error)
        avatarStatusText.value = '连接失败'
      })
      .on?.(SDKEvents.disconnected, () => {
        avatarReady.value = false
        avatarStatusText.value = '已断开'
      })

    const doStart = async (inst, params) => {
      console.log('[DigitalHuman] setGlobalParams →', JSON.stringify(params))
      inst.setApiInfo(AVATAR_API_INFO)
      inst.setGlobalParams(params)
      await inst.start({ wrapper: avatarWrapperRef.value })
    }

    const bindInstanceEvents = (inst) => {
      inst.removeAllListeners?.()
      inst
        .on?.(SDKEvents.connected, () => { avatarStatusText.value = '已连接' })
        .on?.(SDKEvents.stream_start, () => { avatarStatusText.value = '播放中' })
        .on?.(SDKEvents.error, (error) => {
          applyAvatarError('数字人 SDK 错误', error)
          avatarStatusText.value = '连接失败'
        })
        .on?.(SDKEvents.disconnected, () => {
          avatarReady.value = false
          avatarStatusText.value = '已断开'
        })
    }

    let started = false
    try {
      await doStart(instance, buildAvatarGlobalParams())
      started = true
    } catch (startError) {
      const errMsg = String(startError?.message || '')
      const isAvatarInvalid = /avatar_id\s*is\s*invalid/i.test(errMsg)
      // 仅当用户选的是「场景默认」（未手动选形象）时才自动尝试其他形象；用户已手动选择时不再覆盖
      const userHadSceneDefault = avatarSelectValue.value === ''
      if (isAvatarInvalid && userHadSceneDefault) {
        const otherAvatars = AVATAR_ID_OPTIONS.slice(1)
        for (const opt of otherAvatars) {
          try {
            try { instance.stop?.() } catch (_) {}
            try { instance.destroy?.() } catch (_) {}
            instance = markRaw(new AvatarPlatform({ useInlinePlayer: true, binaryData: false }))
            bindInstanceEvents(instance)
            await doStart(instance, buildAvatarGlobalParams({ avatarId: opt.value }))
            avatarSelectValue.value = opt.value
            interviewError.value = '当前场景已自动切换为可用形象：' + (opt.label || opt.value)
            started = true
            break
          } catch (_) {
            continue
          }
        }
      } else if (isAvatarInvalid && !userHadSceneDefault) {
        interviewError.value =
          '当前场景不支持所选形象（' + (avatarSelectValue.value || '') + '）。' +
          '账号下形象「已授权」只表示有使用权限，具体可用形象由当前场景（scene）在讯飞后台的配置决定，请在讯飞开放平台中打开本场景，将需要使用的形象加入该场景的可用形象列表。'
      }
      const skipDefaultRetry = isAvatarInvalid && !userHadSceneDefault
      if (skipDefaultRetry) {
        try { instance?.stop?.() } catch (_) {}
        try { instance?.destroy?.() } catch (_) {}
        instance = null
        avatarStatusText.value = '所选形象不可用，请更换'
      }
      if (!started && !skipDefaultRetry) {
        console.warn('[DigitalHuman] 首次启动失败，销毁后用默认形象重试', startError)
        try { instance.stop?.() } catch (_) {}
        try { instance.destroy?.() } catch (_) {}
        instance = markRaw(new AvatarPlatform({ useInlinePlayer: true, binaryData: false }))
        bindInstanceEvents(instance)
        avatarSelectValue.value = ''
        avatarIdInput.value = ''
        await doStart(instance, buildAvatarGlobalParams({ avatarId: '' }))
        interviewError.value = '首次启动失败，已自动改用默认形象。'
        started = true
      }
    }

    if (instance) {
      instance.player?.removeAllListeners?.()
      instance.player
        ?.on?.(PlayerEvents.playing, () => {
          avatarReady.value = true
          avatarStatusText.value = '面试进行中'
        })
        ?.on?.(PlayerEvents.error, (error) => {
          applyAvatarError('数字人播放器错误', error, '数字人播放器初始化失败')
          avatarStatusText.value = '播放异常'
        })
      avatarSdkInstance = instance
    } else {
      avatarSdkInstance = null
    }
  } catch (e) {
    applyAvatarError('数字人初始化失败', e, '数字人初始化失败')
    avatarStatusText.value = '初始化失败'
    const msg = e?.message || ''
    const isConnectError = /连接|connect|CONNECTION|ws|websocket/i.test(msg)
    interviewError.value = isConnectError
      ? '数字人服务连接失败（网络或配置问题），可继续使用下方文字面试'
      : (msg || '数字人初始化失败，请检查形象ID/声音ID/场景配置')
    try {
      instance?.destroy?.()
    } catch (_) {
      // noop
    }
  }
}

const speakAsAvatar = async (text) => {
  const raw = String(text || '').trim()
  if (!raw) return
  voiceState.value = 'speaking'
  stopBrowserSpeechInput()
  const pureText = raw
    .replace(/上一题点评：/g, '')
    .replace(/第\d+问（[^）]+）：/g, '')
    .replace(/\n+/g, '。')
    .trim()
  // 更新字幕
  avatarSubtitle.value = pureText
  if (subtitleTimer) clearTimeout(subtitleTimer)
  subtitleTimer = setTimeout(() => { avatarSubtitle.value = '' }, Math.max(3000, pureText.length * 220))
  if (!avatarSdkInstance) {
    voiceState.value = 'idle'
    return
  }
  await avatarSdkInstance.writeText(pureText).catch((e) => {
    applyAvatarError('数字人播报失败', e, '数字人播报失败')
  })
  voiceState.value = 'idle'
}

const startBrowserSpeechInput = () => {
  if (autoSubmitTimer) {
    clearTimeout(autoSubmitTimer)
    autoSubmitTimer = null
  }
  browserSpeechCommitted.value = String(candidateTranscript.value || '').trim()
  browserSpeechInterim.value = ''
  asrLiveLine.value = ''
  speech.start()
    .then(async (started) => {
      if (!started) {
        voiceDebugText.value = speechErrorText.value || speechStatusText.value || '阿里云实时语音识别启动失败'
        return
      }
      const recorderStarted = await recorder.start()
      if (!recorderStarted) {
        speech.stop()
        voiceDebugText.value = recorder.errorText.value || '麦克风启动失败'
        return
      }
      voiceSource.value = 'aliyun'
      voiceState.value = 'recording'
      voiceDebugText.value = '阿里云实时识别已启动，请开始作答，静音后会自动提交'
    })
    .catch((error) => {
      voiceDebugText.value = error?.message || '阿里云实时语音识别启动失败'
    })
}

const stopBrowserSpeechInput = async ({ autoSubmit = false } = {}) => {
  if (!autoSubmit && autoSubmitTimer) {
    clearTimeout(autoSubmitTimer)
    autoSubmitTimer = null
  }
  await recorder.stop().catch(() => null)
  if (browserSpeechInterim.value) {
    browserSpeechCommitted.value = [browserSpeechCommitted.value, browserSpeechInterim.value]
      .map((item) => String(item || '').trim())
      .filter(Boolean)
      .join(' ')
      .trim()
    browserSpeechInterim.value = ''
    asrLiveLine.value = ''
    applyCommittedToTextarea()
  }
  speech.stop()
  if (voiceState.value === 'recording' || voiceState.value === 'recognizing') {
    voiceState.value = 'idle'
  }
  if (autoSubmit) {
    voiceDebugText.value = '识别结束，正在把字幕提交给 AI...'
    if (autoSubmitTimer) clearTimeout(autoSubmitTimer)
    autoSubmitTimer = setTimeout(() => {
      autoSubmitTimer = null
      const answerText = String(candidateTranscript.value || '').trim()
      if (answerText && !aiTyping.value && !isSubmitting.value && interviewStarted.value) {
        sendCandidateAnswer({ answerText, autoTriggered: true })
      }
    }, 800)
  }
}

const initRealtimePanels = async () => {
  interviewError.value = ''
  avatarStatusText.value = '初始化中'
  await nextTick()
  await Promise.allSettled([initAvatarScene(), initCandidateCamera()])
}

const resetRealtimePanels = async () => {
  if (!interviewStarted.value) return
  stopEmotionCapture()
  await initRealtimePanels()
  startEmotionCapture()
  await speakAsAvatar(interviewerTranscript.value)
}

const toggleCandidateCamera = async () => {
  if (!interviewStarted.value) return
  if (cameraEnabled.value) {
    stopEmotionCapture()
    cameraEnabled.value = false
    destroyCandidateCamera()
    return
  }
  cameraEnabled.value = true
  await initCandidateCamera().catch((e) => {
    console.error(e)
    interviewError.value = e.message || '摄像头开启失败'
  })
  startEmotionCapture()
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

// 上传文件（模拟）- 优化速度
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
      uploadProgress.value += 20 // 每次增加20%，更快
    } else {
      clearInterval(interval)
      // 减少延迟时间
      setTimeout(() => {
        resumeUploaded.value = true
        canStartInterview.value = true
      }, 100) // 从500ms改为100ms
    }
  }, 100) // 从200ms改为100ms
}

// 跳过上传
const skipUpload = () => {
  uploadedFileName.value = '已跳过上传'
  resumeUploaded.value = true
  canStartInterview.value = true
}

// 从弹窗开始面试
const addSixQuestions = () => {
  if (!currentSessionId.value) return
  extendInterview(currentSessionId.value, 6)
    .then((res) => {
      totalQuestions.value = Number(res.total_questions || totalQuestions.value + 6)
      interviewerTranscript.value = `已为你追加 6 题，当前总题数上限：${totalQuestions.value}。请继续作答。`
      speakAsAvatar(interviewerTranscript.value)
    })
    .catch((e) => {
      interviewError.value = e.message || '追加题目失败'
    })
}

const startInterview = async () => {
  if (!canStartInterview.value) return
  currentSessionId.value = createSessionId('video')
  interviewStarted.value = true
  startTime.value = Date.now()
  backendQuestionCount.value = 0
  totalQuestions.value = 6
  transcriptMessages.value = []
  emotionCounts.value = {}
  interviewError.value = ''
  voiceState.value = 'idle'
  voiceSource.value = 'manual'
  voiceDebugText.value = speech.supported.value ? '可点击“开始语音输入”，阿里云会把你的话实时转成字幕，静音后自动提交' : '当前浏览器不支持实时语音能力，请改用文本输入'
  interviewerTranscript.value = '你好，请先做自我介绍，并说明你面试的岗位方向。'
  transcriptMessages.value.push({
    role: 'assistant',
    content: interviewerTranscript.value,
    time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  })
  candidateTranscript.value = ''
  cameraEnabled.value = true
  
  timerInterval.value = setInterval(() => {
    if (startTime.value) {
      elapsedSeconds.value = Math.floor((Date.now() - startTime.value) / 1000)
    }
  }, 1000)

  await initRealtimePanels()
  startEmotionCapture()
  await speakAsAvatar(interviewerTranscript.value)
}

const sendCandidateAnswer = async ({ answerText = '', autoTriggered = false } = {}) => {
  const finalAnswer = String(answerText || candidateTranscript.value || '').trim()
  if (!interviewStarted.value || isEnding.value || !finalAnswer || aiTyping.value || isSubmitting.value) return
  if (autoSubmitTimer) {
    clearTimeout(autoSubmitTimer)
    autoSubmitTimer = null
  }
  interviewError.value = ''
  await stopBrowserSpeechInput()
  browserSpeechCommitted.value = ''
  browserSpeechInterim.value = ''
  asrLiveLine.value = ''
  const answer = finalAnswer
  candidateTranscript.value = ''
  transcriptMessages.value.push({ role: 'user', content: answer, time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' }) })

  aiTyping.value = true
  isSubmitting.value = true
  voiceState.value = 'answering'
  if (autoTriggered) {
    voiceDebugText.value = '已自动提交给 AI，正在生成回答...'
  }
  try {
    const res = await chatInterview({
      session_id: currentSessionId.value,
      mode: 'interview',
      job: jobName.value,
      messages: transcriptMessages.value.map(item => ({ role: item.role, content: item.content }))
    })
    const reply = res.reply || '已收到，请继续。'
    transcriptMessages.value.push({ role: 'assistant', content: reply, time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' }) })
    interviewerTranscript.value = reply
    backendQuestionCount.value = Number(res.question_count || backendQuestionCount.value)
    totalQuestions.value = Number(res.total_questions || totalQuestions.value)
    await speakAsAvatar(reply)
  } catch (e) {
    interviewError.value = e.message || '提交失败，请稍后再试'
  } finally {
    aiTyping.value = false
    isSubmitting.value = false
    if (voiceState.value !== 'speaking') {
      voiceState.value = 'idle'
    }
  }
}

const endInterview = async () => {
  if (!interviewStarted.value || !currentSessionId.value || isEnding.value) return
  isEnding.value = true
  interviewError.value = ''
  const sid = currentSessionId.value
  try {
    stopEmotionCapture()
    const snapshotCounts = { ...emotionCounts.value }
    const userAnswers = transcriptMessages.value
      .filter(item => item.role === 'user')
      .map(item => item.content)
      .join('\n')
    const finalRes = await finalizeInterview({
      session_id: sid,
      interview_source: 'digital_human',
      interview_type: 'video',
      job: jobName.value,
      transcript: transcriptMessages.value.map(item => ({ role: item.role, content: item.content })),
      fluency_text: userAnswers,
      duration_sec: elapsedSeconds.value,
      emotion_counts: Object.keys(snapshotCounts).length ? snapshotCounts : {},
      generate_pdf: true
    })
    const total100 = Number(finalRes.total || 0)
    const status = String(finalRes.status || 'ok')
    addInterviewRecord({
      sessionId: sid,
      type: 'video',
      date: new Date().toLocaleDateString('zh-CN'),
      time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' }),
      topic: `${jobName.value}视频面试`,
      duration: Math.max(1, Math.round(elapsedSeconds.value / 60)),
      rounds: transcriptMessages.value.filter(item => item.role === 'user').length,
      score: Number((total100 / 20).toFixed(1)),
      score100: total100,
      tags: [jobName.value, '视频面试'],
      strengths: ['已融合语言表达与情感仪态评分'],
      weaknesses: ['可继续通过延长轮次进行针对性强化'],
      conversation: transcriptMessages.value,
      dimensions: finalRes.dimensions || {},
      reasoning: finalRes.reasoning || '',
      pdfPath: finalRes.pdf_path || '',
      status
    })
    if (timerInterval.value) {
      clearInterval(timerInterval.value)
      timerInterval.value = null
    }
    await stopBrowserSpeechInput()
    await endInterviewSession(sid).catch(() => {})
    destroyAvatarScene()
    destroyCandidateCamera()
    interviewStarted.value = false
    canStartInterview.value = false
    resumeUploaded.value = false
    elapsedSeconds.value = 0
    interviewerTranscript.value = ''
    candidateTranscript.value = ''
    transcriptMessages.value = []
    isEnding.value = false
    await router.push('/profile/interviews')
  } catch (e) {
    interviewError.value = e.message || '生成评分失败'
    isEnding.value = false
    startEmotionCapture()
  }
}

onUnmounted(() => {
  if (timerInterval.value) clearInterval(timerInterval.value)
  if (autoSubmitTimer) clearTimeout(autoSubmitTimer)
  stopBrowserSpeechInput()
  stopEmotionCapture()
  if (subtitleTimer) clearTimeout(subtitleTimer)
  destroyAvatarScene()
  destroyCandidateCamera()
})

onMounted(() => {
  jobId.value = normalizeJobId(route.query.job)
  jobName.value = String(route.query.jobName || JOB_NAME_MAP[jobId.value] || 'Web前端')
  applyJobRecommendedAvatar()
  // 减少弹窗弹出延迟
  setTimeout(() => {
    showResumeModal.value = true
  }, 200) // 从300ms改为200ms
})
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.digital-human-interview {
  position: relative;
  background: $bg-body;
  min-height: 100vh;
  display: flex;
  flex-direction: column;

  .ending-overlay {
    position: fixed;
    inset: 0;
    z-index: 2000;
    background: rgba(15, 23, 42, 0.45);
    display: flex;
    align-items: center;
    justify-content: center;
    pointer-events: all;
  }

  .ending-overlay-card {
    background: #fff;
    border-radius: 16px;
    padding: 28px 36px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.15);
    text-align: center;
    max-width: 360px;
  }

  .ending-overlay-title {
    margin: 0 0 10px;
    font-size: 17px;
    font-weight: 600;
    color: $text-primary;
  }

  .ending-overlay-hint {
    margin: 0;
    font-size: 14px;
    color: $text-secondary;
    line-height: 1.5;
  }

  .main-content {
    flex: 1;
    display: flex;
    flex-direction: column;
    padding: 20px 0;
    min-height: 0;
  }

  .container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
    width: 100%;
    display: flex;
    flex-direction: column;
    flex: 1;
    min-height: 0;
    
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
          padding: 9px 18px;
          border-radius: 12px;
          font-size: 14px;
          font-weight: 500;
          cursor: pointer;
          display: flex;
          align-items: center;
          gap: 6px;
          transition: all 0.2s ease;
          border: 1px solid transparent;
          box-shadow: 0 2px 6px rgba(19, 42, 94, 0.08);
          
          i {
            font-size: 14px;
          }
          
          &:disabled {
            opacity: 0.55;
            cursor: not-allowed;
            box-shadow: none;
          }
        }
        
        .add-questions-btn {
          background: #ffffff;
          border-color: #d6e3ff;
          color: #2356c8;
          
          &:hover:not(:disabled) {
            background: #f2f7ff;
            border-color: #99b8ff;
          }
        }
        
        .start-btn {
          background: linear-gradient(135deg, #2d6cff 0%, #3aa0ff 100%);
          color: white;
          
          &:hover:not(:disabled) {
            transform: translateY(-1px);
            box-shadow: 0 8px 18px rgba(45, 108, 255, 0.25);
          }
        }
        
        .end-btn {
          background: linear-gradient(135deg, #ff5a63 0%, #ff7a59 100%);
          color: white;
          
          &:hover:not(:disabled) {
            transform: translateY(-1px);
            box-shadow: 0 8px 18px rgba(255, 90, 99, 0.22);
          }
        }
      }
    }
    
    // 视频区域：与窗口同高，绿幕/画面随窗口拉伸
    .video-section {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 30px;
      flex: 1;
      min-height: 50vh;
      align-items: stretch;
      
      .video-container {
        background: #2A2A2A;
        border-radius: 16px;
        overflow: hidden;
        position: relative;
        min-height: 280px;
        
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
          color: white;
          position: relative;
          overflow: hidden;

          .sdk-wrapper,
          .candidate-video {
            width: 100%;
            height: 100%;
            object-fit: cover;
            background: transparent;
          }

          .video-fallback {
            position: absolute;
            inset: 0;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            background: linear-gradient(145deg, #2A2A2A 0%, #1A1A1A 100%);
          }

          .avatar-icon {
            font-size: 48px;
            margin-bottom: 16px;
            opacity: 0.7;
            font-weight: 700;
          }
          
          p {
            font-size: 16px;
            opacity: 0.8;
            margin-bottom: 8px;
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
            z-index: 2;
            
            &.active {
              background: rgba($primary, 0.3);
              color: #7fb0ff;
            }
          }

          // 数字人字幕
          .avatar-subtitle {
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            background: linear-gradient(transparent, rgba(0,0,0,0.75));
            padding: 32px 16px 14px;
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

          // 面试者回答输入框（叠加在视频右下角）
          .candidate-answer-overlay {
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            z-index: 13;
            padding: 10px 12px;
            background: linear-gradient(transparent, rgba(0,0,0,0.6));

            .candidate-answer-textarea {
              width: 100%;
              box-sizing: border-box;
              min-height: 64px;
              max-height: 120px;
              resize: none;
              background: rgba(255,255,255,0.12);
              backdrop-filter: blur(6px);
              border: 1px solid rgba(255,255,255,0.25);
              border-radius: 10px;
              color: #fff;
              font-size: 13px;
              line-height: 1.5;
              padding: 8px 10px;
              outline: none;
              transition: border 0.2s;

              &::placeholder { color: rgba(255,255,255,0.5); }
              &:focus { border-color: rgba(255,255,255,0.6); }
              &:disabled { opacity: 0.5; cursor: not-allowed; }
            }

            .candidate-answer-meta {
              margin-top: 6px;
              display: flex;
              flex-wrap: wrap;
              justify-content: space-between;
              align-items: flex-start;
              gap: 6px 8px;
              font-size: 12px;
              color: rgba(255,255,255,0.78);

              .asr-live-line {
                flex: 1 1 100%;
                color: rgba(255,255,255,0.95);
                line-height: 1.45;
                word-break: break-all;
              }

              .voice-debug {
                flex: 1 1 auto;
                text-align: right;
                opacity: 0.9;
              }
            }
          }

          .emotion-hint-tag {
            position: absolute;
            top: 52px;
            left: 16px;
            z-index: 2;
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 11px;
            background: rgba(0, 0, 0, 0.35);
            color: rgba(255, 255, 255, 0.92);
            max-width: calc(100% - 32px);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
          }

          .voice-status-tag {
            position: absolute;
            top: 52px;
            right: 16px;
            z-index: 2;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 12px;
            background: rgba(255, 255, 255, 0.12);

            &.is-recording {
              background: rgba(255, 90, 99, 0.3);
              color: #ffb9be;
            }

            &.is-recognizing,
            &.is-answering,
            &.is-speaking {
              background: rgba($primary, 0.28);
              color: #c8dbff;
            }
          }
        }
        
        &.right .video-stage,
        &.right .video-fallback {
          background: linear-gradient(145deg, #1A3A4A 0%, #0A2A3A 100%);
        }
      }
    }

    .avatar-config-panel {
      background: #fff;
      border: 1px solid $border-light;
      border-radius: 12px;
      padding: 14px 16px;
      margin-bottom: 14px;

      .config-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
      }

      .config-item {
        display: flex;
        flex-direction: column;
        gap: 6px;

        label {
          font-size: 12px;
          color: $text-secondary;
        }

        select,
        input {
          height: 36px;
          border: 1px solid $border-color;
          border-radius: 8px;
          padding: 0 10px;
          font-size: 13px;
          color: $text-primary;
          background: #fff;

          &:focus {
            outline: none;
            border-color: #7aa4ff;
            box-shadow: 0 0 0 3px rgba(72, 129, 255, 0.12);
          }
        }

        select.config-select {
          cursor: pointer;
          appearance: auto;
          -webkit-appearance: menulist;
        }
      }

      .config-hint {
        margin: 8px 0 0;
        font-size: 12px;
        color: $text-secondary;
      }

      .config-actions {
        margin-top: 12px;
        display: flex;
        gap: 10px;
        flex-wrap: wrap;

        .add-questions-btn,
        .start-btn {
          min-width: 148px;
          height: 38px;
          border-radius: 10px;
          font-size: 13px;
        }
      }
    }

    .runtime-banner {
      margin-bottom: 14px;
      padding: 10px 14px;
      border-radius: 10px;
      border: 1px solid rgba(255, 122, 89, 0.25);
      background: rgba(255, 122, 89, 0.08);
      color: #b54708;
      font-size: 13px;
      line-height: 1.5;

      &.is-warning {
        border-color: rgba(59, 130, 246, 0.22);
        background: rgba(59, 130, 246, 0.08);
        color: #1d4ed8;
      }
    }

    .transcript-panel {
      margin-top: 20px;
      background: #fff;
      border-radius: 12px;
      border: 1px solid $border-light;
      padding: 16px;

      .panel-title {
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: $text-primary;
        font-weight: 600;
        margin-bottom: 12px;
      }

      .progress-text {
        color: $text-secondary;
        font-size: 13px;
      }

      .transcript-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
      }

      .transcript-box {
        .box-title {
          font-size: 13px;
          color: $text-secondary;
          margin-bottom: 6px;
        }

        textarea {
          width: 100%;
          min-height: 110px;
          border: 1px solid $border-color;
          border-radius: 8px;
          padding: 10px;
          resize: vertical;
          font-size: 14px;
          color: $text-primary;
        }
      }

      .panel-actions {
        margin-top: 10px;
        display: flex;
        align-items: center;
        gap: 12px;
      }

      .error-text {
        color: $danger;
        font-size: 13px;
      }
    }
  }
}

// 弹窗样式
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
      
      // 跳过按钮样式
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

// 动画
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

// 手机适配
@media (max-width: 768px) {
  .digital-human-interview {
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
      
      .video-section {
        grid-template-columns: 1fr;
        gap: 20px;
      }

      .avatar-config-panel {
        .config-grid {
          grid-template-columns: 1fr;
        }
      }

      .transcript-panel {
        .transcript-grid {
          grid-template-columns: 1fr;
        }
      }
    }
  }
  
  .modal-container {
    padding: 30px 20px;
  }
}
</style>