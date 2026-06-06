<template>
  <div class="g-timeline">
    <!-- Filters Section (stitch_1 风格) -->
    <section class="filters">
      <div class="left">
        <div class="f">
          <div class="k">范围</div>
          <div class="sel-wrap">
            <select class="sel" :value="days" @change="$emit('update:days', Number($event.target.value || 30))">
              <option :value="7">近 7 天</option>
              <option :value="30">近 30 天</option>
              <option :value="90">近 90 天</option>
            </select>
            <span class="material-symbols-outlined caret">expand_more</span>
          </div>
        </div>

        <div class="f">
          <div class="k">维度</div>
          <div class="sel-wrap">
            <select class="sel" :value="dimension" @change="$emit('update:dimension', String($event.target.value || 'all'))">
              <option value="all">全部</option>
              <option v-for="d in dimensions" :key="d" :value="d">{{ d }}</option>
            </select>
            <span class="material-symbols-outlined caret">expand_more</span>
          </div>
        </div>
      </div>

      <div class="right">
        <button class="btn primary" type="button" @click="$emit('refresh')">应用筛选</button>
        <button class="btn ghost" type="button" @click="$emit('reset')">重置</button>
      </div>
    </section>

    <!-- Timeline Content (stitch_1 风格) -->
    <div class="timeline">
      <div class="vline"></div>
      <div class="space">
        <div class="row" v-for="ev in items" :key="keyOf(ev)">
          <div class="dot">
            <span class="material-symbols-outlined" :class="iconTone(ev)">{{ iconOf(ev) }}</span>
          </div>

          <button class="card" type="button" @click="$emit('open', ev)">
            <div class="top">
              <span class="pill" :class="pillTone(ev)">{{ pillOf(ev) }}</span>
              <span class="time">{{ fmt(ev.occurred_at) }}</span>
            </div>
            <div class="title">{{ ev.title || '-' }}</div>
            <div class="desc">{{ descOf(ev) }}</div>

            <div class="stats" v-if="statBlocks(ev).length">
              <div class="s" v-for="s in statBlocks(ev)" :key="s.k">
                <div class="sk">{{ s.k }}</div>
                <div class="sv" :class="{ strong: s.strong }">{{ s.v }}</div>
              </div>
            </div>

            <div class="chips" v-if="chipsOf(ev).length">
              <span class="chip" :class="{ active: isActiveChip(c) }" v-for="c in chipsOf(ev)" :key="c">{{ c }}</span>
            </div>
          </button>
        </div>

        <div class="empty" v-if="!items.length">
          <div class="e-title">暂无成长事件</div>
          <div class="e-desc">先完成一次专项训练或模拟面试，我们会从这里开始记录成长。</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  items: { type: Array, default: () => [] },
  days: { type: Number, default: 30 },
  dimension: { type: String, default: 'all' },
  dimensions: { type: Array, default: () => [] }
})

defineEmits(['update:days', 'update:dimension', 'refresh', 'reset', 'open'])

const keyOf = (ev) => `${ev?.type || 'ev'}-${String(ev?.ref_id ?? '')}-${String(ev?.occurred_at ?? '')}`

const iconOf = (ev) => {
  const t = String(ev?.type || '')
  if (t === 'practice') return 'edit_note'
  if (t === 'interview_text') return 'chat'
  if (t === 'interview_video') return 'videocam'
  return 'timeline'
}

const iconTone = (ev) => {
  const t = String(ev?.type || '')
  if (t === 'practice') return 'tone-primary'
  if (t === 'interview_text') return 'tone-secondary'
  if (t === 'interview_video') return 'tone-success'
  return 'tone-primary'
}

const pillOf = (ev) => {
  const t = String(ev?.type || '')
  if (t === 'practice') return '专项训练'
  if (t === 'interview_text') return '文字面试'
  if (t === 'interview_video') return '视频面试'
  return '成长事件'
}

