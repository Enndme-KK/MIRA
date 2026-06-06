<template>
  <div>
    <div class="ac-mb-10">
      <h2 class="ac-mb-1 ac-text-2xl ac-font-semibold ac-text-primary">平台事件</h2>
      <p class="ac-text-sm ac-text-on-surface-variant">峰值刷新等系统摘要，不含用户隐私内容</p>
    </div>
    <div v-if="err" class="ac-mb-6 ac-rounded-lg ac-bg-tertiary/10 ac-p-4 ac-text-sm">{{ err }}</div>
    <div class="ac-space-y-4">
      <div
        v-for="ev in items"
        :key="ev.id"
        class="ac-rounded-xl ac-bg-surface-container-low ac-p-5 ac-transition-shadow hover:ac-shadow-ambient"
      >
        <div class="ac-mb-2 ac-flex ac-items-center ac-gap-3">
          <span class="ac-rounded ac-bg-primary-fixed ac-px-2 ac-py-0.5 ac-text-xs ac-font-semibold ac-text-primary">{{
            ev.event_type
          }}</span>
          <span class="ac-text-xs ac-text-on-surface-variant">{{ formatInterviewListDateTime(ev.created_at) }}</span>
        </div>
        <p class="ac-text-sm ac-leading-relaxed ac-text-on-surface">{{ ev.message }}</p>
      </div>
      <p v-if="!items.length && !err" class="ac-text-sm ac-text-on-surface-variant">暂无事件</p>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { fetchAdminEvents } from '@/api/admin.js'
import { formatInterviewListDateTime } from '@/api/interview.js'

const items = ref([])
const err = ref('')

onMounted(async () => {
  try {
    const r = await fetchAdminEvents(80)
    items.value = r.items || []
  } catch (e) {
    err.value = e.message || '加载失败'
  }
})
</script>
