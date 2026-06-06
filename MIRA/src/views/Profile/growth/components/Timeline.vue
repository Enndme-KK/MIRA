<template>
  <div class="timeline">
    <div class="line"></div>
    <div class="list">
      <div class="item" v-for="ev in items" :key="evKey(ev)">
        <div class="dot" :class="ev.type">
          <span class="material-symbols-outlined">{{ iconOf(ev) }}</span>
        </div>
        <button class="card" type="button" @click="$emit('open', ev)">
          <div class="top">
            <div class="tag">{{ ev.tag || tagOf(ev) }}</div>
            <div class="time">{{ fmt(ev.occurred_at) }}</div>
          </div>
          <div class="title">{{ ev.title || '-' }}</div>
          <div class="metrics">
            <template v-if="ev.type === 'practice'">
              <span class="m"><b>{{ ev.metrics?.accuracy ?? 0 }}%</b> 正确率</span>
              <span class="sep">·</span>
              <span class="m"><b>{{ ev.metrics?.correct ?? 0 }}</b>/<b>{{ ev.metrics?.answered ?? 0 }}</b> 题</span>
            </template>
            <template v-else>
              <span class="m"><b>{{ ev.metrics?.score100 ?? 0 }}</b>/100 综合分</span>
              <span class="sep">·</span>
              <span class="m"><b>{{ ev.metrics?.duration_min ?? 0 }}</b> 分钟</span>
              <template v-if="ev.metrics?.expression !== null && ev.metrics?.expression !== undefined">
                <span class="sep">·</span>
                <span class="m"><b>{{ ev.metrics?.expression }}</b> 表达</span>
              </template>
            </template>
          </div>
          <div class="dims" v-if="dimChips(ev).length">
            <span class="chip" :class="{ active: isActiveChip(c) }" v-for="c in dimChips(ev)" :key="c">{{ c }}</span>
          </div>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  items: { type: Array, default: () => [] },
  activeDimension: { type: String, default: 'all' }
})
defineEmits(['open'])

const evKey = (ev) => `${ev?.type || 'ev'}-${String(ev?.ref_id ?? '')}-${String(ev?.occurred_at ?? '')}`

const iconOf = (ev) => {
  const t = String(ev?.type || '')
  if (t === 'practice') return 'edit_note'
  if (t === 'interview_text') return 'chat'
  if (t === 'interview_video') return 'videocam'
  return 'timeline'
}

const tagOf = (ev) => {
  const t = String(ev?.type || '')
  if (t === 'practice') return '专项训练'
  if (t.startsWith('interview_')) return '面试复盘'
  return '成长事件'
}

const fmt = (iso) => {
  if (!iso) return '-'
  try {
    const d = new Date(iso)
    const pad = (n) => String(n).padStart(2, '0')
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`
  } catch (_) {
    return String(iso)
  }
}

const dimChips = (ev) => {
  // practice: dimensions is count map; interview: dimensions is score map
  const dims = ev?.dimensions || {}
  if (!dims || typeof dims !== 'object') return []
  const entries = Object.entries(dims)
    .map(([k, v]) => ({ k: String(k || ''), v: Number(v) }))
    .filter((x) => x.k && Number.isFinite(x.v))
  if (!entries.length) return []

  if (ev?.type === 'practice') {
    // by count desc
    entries.sort((a, b) => (b.v || 0) - (a.v || 0))
    return entries.slice(0, 3).map((x) => x.k)
  }
  // interview: by score desc
  entries.sort((a, b) => (b.v || 0) - (a.v || 0))
  return entries.slice(0, 3).map((x) => `${x.k} ${Math.round(x.v)}`)
}

const isActiveChip = (chipText) => {
  const active = String(props.activeDimension || 'all')
  if (!active || active === 'all') return false
  const t = String(chipText || '')
  return t === active || t.startsWith(`${active} `)
}
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.timeline {
  position: relative;
}

.line {
  position: absolute;
  left: 18px;
  top: 0;
  bottom: 0;
  width: 4px;
  border-radius: 999px;
  background: linear-gradient(180deg, rgba(25, 107, 213, 0.35), rgba(16, 65, 129, 0.10));
}

.list {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.item {
  position: relative;
  padding-left: 52px;
  min-height: 40px;
}

.dot {
  position: absolute;
  left: 0;
  top: 10px;
  width: 40px;
  height: 40px;
  border-radius: 14px;
  border: 2px solid $white;
  box-shadow: 0 12px 24px rgba(16, 65, 129, 0.12);
  display: flex;
  align-items: center;
  justify-content: center;
  color: $primary;
  background: rgba(25, 107, 213, 0.10);
  .material-symbols-outlined { font-size: 20px; }

  &.practice { background: rgba(25, 107, 213, 0.10); }
  &.interview_text { background: rgba(126, 84, 225, 0.10); color: $secondary; }
  &.interview_video { background: rgba(16, 185, 129, 0.10); color: $success; }
}

.card {
  width: 100%;
  text-align: left;
  border: 1px solid $border-light;
  background: rgba(255, 255, 255, 0.96);
  border-radius: 16px;
  padding: 14px;
  cursor: pointer;
  transition: all 0.2s;

  &:hover {
    border-color: rgba($primary, 0.28);
    box-shadow: 0 14px 28px rgba(16, 65, 129, 0.10);
  }
}

.top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 6px;
}

.tag {
  font-size: 11px;
  font-weight: 900;
  color: $primary;
  background: rgba(25, 107, 213, 0.10);
  border: 1px solid rgba(25, 107, 213, 0.18);
  padding: 3px 8px;
  border-radius: 999px;
}

.time {
  color: $text-secondary;
  font-size: 12px;
  font-weight: 700;
}

.title {
  color: $text-primary;
  font-weight: 1000;
  font-size: 15px;
  line-height: 1.5;
}

.metrics {
  margin-top: 8px;
  color: $text-secondary;
  font-size: 12px;
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 6px;
  b { color: $text-primary; }
}

.sep { opacity: 0.5; }

.dims {
  margin-top: 10px;
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.chip {
  font-size: 11px;
  font-weight: 800;
  color: $text-regular;
  background: $bg-gray;
  border: 1px solid $border-light;
  padding: 3px 8px;
  border-radius: 999px;
  &.active {
    color: $primary;
    background: rgba(25, 107, 213, 0.10);
    border-color: rgba(25, 107, 213, 0.18);
  }
}
</style>