const pillTone = (ev) => {
  const t = String(ev?.type || '')
  if (t === 'practice') return 'p-primary'
  if (t === 'interview_text') return 'p-secondary'
  if (t === 'interview_video') return 'p-success'
  return 'p-primary'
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

const descOf = (ev) => {
  if (ev?.type === 'practice') {
    const acc = ev?.metrics?.accuracy ?? 0
    const ans = ev?.metrics?.answered ?? 0
    return `本次完成 ${ans} 题，正确率 ${acc}%。建议按维度复盘错题并巩固薄弱点。`
  }
  const score = ev?.metrics?.score100 ?? 0
  const dur = ev?.metrics?.duration_min ?? 0
  return `综合分 ${score}/100，用时 ${dur} 分钟。建议优先提升低分维度的表达与结构化。`
}

const statBlocks = (ev) => {
  if (ev?.type === 'practice') {
    return [
      { k: '完成题数', v: String(ev?.metrics?.answered ?? 0) },
      { k: '正确率', v: `${ev?.metrics?.accuracy ?? 0}%`, strong: true },
      { k: '答对题数', v: String(ev?.metrics?.correct ?? 0) }
    ]
  }
  const out = [
    { k: '综合分', v: `${ev?.metrics?.score100 ?? 0}/100`, strong: true },
    { k: '用时', v: `${ev?.metrics?.duration_min ?? 0}m` }
  ]
  const expr = ev?.metrics?.expression
  if (expr !== null && expr !== undefined) out.push({ k: '表达', v: `${expr}` })
  return out
}

const chipsOf = (ev) => {
  const dims = ev?.dimensions || {}
  if (!dims || typeof dims !== 'object') return []
  const entries = Object.entries(dims)
    .map(([k, v]) => ({ k: String(k || ''), v: Number(v) }))
    .filter((x) => x.k)
  if (!entries.length) return []
  if (ev?.type === 'practice') {
    entries.sort((a, b) => (Number(b.v) || 0) - (Number(a.v) || 0))
    return entries.slice(0, 3).map((x) => x.k)
  }
  entries.sort((a, b) => (Number(b.v) || 0) - (Number(a.v) || 0))
  return entries.slice(0, 3).map((x) => `${x.k} ${Math.round(Number(x.v) || 0)}`)
}

const isActiveChip = (chipText) => {
  const active = String(props.dimension || 'all')
  if (!active || active === 'all') return false
  const t = String(chipText || '')
  return t === active || t.startsWith(`${active} `)
}
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.g-timeline {
  --primary: #{$primary};
  --primaryLight: #{$primary-light};
  --secondary: #{$secondary};
  --success: #{$success};
  --bg: #{$bg-body};
  --surface: #{$white};
  --outline: #{$border-color};
  --outlineSoft: #{$border-light};
  --text: #{$text-primary};
  --text2: #{$text-secondary};
}

.filters {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18px;
  flex-wrap: wrap;
  margin-bottom: 22px;
  background: var(--surface);
  border: 1px solid var(--outlineSoft);
  border-radius: 16px;
  padding: 14px;
  box-shadow: 0 8px 18px rgba(16, 65, 129, 0.06);
}

.left {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.f { display: flex; flex-direction: column; gap: 6px; }
.k { font-size: 11px; font-weight: 900; color: #6b7280; letter-spacing: 0.14em; text-transform: uppercase; margin-left: 4px; }

.sel-wrap {
  position: relative;
}
.sel {
  appearance: none;
  min-width: 150px;
  border: 0;
  outline: none;
  background: #f3f4f6;
  border-radius: 14px;
  padding: 10px 36px 10px 14px;
  font-size: 13px;
  font-weight: 800;
  color: #111827;
}
.caret {
  position: absolute;
  right: 10px;
  top: 50%;
  transform: translateY(-50%);
  color: #9ca3af;
  pointer-events: none;
}

.right { display: inline-flex; gap: 10px; }
.btn {
  border: 0;
  border-radius: 14px;
  padding: 10px 16px;
  font-weight: 900;
  cursor: pointer;
  transition: all 0.15s ease;
}
.btn.primary {
  background: var(--primary);
  color: #fff;
  box-shadow: 0 10px 22px rgba(16, 65, 129, 0.18);
  &:hover { opacity: 0.92; }
}
.btn.ghost {
  background: #e5e7eb;
  color: #374151;
  &:hover { background: #d1d5db; }
}

.timeline {
  position: relative;
}
.vline {
  position: absolute;
  left: 27px;
  top: 0;
  bottom: 0;
  width: 4px;
  border-radius: 999px;
  background: linear-gradient(180deg, rgba(25, 107, 213, 0.30), rgba(16, 65, 129, 0.12));
}
.space {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 26px;
}

.row {
  position: relative;
  padding-left: 80px; /* stitch: pl-20 */
}
.dot {
  position: absolute;
  left: 0;
  top: 4px;
  width: 56px;
  height: 56px;
  border-radius: 999px;
  background: var(--surface);
  border: 4px solid var(--surface);
  box-shadow: 0 16px 28px rgba(16, 65, 129, 0.12);
  display: flex;
  align-items: center;
  justify-content: center;
  outline: 6px solid rgba(16, 65, 129, 0.12);
}
.tone-primary { color: var(--primary); }
.tone-secondary { color: var(--secondary); }
.tone-success { color: var(--success); }

.card {
  width: 100%;
  text-align: left;
  background: var(--surface);
  border: 1px solid rgba(209, 213, 219, 0.6);
  border-radius: 32px; /* stitch: rounded-[2rem] */
  padding: 20px;
  cursor: pointer;
  transition: box-shadow 0.2s ease, transform 0.2s ease, border-color 0.2s ease;
  &:hover {
    border-color: rgba(16, 65, 129, 0.22);
    box-shadow: 0 22px 42px rgba(16, 65, 129, 0.10);
    transform: translateY(-1px);
  }
}
.top {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 10px;
  gap: 10px;
}
.pill {
  font-size: 10px;
  font-weight: 1000;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  padding: 6px 10px;
  border-radius: 999px;
}
.p-primary { background: rgba(25, 107, 213, 0.14); color: var(--primary); }
.p-secondary { background: rgba(126, 84, 225, 0.14); color: var(--secondary); }
.p-success { background: rgba(16, 185, 129, 0.14); color: var(--success); }

.time { font-size: 12px; font-weight: 700; color: #6b7280; }
.title { font-size: 20px; font-weight: 1000; color: #111827; line-height: 1.35; }
.desc { margin-top: 10px; color: #6b7280; line-height: 1.75; font-size: 13px; }

.stats {
  margin-top: 16px;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10px;
}
.s {
  background: #f9fafb;
  border-radius: 16px;
  padding: 12px;
  text-align: center;
}
.sk {
  font-size: 10px;
  font-weight: 900;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #6b7280;
  margin-bottom: 6px;
}
.sv {
  font-size: 18px;
  font-weight: 1000;
  color: #111827;
  &.strong { color: var(--primary); }
}

.chips { margin-top: 16px; display: flex; flex-wrap: wrap; gap: 8px; }
.chip {
  font-size: 11px;
  font-weight: 900;
  color: #374151;
  background: #f3f4f6;
  border: 1px solid rgba(209, 213, 219, 0.7);
  padding: 6px 10px;
  border-radius: 999px;
  &.active {
    color: var(--primary);
    background: rgba(25, 107, 213, 0.12);
    border-color: rgba(25, 107, 213, 0.25);
  }
}

.empty {
  border-radius: 32px;
  background: rgba(255, 255, 255, 0.9);
  border: 1px dashed rgba(16, 65, 129, 0.25);
  padding: 24px;
  text-align: center;
  .e-title { font-weight: 1000; color: #111827; }
  .e-desc { margin-top: 8px; color: #6b7280; font-size: 13px; }
}

@media (max-width: 980px) {
  .stats { grid-template-columns: 1fr; }
  .row { padding-left: 70px; }
}
</style>

