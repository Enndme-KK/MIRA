<template>
  <div class="idx-card" :class="{ muted: muted }">
    <div class="top">
      <div class="meta">
        <div class="label">{{ label }}</div>
        <div class="hint" v-if="hint">{{ hint }}</div>
      </div>
      <div class="icon" v-if="icon">
        <span class="material-symbols-outlined">{{ icon }}</span>
      </div>
    </div>
    <div class="value">
      <span class="num">{{ displayValue }}</span>
      <span class="unit" v-if="unit">{{ unit }}</span>
    </div>
    <div class="bar" v-if="showBar">
      <div class="track">
        <div class="fill" :style="{ width: barWidth }"></div>
      </div>
      <div class="bar-text">{{ barText }}</div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  label: { type: String, default: '' },
  hint: { type: String, default: '' },
  icon: { type: String, default: '' },
  value: { type: [Number, String, null], default: null },
  unit: { type: String, default: '' },
  muted: { type: Boolean, default: false },
  showBar: { type: Boolean, default: true },
  barMax: { type: Number, default: 100 }
})

const normalized = computed(() => {
  const n = Number(props.value)
  return Number.isFinite(n) ? Math.max(0, n) : null
})

const displayValue = computed(() => {
  if (props.value === null || props.value === undefined || props.value === '') return '--'
  if (normalized.value === null) return String(props.value)
  return String(Math.round(normalized.value))
})

const barWidth = computed(() => {
  if (normalized.value === null) return '0%'
  const pct = Math.max(0, Math.min(100, (normalized.value / Math.max(props.barMax, 1)) * 100))
  return `${pct.toFixed(1)}%`
})

const barText = computed(() => {
  if (normalized.value === null) return '数据积累中'
  return `${Math.round(normalized.value)}/${props.barMax}`
})
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.idx-card {
  border: 1px solid $border-light;
  background: $white;
  border-radius: 14px;
  padding: 14px;
  transition: all 0.2s;

  &:hover {
    border-color: rgba($primary, 0.28);
    box-shadow: 0 12px 28px rgba(16, 65, 129, 0.10);
  }

  &.muted {
    opacity: 0.88;
  }
}

.top {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 10px;
}

.label {
  font-weight: 900;
  color: $text-primary;
  font-size: 13px;
}

.hint {
  margin-top: 4px;
  color: $text-secondary;
  font-size: 12px;
}

.icon {
  width: 34px;
  height: 34px;
  border-radius: 12px;
  border: 1px solid rgba($primary, 0.18);
  background: rgba(25, 107, 213, 0.08);
  color: $primary;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 auto;
  .material-symbols-outlined { font-size: 18px; }
}

.value {
  margin-top: 10px;
  display: flex;
  align-items: baseline;
  gap: 6px;
}
.num {
  font-size: 28px;
  font-weight: 1000;
  letter-spacing: -0.02em;
  color: $primary;
}
.unit {
  font-weight: 800;
  color: $text-secondary;
  font-size: 12px;
}

.bar {
  margin-top: 10px;
}
.track {
  height: 10px;
  background: $bg-gray;
  border-radius: 999px;
  overflow: hidden;
  border: 1px solid $border-light;
}
.fill {
  height: 100%;
  width: 0%;
  border-radius: 999px;
  background: linear-gradient(90deg, $primary-light, $primary);
}
.bar-text {
  margin-top: 6px;
  font-size: 12px;
  color: $text-secondary;
  font-weight: 700;
}
</style>

