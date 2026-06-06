<template>
  <aside
    class="ac-fixed ac-top-0 ac-left-0 ac-z-50 ac-flex ac-h-screen ac-w-72 ac-flex-col ac-bg-surface ac-py-6"
  >
    <div class="ac-mb-10 ac-flex ac-flex-col ac-items-start ac-px-8">
      <div class="ac-mb-8 ac-flex ac-items-center ac-gap-3">
        <span class="material-symbols-outlined ac-text-3xl ac-text-primary">hub</span>
        <span class="ac-text-xl ac-font-bold ac-tracking-tight ac-text-primary">数字策展人</span>
      </div>
      <div class="ac-flex ac-w-full ac-items-center ac-gap-4 ac-p-2">
        <div
          class="ac-flex ac-h-10 ac-w-10 ac-items-center ac-justify-center ac-overflow-hidden ac-rounded-full ac-bg-secondary-container"
        >
          <span class="material-symbols-outlined ac-text-on-secondary-container">shield_person</span>
        </div>
        <div>
          <p class="ac-text-sm ac-font-bold ac-text-on-surface">监管控制台</p>
          <p class="ac-text-xs ac-text-on-surface-variant">系统管理员</p>
        </div>
      </div>
    </div>
    <nav class="ac-flex-1 ac-space-y-1 ac-px-4">
      <router-link
        v-for="item in items"
        v-slot="{ isActive, href, navigate }"
        :key="item.to"
        :to="item.to"
        custom
      >
        <a
          :href="href"
          class="ac-mx-2 ac-my-1 ac-flex ac-items-center ac-gap-4 ac-rounded-lg ac-px-4 ac-py-3 ac-text-sm ac-font-medium ac-tracking-tight ac-transition-colors"
          :class="
            isActive
              ? 'ac-bg-primary-container ac-text-white'
              : 'ac-text-on-surface hover:ac-bg-surface-container-low'
          "
          @click="(e) => navigate(e)"
        >
          <span class="material-symbols-outlined">{{ item.icon }}</span>
          {{ item.label }}
        </a>
      </router-link>
    </nav>
    <div class="ac-px-8 ac-pt-6">
      <span class="ac-text-xs ac-font-medium ac-tracking-widest ac-text-on-surface-variant ac-opacity-60"
        >MIRA Admin</span
      >
    </div>
  </aside>
</template>

<script setup>
const items = [
  { to: '/admin/dashboard', label: '任务控制', icon: 'dashboard' },
  { to: '/admin/sessions', label: '面试会话', icon: 'person_play' },
  { to: '/admin/system', label: '服务实例', icon: 'dns' },
  { to: '/admin/analytics', label: '趋势分析', icon: 'monitoring' },
  { to: '/admin/events', label: '平台事件', icon: 'terminal' },
  { to: '/admin/users', label: '用户概览', icon: 'group' }
]
</script>
