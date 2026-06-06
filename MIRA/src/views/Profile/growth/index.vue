<template>
  <div class="profile-growth">
    <div class="head">
      <div class="left">
        <div class="h">成长轨迹</div>
        <div class="sub">聚合近 {{ days }} 天专项训练与模拟面试的关键成长事件与指数。</div>
      </div>
      <TabSwitch v-model="tab" :tabs="tabs" />
    </div>

    <div class="card" v-if="loading">加载中...</div>
    <div class="card" v-else-if="error">{{ error }}</div>

    <div v-else class="body">
      <TimelineView
        v-if="tab === 'timeline'"
        :items="filteredEvents"
        :days="days"
        :dimension="dimension"
        :dimensions="dimensions"
        @update:days="onDays"
        @update:dimension="dimension = $event"
        @refresh="load"
        @reset="resetFilters"
        @open="openEvent"
      />

      <AnalysisView
        v-else-if="tab === 'analysis'"
        :indices="data?.indices || {}"
        :dimensionOverview="data?.dimension_overview || []"
        :milestones="data?.milestones || []"
        :events="data?.events || []"
        :radar="data?.radar || null"
        :series="data?.series || null"
        :growth="data?.growth || null"
      />

      <MilestonesView
        v-else
        :items="data?.milestones || []"
        :indices="data?.indices || {}"
        :milestoneProgress="data?.milestone_progress || null"
        @go="onGo"
      />
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { fetchGrowthTrajectory } from '@/api/growth.js'
import TabSwitch from './components/TabSwitch.vue'
import TimelineView from './views/TimelineView.vue'
import AnalysisView from './views/AnalysisView.vue'
import MilestonesView from './views/MilestonesView.vue'

const router = useRouter()

const tabs = [
  { key: 'timeline', label: '时间轴' },
  { key: 'analysis', label: '能力分析' },
  { key: 'milestones', label: '里程碑' }
]

const tab = ref('timeline')
const days = ref(30)
const dimension = ref('all')

const data = ref(null)
const dimensions = ref([])
const loading = ref(false)
const error = ref('')

const hasInterview = computed(() => Number(data.value?.indices?.interview_sessions || 0) > 0)
const hasExpression = computed(() => Number(data.value?.indices?.expression_index || 0) > 0)

const filteredEvents = computed(() => {
  const events = Array.isArray(data.value?.events) ? data.value.events : []
  const dim = String(dimension.value || 'all')
  if (!dim || dim === 'all') return events
  return events.filter((e) => {
    const dims = e?.dimensions || {}
    if (!dims || typeof dims !== 'object') return false
    return Object.prototype.hasOwnProperty.call(dims, dim)
  })
})

const load = async () => {
  loading.value = true
  error.value = ''
  try {
    const r = await fetchGrowthTrajectory({ days: days.value })
    data.value = r
    dimensions.value = Array.isArray(r?.dimensions) ? r.dimensions : []
  } catch (e) {
    error.value = e?.message || '加载失败'
  } finally {
    loading.value = false
  }
}

const onDays = async (v) => {
  days.value = Number(v || 30)
  await load()
}

const resetFilters = async () => {
  days.value = 30
  dimension.value = 'all'
  await load()
}

const openEvent = (ev) => {
  if (!ev) return
  if (ev.type === 'practice') {
    router.push(`/profile/training/${encodeURIComponent(ev.ref_id)}`)
    return
  }
  if (String(ev.type || '').startsWith('interview_')) {
    // interviews 列表页内部用的是 `real-${session_id}` 作为 id；这里直接拼同样的形式
    router.push(`/profile/interviews/${encodeURIComponent(`real-${ev.ref_id}`)}`)
  }
}

const onGo = (to) => {
  if (to === 'practice') {
    router.push('/practice')
    return
  }
  if (to === 'interview') {
    router.push('/interview')
  }
}

onMounted(load)
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.profile-growth {
  width: 100%;
}

.head {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 14px;
}

.h {
  font-size: 20px;
  font-weight: 1000;
  color: $text-primary;
}
.sub {
  margin-top: 6px;
  color: $text-secondary;
  font-size: 13px;
}

.card {
  background: $white;
  border: 1px solid $border-light;
  border-radius: 12px;
  padding: 14px;
  margin-top: 12px;
}

.body {
  margin-top: 12px;
}
</style>

