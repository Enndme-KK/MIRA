<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import Home from './views/Home/index.vue'

const route = useRoute()
// 用完整路径作为 key，避免社区/题库等切换时复用同一组件导致页面内容错乱
const routeKey = computed(() => route.fullPath)
</script>

<template>
  <div id="app">
    <router-view :key="routeKey" />
  </div>
</template>

<style lang="scss">
@import '@/styles/index.scss';

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html, body {
  height: 100%;
  margin: 0;
  padding: 0;
}

#app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

// 所有路由页面的根元素自动成为flex子项
#app > div {
  flex: 1;
  display: flex;
  flex-direction: column;
}

// 确保所有页面的主要内容区域可以扩展
.main-content,
.container,
.page-container,
.content-wrapper {
  flex: 1;
  width: 100%;
}
</style>