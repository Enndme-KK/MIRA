<template>
  <header
    class="ac-fixed ac-top-0 ac-right-0 ac-left-72 ac-z-40 ac-flex ac-h-16 ac-items-center ac-justify-between ac-bg-surface/80 ac-px-8 ac-backdrop-blur-md"
    style="backdrop-filter: blur(12px)"
  >
    <div class="ac-flex ac-items-center ac-gap-3">
      <span class="material-symbols-outlined ac-text-primary">hub</span>
      <h1 class="ac-text-lg ac-font-black ac-tracking-tight ac-text-primary">{{ title }}</h1>
    </div>
    <div class="ac-flex ac-items-center ac-gap-6">
      <div class="ac-flex ac-items-center ac-gap-2 ac-rounded-full ac-bg-primary-fixed ac-px-3 ac-py-1">
        <span class="ac-h-2 ac-w-2 ac-animate-pulse ac-rounded-full ac-bg-primary" />
        <span class="ac-text-[0.6875rem] ac-font-medium ac-text-primary">实时监控中</span>
      </div>
      <router-link
        to="/"
        class="ac-text-sm ac-text-on-surface-variant ac-transition-opacity hover:ac-opacity-70"
      >
        返回站点
      </router-link>
    </div>
  </header>
</template>

<script setup>
defineProps({
  title: { type: String, default: '任务控制中心' }
})
</script>
