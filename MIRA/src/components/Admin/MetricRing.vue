<template>
  <div class="ac-relative ac-mb-6 ac-h-64 ac-w-64">
    <svg class="ac-h-full ac-w-full" style="transform: rotate(-90deg)" viewBox="0 0 100 100">
      <circle
        cx="50"
        cy="50"
        r="40"
        fill="transparent"
        stroke="currentColor"
        stroke-width="8"
        class="ac-text-surface-container-low"
      />
      <circle
        cx="50"
        cy="50"
        r="40"
        fill="transparent"
        stroke="currentColor"
        stroke-width="8"
        stroke-linecap="round"
        class="ac-text-primary"
        :stroke-dasharray="circumference"
        :stroke-dashoffset="dashOffset"
      />
    </svg>
    <div class="ac-absolute ac-inset-0 ac-flex ac-flex-col ac-items-center ac-justify-center">
      <span class="ac-text-5xl ac-font-bold ac-tracking-tighter ac-text-primary">{{ displayCurrent }}</span>
      <span class="ac-mt-1 ac-text-xs ac-text-on-surface-variant">/ {{ displayMax }} 参考上限</span>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  current: { type: Number, default: 0 },
  /** 历史持久化峰值（与 current 一并参与下限，避免实际人数超过刻度） */
  peak: { type: Number, default: 0 },
  /** 部署规模参考上限，来自后端 ADMIN_CONCURRENT_RING_CAP / overview.concurrent_reference_max */
  referenceMax: { type: Number, default: 0 }
})

const circumference = 2 * Math.PI * 40

const ringMax = computed(() => {
  const ref = Number(props.referenceMax) > 0 ? Number(props.referenceMax) : 500
  return Math.max(ref, props.peak || 0, props.current || 0, 1)
})

const ratio = computed(() => {
  const max = Math.max(1, ringMax.value)
  return Math.min(1, props.current / max)
})

const dashOffset = computed(() => circumference * (1 - ratio.value))

const displayCurrent = computed(() => props.current)
const displayMax = computed(() => ringMax.value)
</script>
