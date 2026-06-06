<template>
  <div class="ac-root ac-min-h-screen ac-bg-surface ac-font-inter ac-text-on-surface">
    <AdminSidebar />
    <div class="ac-ml-72 ac-min-h-screen">
      <AdminTopBar :title="topTitle" />
      <main class="ac-px-12 ac-pb-12 ac-pt-24">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import AdminSidebar from '@/components/Admin/AdminSidebar.vue'
import AdminTopBar from '@/components/Admin/AdminTopBar.vue'
import { pingActivity } from '@/api/activity.js'
import '@/styles/admin-tailwind.css'

onMounted(() => {
  pingActivity().catch(() => {})
})

const route = useRoute()
const topTitle = computed(() => {
  const t = route.meta.title || ''
  if (t.includes('任务控制')) return '系统运行概览'
  if (t.includes('面试会话')) return '面试会话状态'
  if (t.includes('服务实例')) return '服务实例健康'
  if (t.includes('趋势分析')) return '趋势分析'
  if (t.includes('平台事件')) return '平台事件'
  if (t.includes('用户概览')) return '用户概览'
  return '监管控制台'
})
</script>
