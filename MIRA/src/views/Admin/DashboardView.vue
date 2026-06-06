<template>
  <div>
    <div class="ac-mb-12">
      <h2 class="ac-mb-1 ac-text-2xl ac-font-semibold ac-tracking-tight ac-text-primary">任务控制中心</h2>
      <p class="ac-font-medium ac-text-on-surface-variant ac-opacity-80">
        以下数字均来自后端实时计算与数据库聚合，非前端写死；并发 = 最近 N 秒内带登录态访问过 API 的去重用户数。
      </p>
    </div>
    <div
      v-if="overview"
      class="ac-mb-6 ac-rounded-xl ac-p-4 ac-text-xs ac-leading-relaxed ac-text-on-surface"
      style="background: #eceef0"
    >
      <p class="ac-mb-1">
        <strong class="ac-text-primary">当前时间</strong>：{{ displayServerLocal || '—' }} ·
        <strong class="ac-text-primary">判定窗口</strong>：{{ overview.activity_ttl_sec }}s ·
        <strong class="ac-text-primary">数据源</strong>：GET /api/admin/overview（每 3s 拉取；与面试记录相同本机时区显示）
      </p>
      <p v-if="lastUpdatedLabel" class="ac-text-on-surface-variant">最近成功刷新：{{ lastUpdatedLabel }}</p>
    </div>
    <div v-if="error" class="ac-mb-6 ac-rounded-xl ac-bg-tertiary/10 ac-p-4 ac-text-sm ac-text-tertiary">
      {{ error }}
    </div>
    <div class="ac-grid ac-grid-cols-12 ac-gap-6">
      <div
        class="ac-relative ac-col-span-12 ac-flex ac-flex-col ac-items-center ac-justify-center ac-overflow-hidden ac-rounded-xl ac-bg-surface-container-lowest ac-p-8 lg:ac-col-span-5"
      >
        <div class="ac-absolute ac-right-0 ac-top-0 ac-p-4">
          <span class="material-symbols-outlined ac-text-4xl ac-text-outline-variant ac-opacity-40">analytics</span>
        </div>
        <h3 class="ac-mb-8 ac-self-start ac-text-sm ac-font-semibold ac-text-on-surface-variant">并发量概览</h3>
        <MetricRing
          v-if="overview"
          :current="overview.current_concurrent"
          :peak="overview.max_concurrent_users"
          :reference-max="overview.concurrent_reference_max ?? 500"
        />
        <p v-else class="ac-text-on-surface-variant">加载中…</p>
        <p
          v-if="overview"
          class="ac-mt-2 ac-text-center ac-text-sm ac-font-semibold ac-text-primary"
        >
          当前并发（实时）：
          <span class="ac-text-2xl ac-tracking-tight">{{ overview.current_concurrent }}</span>
          人
        </p>
        <ConcurrencySparkline v-if="concurrentSeries.length" class="ac-mt-6 ac-max-w-xs" :values="concurrentSeries" />
        <p v-if="overview && overview.max_concurrent_at" class="ac-mt-2 ac-text-center ac-text-xs ac-text-on-surface-variant">
          历史峰值记录于 {{ formatInterviewListDateTime(overview.max_concurrent_at) }}
        </p>
        <div class="ac-mt-4 ac-flex ac-gap-8">
          <div class="ac-flex ac-flex-col ac-items-center">
            <span class="ac-mb-1 ac-text-xs ac-text-on-surface-variant">今日面试完成</span>
            <span class="ac-text-lg ac-font-bold ac-text-primary">{{ overview ? overview.interviews_today : '—' }}</span>
          </div>
          <div class="ac-flex ac-flex-col ac-items-center">
            <span class="ac-mb-1 ac-text-xs ac-text-on-surface-variant">近60s API 请求</span>
            <span class="ac-text-lg ac-font-bold ac-text-primary">{{ overview ? overview.requests_last_60s : '—' }}</span>
          </div>
        </div>
      </div>
      <div class="ac-col-span-12 ac-grid ac-grid-cols-2 ac-gap-6 lg:ac-col-span-7">
        <div
          class="ac-relative ac-col-span-2 ac-flex ac-flex-col ac-justify-between ac-overflow-hidden ac-rounded-xl ac-bg-primary-container ac-p-8 ac-text-white"
        >
          <div class="ac-pointer-events-none ac-absolute ac-opacity-10" style="right: -1rem; bottom: -1rem">
            <span class="material-symbols-outlined ac-text-9xl">memory</span>
          </div>
          <div>
            <p class="ac-mb-4 ac-text-xs ac-font-bold ac-tracking-widest ac-text-white/60">注册用户</p>
            <h3 class="ac-mb-2 ac-text-4xl ac-font-black ac-tracking-tighter">
              {{ overview ? overview.total_users : '—' }}
            </h3>
            <p class="ac-text-sm ac-text-white/80">平台累计账号（不含隐私明细）</p>
          </div>
        </div>
        <div class="ac-rounded-xl ac-bg-surface-container-low ac-p-6">
          <div class="ac-mb-6 ac-flex ac-items-start ac-justify-between">
            <div class="ac-rounded-lg ac-bg-surface-container-lowest ac-p-2">
              <span class="material-symbols-outlined ac-text-primary">psychology</span>
            </div>
            <span
              class="ac-rounded ac-bg-secondary-container ac-px-2 ac-py-1 ac-text-[0.6875rem] ac-font-bold ac-text-on-secondary-container"
              >内存态</span
            >
          </div>
          <p class="ac-mb-1 ac-text-xs ac-text-on-surface-variant">活跃面试会话</p>
          <p class="ac-text-2xl ac-font-bold ac-tracking-tight ac-text-primary">
            {{ overview ? overview.active_interview_sessions : '—' }}
          </p>
          <p class="ac-mt-3 ac-text-xs ac-text-on-surface-variant">后端 InterviewService 内存中的会话数</p>
        </div>
        <div class="ac-rounded-xl ac-bg-surface-container-low ac-p-6">
          <div class="ac-mb-6 ac-flex ac-items-start ac-justify-between">
            <div class="ac-rounded-lg ac-bg-surface-container-lowest ac-p-2">
              <span class="material-symbols-outlined ac-text-primary">history</span>
            </div>
            <span class="ac-rounded ac-bg-primary-fixed ac-px-2 ac-py-1 ac-text-[0.6875rem] ac-font-bold ac-text-primary"
              >持久化</span
            >
          </div>
          <p class="ac-mb-1 ac-text-xs ac-text-on-surface-variant">历史最高并发</p>
          <p class="ac-text-2xl ac-font-bold ac-tracking-tight ac-text-primary">
            {{ overview ? overview.max_concurrent_users : '—' }}
          </p>
        </div>
      </div>
    </div>
    <div class="ac-mt-10 ac-rounded-xl ac-bg-surface-container-low ac-p-6">
      <h3 class="ac-mb-4 ac-text-sm ac-font-semibold ac-text-primary">最近平台事件</h3>
      <ul class="ac-space-y-3">
        <li v-for="ev in events" :key="ev.id" class="ac-text-sm ac-text-on-surface-variant">
          <span class="ac-font-medium ac-text-on-surface">{{ ev.event_type }}</span>
          · {{ ev.message }}
          <span class="ac-ml-2 ac-text-xs ac-opacity-70">{{ formatInterviewListDateTime(ev.created_at) }}</span>
        </li>
        <li v-if="!events.length" class="ac-text-sm ac-text-on-surface-variant">暂无事件</li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import { fetchAdminOverview, fetchAdminEvents } from '@/api/admin.js'
