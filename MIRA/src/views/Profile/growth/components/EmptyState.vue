<template>
  <div class="empty">
    <div class="icon">
      <span class="material-symbols-outlined">{{ icon }}</span>
    </div>
    <div class="h">{{ title }}</div>
    <div class="p">{{ desc }}</div>
    <div class="actions" v-if="$slots.actions">
      <slot name="actions" />
    </div>
  </div>
</template>

<script setup>
defineProps({
  icon: { type: String, default: 'timeline' },
  title: { type: String, default: '暂无数据' },
  desc: { type: String, default: '先完成一次专项训练或模拟面试，我们会从这里开始记录成长。' }
})
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.empty {
  border: 1px dashed rgba($primary, 0.25);
  background: rgba(25, 107, 213, 0.04);
  border-radius: 14px;
  padding: 22px 14px;
  text-align: center;
}

.icon {
  width: 56px;
  height: 56px;
  border-radius: 16px;
  background: rgba(25, 107, 213, 0.10);
  color: $primary;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 10px;
  .material-symbols-outlined { font-size: 28px; }
}

.h {
  font-weight: 1000;
  color: $text-primary;
  font-size: 16px;
}
.p {
  margin-top: 6px;
  color: $text-secondary;
  font-size: 13px;
  line-height: 1.7;
}
.actions {
  margin-top: 12px;
}
</style>

