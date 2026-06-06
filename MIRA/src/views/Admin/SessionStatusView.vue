<template>
  <div>
    <div class="ac-mb-10">
      <h2 class="ac-mb-1 ac-text-2xl ac-font-semibold ac-text-primary">面试会话</h2>
      <p class="ac-text-sm ac-text-on-surface-variant">
        活跃会话 = 后端内存态；下方「今日按类型完成」= 已落库评价（中国时区当日 0 点起），仅统计成功结束面试的记录，进行中的不算。
      </p>
    </div>
    <div v-if="err" class="ac-mb-6 ac-rounded-lg ac-bg-tertiary/10 ac-p-4 ac-text-sm">{{ err }}</div>
    <div class="ac-grid ac-gap-6 md:ac-grid-cols-2">
      <div class="ac-rounded-xl ac-bg-surface-container-lowest ac-p-8 ac-shadow-ambient">
        <p class="ac-mb-2 ac-text-xs ac-font-bold ac-tracking-widest ac-text-on-surface-variant">活跃会话</p>
        <p class="ac-text-5xl ac-font-black ac-text-primary">{{ data?.active_interview_sessions ?? '—' }}</p>
        <p class="ac-mt-4 ac-text-sm ac-text-on-surface-variant">当前 InterviewService 持有的 session 数</p>
      </div>
      <div class="ac-rounded-xl ac-bg-surface-container-low ac-p-8">
        <p class="ac-mb-4 ac-text-sm ac-font-semibold ac-text-primary">今日按类型完成</p>
        <div class="ac-space-y-4">
          <div class="ac-flex ac-items-center ac-justify-between">
            <span class="ac-text-on-surface-variant">视频面试</span>
            <span class="ac-text-xl ac-font-bold ac-text-primary">{{ data?.interviews_by_type_today?.video ?? 0 }}</span>
          </div>
          <div class="ac-flex ac-items-center ac-justify-between">
            <span class="ac-text-on-surface-variant">文字面试</span>
            <span class="ac-text-xl ac-font-bold ac-text-primary">{{ data?.interviews_by_type_today?.text ?? 0 }}</span>
          </div>
          <div
            class="ac-mt-2 ac-flex ac-items-center ac-justify-between ac-pt-4"
            style="box-shadow: 0 -1px 0 rgba(191, 201, 196, 0.15)"
          >
            <span class="ac-font-medium ac-text-on-surface">合计</span>
            <span class="ac-text-xl ac-font-bold ac-text-primary">{{ data?.interviews_today ?? 0 }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import { fetchAdminOverview } from '@/api/admin.js'

const data = ref(null)
const err = ref('')
let t
async function load() {
  try {
    data.value = await fetchAdminOverview()
    err.value = ''
  } catch (e) {
    err.value = e.message || '加载失败'
  }
}
onMounted(() => {
  load()
  t = setInterval(load, 10000)
})
onUnmounted(() => clearInterval(t))
</script>