import { formatInterviewListDateTime } from '@/api/interview.js'
import MetricRing from '@/components/Admin/MetricRing.vue'
import ConcurrencySparkline from '@/components/Admin/ConcurrencySparkline.vue'

const overview = ref(null)
const events = ref([])
const error = ref('')
const concurrentSeries = ref([])
const lastUpdatedLabel = ref('')
const displayServerLocal = ref('')
let timer
let serverClockTimer
let serverTimeAnchorMs = 0
let serverTimeAnchorPerf = 0

function pad2(n) {
  return String(n).padStart(2, '0')
}

/** 本机时区，含秒（与面试记录同一换算方式，便于顶栏走字） */
function formatLocalDateTimeWithSeconds(d) {
  return `${d.getFullYear()}-${pad2(d.getMonth() + 1)}-${pad2(d.getDate())} ${pad2(d.getHours())}:${pad2(d.getMinutes())}:${pad2(d.getSeconds())}`
}

function syncLocalClockFromServerIso(iso) {
  const ms = Date.parse(iso)
  if (Number.isNaN(ms)) return
  serverTimeAnchorMs = ms
  serverTimeAnchorPerf = typeof performance !== 'undefined' ? performance.now() : 0
  tickLocalClock()
}

function tickLocalClock() {
  if (!serverTimeAnchorMs) return
  const perf = typeof performance !== 'undefined' ? performance.now() : 0
  const d = new Date(serverTimeAnchorMs + (perf - serverTimeAnchorPerf))
  displayServerLocal.value = formatLocalDateTimeWithSeconds(d)
}

async function load() {
  try {
    const o = await fetchAdminOverview()
    overview.value = o
    error.value = ''
    const c = Number(o.current_concurrent ?? 0)
    concurrentSeries.value = [...concurrentSeries.value, c].slice(-40)
    lastUpdatedLabel.value = formatInterviewListDateTime(o.server_time_utc)
    syncLocalClockFromServerIso(o.server_time_utc)
  } catch (e) {
    error.value = e.message || '加载失败（请确认已登录管理员且后端已启动）'
  }
}

async function loadEvents() {
  try {
    const r = await fetchAdminEvents(8)
    events.value = r.items || []
  } catch (_) {
    events.value = []
  }
}

onMounted(() => {
  load()
  loadEvents()
  timer = setInterval(() => {
    load()
    loadEvents()
  }, 3000)
  serverClockTimer = setInterval(tickLocalClock, 1000)
})
onUnmounted(() => {
  clearInterval(timer)
  clearInterval(serverClockTimer)
})
</script>
