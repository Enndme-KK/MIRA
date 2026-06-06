<template>
  <section class="filter-bar">
    <div class="left">
      <div class="f">
        <div class="k">范围</div>
        <select class="sel" :value="days" @change="$emit('update:days', Number($event.target.value || 30))">
          <option :value="7">近 7 天</option>
          <option :value="30">近 30 天</option>
          <option :value="90">近 90 天</option>
        </select>
      </div>

      <div class="f">
        <div class="k">维度</div>
        <select class="sel" :value="dimension" @change="$emit('update:dimension', String($event.target.value || 'all'))">
          <option value="all">全部</option>
          <option v-for="d in dimensions" :key="d" :value="d">{{ d }}</option>
        </select>
      </div>
    </div>
    <div class="right">
      <button class="btn" type="button" @click="$emit('refresh')">
        <span class="material-symbols-outlined">refresh</span>
        刷新
      </button>
    </div>
  </section>
</template>

<script setup>
defineProps({
  days: { type: Number, default: 30 },
  dimension: { type: String, default: 'all' },
  dimensions: { type: Array, default: () => [] }
})
defineEmits(['update:days', 'update:dimension', 'refresh'])
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.filter-bar {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
  background: rgba(255, 255, 255, 0.96);
  border: 1px solid $border-light;
  border-radius: 14px;
  padding: 12px;
}

.left {
  display: flex;
  align-items: flex-end;
  gap: 10px;
  flex-wrap: wrap;
}

.f {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.k {
  color: $text-secondary;
  font-size: 12px;
  font-weight: 800;
}

.sel {
  min-width: 140px;
  border: 1px solid $border-light;
  background: $white;
  border-radius: 12px;
  padding: 8px 10px;
  font-weight: 800;
  color: $text-primary;
  outline: none;
  &:focus {
    border-color: rgba($primary, 0.35);
    box-shadow: 0 0 0 4px rgba(25, 107, 213, 0.12);
  }
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  border: 1px solid rgba($primary, 0.22);
  background: rgba(25, 107, 213, 0.08);
  color: $primary;
  border-radius: 12px;
  padding: 9px 12px;
  font-weight: 900;
  cursor: pointer;
  transition: all 0.15s ease;
  .material-symbols-outlined { font-size: 18px; }
  &:hover {
    background: rgba(25, 107, 213, 0.12);
  }
}
</style>

