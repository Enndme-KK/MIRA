<template>
  <div v-if="items.length" class="radar-wrap">
    <svg :viewBox="`0 0 ${size} ${size}`" class="radar-svg">
      <polygon
        v-for="(ring, idx) in rings"
        :key="`ring-${idx}`"
        :points="ring"
        class="ring"
      />
      <line
        v-for="(axis, idx) in axisEnds"
        :key="`axis-${idx}`"
        :x1="center"
        :y1="center"
        :x2="axis.x"
        :y2="axis.y"
        class="axis"
      />
      <polygon :points="dataPolygon" class="data-area" />
      <circle
        v-for="(p, idx) in dataPoints"
        :key="`point-${idx}`"
        :cx="p.x"
        :cy="p.y"
        r="3.5"
        class="data-point"
      />
      <text
        v-for="(l, idx) in labels"
        :key="`label-${idx}`"
        :x="l.x"
        :y="l.y"
        class="label"
      >
        {{ l.text }}
      </text>
    </svg>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  items: {
    type: Array,
    default: () => []
  }
})

const size = 360
const center = size / 2
const maxRadius = 120

const getPoint = (index, total, ratio) => {
  const angle = (-Math.PI / 2) + (index * 2 * Math.PI) / total
  const r = maxRadius * ratio
  return {
    x: center + Math.cos(angle) * r,
    y: center + Math.sin(angle) * r
  }
}

const rings = computed(() => {
  const levels = [0.2, 0.4, 0.6, 0.8, 1]
  const total = props.items.length || 1
  return levels.map((lv) =>
    Array.from({ length: total }, (_, i) => {
      const p = getPoint(i, total, lv)
      return `${p.x},${p.y}`
    }).join(' ')
  )
})

const axisEnds = computed(() => {
  const total = props.items.length || 1
  return Array.from({ length: total }, (_, i) => getPoint(i, total, 1))
})

const dataPoints = computed(() => {
  const total = props.items.length || 1
  return props.items.map((item, i) => {
    const score = Number(item.score || 0)
    const ratio = Math.max(0, Math.min(100, score)) / 100
    return getPoint(i, total, ratio)
  })
})

const dataPolygon = computed(() => dataPoints.value.map((p) => `${p.x},${p.y}`).join(' '))

const labels = computed(() => {
  const total = props.items.length || 1
  return props.items.map((item, i) => {
    const p = getPoint(i, total, 1.16)
    return {
      x: p.x,
      y: p.y,
      text: item.shortLabel || item.label
    }
  })
})
</script>

<style scoped lang="scss">
.radar-wrap {
  display: flex;
  justify-content: center;
  padding: 8px 0 16px;
}

.radar-svg {
  width: min(100%, 420px);
  height: auto;
}

.ring {
  fill: transparent;
  stroke: #e8edf7;
  stroke-width: 1;
}

.axis {
  stroke: #e8edf7;
  stroke-width: 1;
}

.data-area {
  fill: rgba(73, 132, 255, 0.22);
  stroke: #4a8bff;
  stroke-width: 2;
}

.data-point {
  fill: #4a8bff;
}

.label {
  font-size: 12px;
  fill: #4a5568;
  text-anchor: middle;
}
</style>

