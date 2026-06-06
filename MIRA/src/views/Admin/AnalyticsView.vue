<template>
  <div>
    <div class="ac-mb-10">
      <h2 class="ac-mb-1 ac-text-2xl ac-font-semibold ac-text-primary">趋势分析</h2>
      <p class="ac-text-sm ac-text-on-surface-variant">
        按 UTC 日聚合：DAU（来自 user_activity_days）与完成面试数（evaluation_results），均由后端查询数据库。
      </p>
      <p v-if="updatedAt" class="ac-mt-2 ac-text-xs ac-text-on-surface-variant">最近拉取：{{ updatedAt }}（约每 90 秒自动刷新）</p>
    </div>
    <div v-if="err" class="ac-mb-6 ac-rounded-lg ac-bg-tertiary/10 ac-p-4 ac-text-sm">{{ err }}</div>
    <div class="ac-mb-10 ac-grid ac-gap-8 lg:ac-grid-cols-2">
      <div class="ac-rounded-xl ac-bg-surface-container-low ac-p-6">
        <h3 class="ac-mb-6 ac-text-sm ac-font-semibold ac-text-primary">日活用户（DAU）</h3>
        <div class="ac-flex ac-h-48 ac-items-end ac-gap-2">
          <div
            v-for="row in dau"
            :key="row.date"
            class="ac-flex ac-flex-1 ac-flex-col ac-items-center ac-justify-end"
          >
            <div
              class="ac-w-full ac-rounded-t ac-bg-primary-container ac-transition-all"
              :style="{ height: barHeight(row.dau, dauMax) + '%', minHeight: row.dau ? '4px' : '0' }"
              :title="String(row.dau)"
            />
            <span class="ac-mt-2 ac-origin-top ac-rotate-45 ac-text-[0.65rem] ac-text-on-surface-variant">{{ shortDate(row.date) }}</span>
          </div>
        </div>
      </div>
      <div class="ac-rounded-xl ac-bg-surface-container-low ac-p-6">
        <h3 class="ac-mb-6 ac-text-sm ac-font-semibold ac-text-primary">日完成面试</h3>
        <div class="ac-flex ac-h-48 ac-items-end ac-gap-2">
          <div
            v-for="row in iv"
            :key="row.date"
            class="ac-flex ac-flex-1 ac-flex-col ac-items-center ac-justify-end"
          >
            <div
              class="ac-w-full ac-rounded-t ac-transition-all"
              :style="{
                height: barHeight(row.interviews, ivMax) + '%',
                minHeight: row.interviews ? '4px' : '0',
                backgroundColor: '#94d3c1'
              }"
              :title="String(row.interviews)"
            />
            <span class="ac-mt-2 ac-origin-top ac-rotate-45 ac-text-[0.65rem] ac-text-on-surface-variant">{{ shortDate(row.date) }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { fetchAdminDailyMetrics } from '@/api/admin.js'

const dau = ref([])
const iv = ref([])
const err = ref('')
const updatedAt = ref('')
let pollTimer

const dauMax = computed(() => Math.max(1, ...dau.value.map((r) => r.dau)))
const ivMax = computed(() => Math.max(1, ...iv.value.map((r) => r.interviews)))

function barHeight(v, max) {
  return Math.round((v / max) * 100)
}

function shortDate(ds) {
  return (ds || '').slice(5)
}

async function reload() {
  try {
    const r = await fetchAdminDailyMetrics(14)
    dau.value = r.dau || []
    iv.value = r.interviews || []
    err.value = ''
    updatedAt.value = new Date().toLocaleString()
  } catch (e) {
    err.value = e.message || '加载失败'
  }
}

onMounted(() => {
  reload()
  pollTimer = setInterval(reload, 90000)
})
onUnmounted(() => clearInterval(pollTimer))
</script>
