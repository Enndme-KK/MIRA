<template>
  <div class="tab-switch">
    <button
      v-for="t in tabs"
      :key="t.key"
      type="button"
      class="tab"
      :class="{ active: modelValue === t.key }"
      @click="$emit('update:modelValue', t.key)"
    >
      {{ t.label }}
    </button>
  </div>
</template>

<script setup>
defineProps({
  modelValue: { type: String, default: 'timeline' },
  tabs: { type: Array, default: () => [] }
})
defineEmits(['update:modelValue'])
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.tab-switch {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: $bg-gray;
  border: 1px solid $border-light;
  border-radius: 999px;
  padding: 5px;
}

.tab {
  border: 0;
  background: transparent;
  padding: 8px 12px;
  border-radius: 999px;
  cursor: pointer;
  color: $text-secondary;
  font-weight: 800;
  font-size: 13px;
  transition: all 0.15s ease;

  &:hover {
    color: $primary;
  }

  &.active {
    color: $primary;
    background: $white;
    box-shadow: 0 8px 18px rgba(16, 65, 129, 0.12);
  }
}
</style>

