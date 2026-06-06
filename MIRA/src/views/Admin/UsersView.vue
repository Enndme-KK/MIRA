<template>
  <div>
    <div class="ac-mb-10">
      <h2 class="ac-mb-1 ac-text-2xl ac-font-semibold ac-text-primary">用户概览</h2>
      <p class="ac-text-sm ac-text-on-surface-variant">脱敏邮箱与聚合统计，不含对话与简历内容</p>
    </div>
    <div v-if="err" class="ac-mb-6 ac-rounded-lg ac-bg-tertiary/10 ac-p-4 ac-text-sm">{{ err }}</div>
    <div class="ac-overflow-x-auto ac-rounded-xl ac-bg-surface-container-low">
      <table class="ac-w-full ac-text-left ac-text-sm">
        <thead>
          <tr class="ac-text-xs ac-font-semibold ac-text-on-surface-variant">
            <th class="ac-px-4 ac-py-3">ID</th>
            <th class="ac-px-4 ac-py-3">邮箱（脱敏）</th>
            <th class="ac-px-4 ac-py-3">昵称</th>
            <th class="ac-px-4 ac-py-3">注册时间</th>
            <th class="ac-px-4 ac-py-3">最近活跃</th>
            <th class="ac-px-4 ac-py-3">面试场次</th>
            <th class="ac-px-4 ac-py-3">管理员</th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="u in items"
            :key="u.id"
            class="ac-border-t ac-border-outline-variant/15 ac-text-on-surface"
          >
            <td class="ac-px-4 ac-py-3 ac-font-mono">{{ u.id }}</td>
            <td class="ac-px-4 ac-py-3">{{ u.email_masked }}</td>
            <td class="ac-px-4 ac-py-3">{{ u.name }}</td>
            <td class="ac-px-4 ac-py-3 ac-text-on-surface-variant">{{ formatInterviewListDateTime(u.created_at) }}</td>
            <td class="ac-px-4 ac-py-3 ac-text-on-surface-variant">
              {{ u.last_seen_at ? formatInterviewListDateTime(u.last_seen_at) : '—' }}
            </td>
            <td class="ac-px-4 ac-py-3">{{ u.interview_count }}</td>
            <td class="ac-px-4 ac-py-3">{{ u.is_admin ? '是' : '否' }}</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="ac-mt-6 ac-flex ac-items-center ac-gap-4 ac-text-sm ac-text-on-surface-variant">
      <button
        type="button"
        class="ac-rounded-lg ac-bg-surface-container-high ac-px-4 ac-py-2 ac-text-on-surface ac-transition-opacity disabled:ac-opacity-40"
        :disabled="page <= 1"
        @click="page--"
      >
        上一页
      </button>
      <span>第 {{ page }} 页 / 共 {{ totalPages }} 页（{{ total }} 条）</span>
      <button
        type="button"
        class="ac-rounded-lg ac-bg-surface-container-high ac-px-4 ac-py-2 ac-text-on-surface ac-transition-opacity disabled:ac-opacity-40"
        :disabled="page >= totalPages"
        @click="page++"
      >
        下一页
      </button>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { fetchAdminUsers } from '@/api/admin.js'
import { formatInterviewListDateTime } from '@/api/interview.js'

const items = ref([])
const page = ref(1)
const pageSize = 20
const total = ref(0)
const err = ref('')

const totalPages = computed(() => Math.max(1, Math.ceil(total.value / pageSize)))

async function load() {
  try {
    const r = await fetchAdminUsers(page.value, pageSize)
    items.value = r.items || []
    total.value = r.total || 0
    err.value = ''
  } catch (e) {
    err.value = e.message || '加载失败'
  }
}

onMounted(load)
watch(page, () => {
  load()
})
</script>

<style scoped>
table {
  border-collapse: collapse;
}
tbody tr:hover {
  background: rgba(0, 52, 43, 0.04);
}
</style>
