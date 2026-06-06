<template>
  <div class="ac-w-full">
    <p class="ac-mb-2 ac-text-center ac-text-xs ac-text-on-surface-variant">
      最近 {{ values.length }} 次拉取 · 来自同一接口的实时并发数
    </p>
    <svg class="ac-h-20 ac-w-full" :viewBox="`0 0 ${width} ${height}`" preserveAspectRatio="none">
      <polyline
        v-if="pointsStr"
        fill="none"
        stroke="#00342b"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        :points="pointsStr"
      />
      <text
        v-else
        :x="width / 2"
        :y="height / 2"
        text-anchor="middle"
        fill="#3f4945"
        style="font-size: 10px"
      >
        采集中…
      </text>
    </svg>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  values: {
    type: Array,
    default: () => []
  }
})

const width = 280
const height = 72

const pointsStr = computed(() => {
  const raw = (props.values || []).map((n) => Number(n))
  if (!raw.length) return ''
  const vals = raw.length === 1 ? [raw[0], raw[0]] : raw
  const max = Math.max(...vals, 1)
  const min = Math.min(...vals, 0)
  const span = max - min || 1
  const pad = 4
  return vals
    .map((v, i) => {
      const x = pad + (i / (vals.length - 1)) * (width - pad * 2)
      const y = pad + (1 - (v - min) / span) * (height - pad * 2)
      return `${x.toFixed(1)},${y.toFixed(1)}`
    })
    .join(' ')
})
</script>
