<template>
  <div>
    <div class="ac-mb-10">
      <h2 class="ac-mb-1 ac-text-2xl ac-font-semibold ac-text-primary">服务实例</h2>
      <p class="ac-text-sm ac-text-on-surface-variant">当前 Flask 进程与依赖子系统（非多节点编排）</p>
    </div>
    <div v-if="err" class="ac-mb-6 ac-rounded-lg ac-bg-tertiary/10 ac-p-4 ac-text-sm">{{ err }}</div>
    <div class="ac-grid ac-gap-6 lg:ac-grid-cols-2">
      <div class="ac-space-y-4 ac-rounded-xl ac-bg-surface-container-lowest ac-p-8">
        <h3 class="ac-text-sm ac-font-semibold ac-text-primary">进程</h3>
        <div class="ac-flex ac-justify-between ac-text-sm">
          <span class="ac-text-on-surface-variant">PID</span>
          <span class="ac-font-mono ac-text-on-surface">{{ s?.pid }}</span>
        </div>
        <div class="ac-flex ac-justify-between ac-text-sm">
          <span class="ac-text-on-surface-variant">运行时长</span>
          <span class="ac-text-on-surface">{{ uptimeText }}</span>
        </div>
        <div class="ac-flex ac-justify-between ac-text-sm">
          <span class="ac-text-on-surface-variant">Python</span>
          <span class="ac-font-mono ac-text-on-surface">{{ s?.python }}</span>
        </div>
        <div class="ac-flex ac-justify-between ac-text-sm">
          <span class="ac-text-on-surface-variant">环境</span>
          <span class="ac-text-on-surface">{{ s?.env }}</span>
        </div>
      </div>
      <div class="ac-space-y-4 ac-rounded-xl ac-bg-primary-container ac-p-8 ac-text-white">
        <h3 class="ac-text-sm ac-font-semibold ac-text-white/90">依赖状态</h3>
        <div class="ac-flex ac-items-center ac-justify-between">
          <span class="ac-text-white/80">数据库</span>
          <span class="ac-font-medium">{{ s?.database_ok ? '正常' : '异常' }}</span>
        </div>
        <div class="ac-flex ac-items-center ac-justify-between">
          <span class="ac-text-white/80">RAG 索引</span>
          <span class="ac-font-medium">{{ s?.rag_loaded ? '已加载' : '未就绪' }}</span>
        </div>
        <div class="ac-flex ac-items-center ac-justify-between">
          <span class="ac-text-white/80">向量条数</span>
          <span class="ac-font-medium">{{ s?.rag_vectors ?? '—' }}</span>
        </div>
        <div class="ac-flex ac-items-center ac-justify-between">
          <span class="ac-text-white/80">LLM 配置</span>
          <span class="ac-font-medium">{{ s?.llm_configured ? '已配置 Key' : '未配置' }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { fetchAdminSystem } from '@/api/admin.js'

const s = ref(null)
const err = ref('')

const uptimeText = computed(() => {
  const sec = s.value?.uptime_sec
  if (sec == null) return '—'
  const m = Math.floor(sec / 60)
  const h = Math.floor(m / 60)
  if (h > 0) return `${h}h ${m % 60}m`
  return `${m}m`
})

onMounted(async () => {
  try {
    s.value = await fetchAdminSystem()
  } catch (e) {
    err.value = e.message || '加载失败'
  }
})
</script>
