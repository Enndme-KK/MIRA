<template>
  <div class="g-analysis">
    <div class="header">
      <h2>能力分析</h2>
      <p>多维度评估你的专项训练掌握度与面试表现演变</p>
    </div>

    <div class="grid">
      <!-- Radar Chart Card -->
      <section class="card radar">
        <div class="card-top">
          <div>
            <div class="ct">核心维度分布</div>
            <div class="cs">Core Dimension Distribution</div>
          </div>
          <div class="legend">
            <div class="lg"><span class="dot primary"></span><span>本周期</span></div>
            <div class="lg"><span class="dot secondary"></span><span>上周期</span></div>
          </div>
        </div>

        <div class="radar-box">
          <div class="radar-ring r1"></div>
          <div class="radar-ring r2"></div>
          <div class="radar-ring r3"></div>
          <div class="radar-ring r4"></div>
          <div class="radar-ring r5"></div>

          <div class="lbl top">{{ axisLabels[0] }}</div>
          <div class="lbl right">{{ axisLabels[1] }}</div>
          <div class="lbl br">{{ axisLabels[2] }}</div>
          <div class="lbl bl">{{ axisLabels[3] }}</div>
          <div class="lbl left">{{ axisLabels[4] }}</div>

          <svg class="radar-svg" viewBox="0 0 100 100">
            <polygon
              :points="polygonPoints(lastCycleScores)"
              fill="rgba(126, 84, 225, 0.18)"
              :stroke="css.secondary"
              stroke-width="1.5"
            />
            <polygon
              :points="polygonPoints(thisCycleScores)"
              fill="rgba(16, 65, 129, 0.22)"
              :stroke="css.primary"
              stroke-width="2"
            />
            <circle v-for="(p, idx) in polygonPointList(thisCycleScores)" :key="idx" :cx="p.x" :cy="p.y" r="2.5" :fill="css.primary" />
          </svg>
        </div>
      </section>

      <!-- Side Stats Column -->
      <div class="side">
        <section class="card ringCard">
          <div class="ring-left">
            <div class="ct">成长速率</div>
            <div class="cs">相比上个周期</div>
            <div class="big">{{ speedText }}</div>
          </div>
          <div class="ring-right">
            <svg class="mini-ring" viewBox="0 0 100 100">
              <circle class="bg" cx="50" cy="50" r="45" />
              <circle class="fg" cx="50" cy="50" r="45" :style="{ strokeDashoffset: ringOffset(speedPct) }" />
            </svg>
            <div class="mini-icon">
              <span class="material-symbols-outlined">trending_up</span>
            </div>
          </div>
        </section>

        <section class="card next">
          <div class="ct">下一里程碑</div>
          <div class="next-row">
            <div class="next-ic">
              <span class="material-symbols-outlined">workspace_premium</span>
            </div>
            <div class="next-t">
              <div class="nx">{{ nextMilestoneTitle }}</div>
              <div class="ns">{{ nextMilestoneDesc }}</div>
            </div>
          </div>
          <div class="bg-icon">
            <span class="material-symbols-outlined">forest</span>
          </div>
        </section>
      </div>

      <!-- Trend Charts -->
      <section class="trend">
        <div class="trend-top">
          <div class="tt">趋势分析</div>
          <div class="seg">
            <button type="button" class="seg-btn" :class="{ on: trendMode === 'week' }" @click="trendMode = 'week'">周</button>
            <button type="button" class="seg-btn" :class="{ on: trendMode === 'month' }" @click="trendMode = 'month'">月</button>
            <button type="button" class="seg-btn" :class="{ on: trendMode === 'season' }" @click="trendMode = 'season'">季</button>
          </div>
        </div>

        <div class="trend-grid">
          <div class="card bar">
            <div class="bar-top">
              <div>
                <div class="bar-cap">Training Mastery</div>
                <div class="bar-title">训练掌握度</div>
              </div>
              <div class="bar-val">{{ indices?.practice_mastery_index ?? 0 }}</div>
            </div>
            <div class="bars">
              <div
                class="b"
                v-for="(v, idx) in masterySeries"
                :key="idx"
                :style="{ height: `${Math.max(8, v)}%` }"
              ></div>
              <div class="b last" v-if="masterySeries.length" :style="{ height: `${Math.max(8, masterySeries.at(-1) || 0)}%` }"></div>
            </div>
            <div class="bar-x">
              <span v-for="(x, idx) in xLabels" :key="idx">{{ x }}</span>
            </div>
          </div>

          <div class="card bar">
            <div class="bar-top">
              <div>
                <div class="bar-cap">Interview Performance</div>
                <div class="bar-title">面试表现</div>
              </div>
              <div class="bar-val sec">{{ indices?.interview_performance_index ?? 0 }}</div>
            </div>
            <div class="bars sec">
              <div
                class="b"
                v-for="(v, idx) in interviewSeries"
                :key="idx"
                :style="{ height: `${Math.max(8, v)}%` }"
              ></div>
              <div class="b last sec" v-if="interviewSeries.length" :style="{ height: `${Math.max(8, interviewSeries.at(-1) || 0)}%` }"></div>
            </div>
            <div class="bar-x">
              <span v-for="(x, idx) in xLabels" :key="idx">{{ x }}</span>
            </div>
          </div>
        </div>
      </section>

      <!-- Breakdown List -->
      <section class="break card">
        <div class="tt">分项表现详情</div>
        <div class="rows">
          <div class="r" v-for="it in breakdown" :key="it.key">
            <div class="ric" :class="it.tone">
              <span class="material-symbols-outlined">{{ it.icon }}</span>
            </div>
            <div class="rt">
              <div class="rh">{{ it.title }}</div>
              <div class="rs">{{ it.desc }}</div>
            </div>
            <div class="trk">
              <div class="fill" :class="it.tone" :style="{ width: `${it.value}%` }"></div>
            </div>
            <div class="rv" :class="it.tone">{{ it.value }}%</div>
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'

const props = defineProps({
  indices: { type: Object, default: () => ({}) },
  dimensionOverview: { type: Array, default: () => [] },
  milestones: { type: Array, default: () => [] },
  events: { type: Array, default: () => [] },
  radar: { type: Object, default: null },
  series: { type: Object, default: null },
  growth: { type: Object, default: null }
})

const trendMode = ref('week')

const css = {
  primary: '#104181',
  secondary: '#7e54e1'
}

const axisLabels = computed(() => {
  const axes = props.radar?.axes
  if (Array.isArray(axes) && axes.length) return axes.slice(0, 5).map((x) => String(x || '未分类'))
  // fallback：仍用本周期真实维度Top5
  const rows = Array.isArray(props.dimensionOverview) ? props.dimensionOverview : []
  const top = rows.slice(0, 5).map((x) => String(x.dimension || '未分类'))
  while (top.length < 5) top.push('未分类')
  return top.slice(0, 5)
})

const thisCycleScores = computed(() => {
  const s = props.radar?.this_cycle
  if (Array.isArray(s) && s.length) return s.slice(0, 5).map((v) => Math.max(0, Math.min(100, Number(v || 0))))
  const rows = Array.isArray(props.dimensionOverview) ? props.dimensionOverview : []
  const top = rows.slice(0, 5).map((x) => Number(x.accuracy || 0))
  while (top.length < 5) top.push(0)
  return top.slice(0, 5).map((v) => Math.max(0, Math.min(100, v)))
})

const lastCycleScores = computed(() => {
  const s = props.radar?.prev_cycle
  if (Array.isArray(s) && s.length) return s.slice(0, 5).map((v) => Math.max(0, Math.min(100, Number(v || 0))))
  // 没有上周期数据时：用 0（真实含义是“上周期无记录”）
  return thisCycleScores.value.map(() => 0)
})

const polygonPoints = (scores) => polygonPointList(scores).map((p) => `${p.x},${p.y}`).join(' ')
const polygonPointList = (scores) => {
  const s = Array.isArray(scores) ? scores : [0, 0, 0, 0, 0]
  const center = { x: 50, y: 50 }
  const r = 45
  const angles = [-90, -18, 54, 126, 198].map((a) => (a * Math.PI) / 180)
  return angles.map((ang, idx) => {
    const rate = Math.max(0, Math.min(1, (Number(s[idx] || 0) / 100)))
    return {
      x: +(center.x + Math.cos(ang) * r * rate).toFixed(2),
      y: +(center.y + Math.sin(ang) * r * rate).toFixed(2)
    }
  })
}

const speedPct = computed(() => {
  // 成长速率 = 本周期掌握度相对上周期的环比变化（真实）；用于环形展示时做 0-100 clamp
  const g = props.growth?.practice_mastery_growth_pct
  if (g === null || g === undefined) return 0
  const v = Number(g || 0)
  // 负增长也展示（环上用绝对值）
  return Math.max(0, Math.min(100, Math.abs(v)))
})
const speedText = computed(() => {
  const g = props.growth?.practice_mastery_growth_pct
  if (g === null || g === undefined) return '—'
  const v = Number(g || 0)
  const sign = v > 0 ? '+' : ''
  return `${sign}${v.toFixed(1)}%`
})

const ringOffset = (pct) => {
  const p = Math.max(0, Math.min(100, Number(pct || 0)))
  const C = 283
  return String(C - (C * p) / 100)
}

const nextMilestone = computed(() => {
  const rows = Array.isArray(props.milestones) ? props.milestones : []
  return rows.find((m) => !m.achieved) || rows[0] || null
})
const nextMilestoneTitle = computed(() => nextMilestone.value?.title || '持续积累数据')
const nextMilestoneDesc = computed(() => nextMilestone.value?.desc || '完成训练或面试后将自动点亮里程碑。')

const normalizeSeries = (arr) => {
  const xs = (Array.isArray(arr) ? arr : []).map((v) => {
    if (v === null || v === undefined) return null
    const n = Number(v)
    return Number.isFinite(n) ? Math.max(0, Math.min(100, n)) : null
  })
  const maxV = Math.max(...xs.filter((x) => x !== null), 1)
  return xs.map((x) => (x === null ? 0 : Math.round((x / maxV) * 84)))
}

const sliceByMode = (arr) => {
  const xs = Array.isArray(arr) ? arr : []
  if (trendMode.value === 'week') return xs.slice(-7)
  if (trendMode.value === 'month') return xs.slice(-30)
  return xs.slice(-90)
}

const masterySeries = computed(() => normalizeSeries(sliceByMode(props.series?.practice_accuracy)))
const interviewSeries = computed(() => normalizeSeries(sliceByMode(props.series?.interview_score)))
const xLabels = computed(() => {
  const ds = sliceByMode(props.series?.dates || [])
  // stitch 只展示短标签；这里用日期的 MM-DD，长度与 bars 数对齐
  return ds.map((s) => {
    const t = String(s || '')
    if (/^\d{4}-\d{2}-\d{2}$/.test(t)) return t.slice(5)
    return ''
  })
})

const breakdown = computed(() => {
  const p = Number(props.indices?.practice_mastery_index || 0)
  const i = Number(props.indices?.interview_performance_index || 0)
  const exp = Number(props.indices?.expression_index || 0)
  return [
    {
      key: 'practice_accuracy',
      icon: 'calculate',
      tone: 't-primary',
      title: '专项训练掌握度',
      desc: '基于各维度正确率与答题量聚合得到',
      value: Math.max(0, Math.min(100, Math.round(p)))
    },
    {
      key: 'interview_score',
      icon: 'forum',
      tone: 't-secondary',
      title: '面试综合表现',
      desc: '基于近周期面试综合分聚合得到',
      value: Math.max(0, Math.min(100, Math.round(i)))
    },
    {
      key: 'expression',
      icon: 'lightbulb',
      tone: 't-tertiary',
      title: '表达与结构化',
      desc: '来自面试维度（如语言表达力/逻辑与思维）',
      value: Math.max(0, Math.min(100, Math.round(exp)))
    }
  ]
})
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.g-analysis {
  --primary: #{$primary};
  --primaryLight: #{$primary-light};
  --secondary: #{$secondary};
  --surfaceLow: #f3f4f6;
  --surface: #fff;
  --outline: rgba(209, 213, 219, 0.65);
  --text: #111827;
  --text2: #6b7280;
}

.header {
  margin-bottom: 18px;
  h2 { margin: 0; font-size: 30px; font-weight: 1000; color: var(--text); }
  p { margin: 8px 0 0; color: var(--text2); }
}

.grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
}

.card {
  background: var(--surface);
  border: 1px solid var(--outline);
  border-radius: 24px;
  padding: 18px;
  box-shadow: 0 18px 36px rgba(17, 24, 39, 0.04);
}

.radar { padding: 18px; }
.card-top {
  display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; margin-bottom: 10px;
}
.ct { font-weight: 1000; color: var(--text); }
.cs { margin-top: 4px; font-size: 11px; color: var(--text2); letter-spacing: 0.14em; text-transform: uppercase; }

.legend { display: flex; gap: 12px; align-items: center; }
.lg { display: inline-flex; gap: 8px; align-items: center; font-size: 12px; color: var(--text2); font-weight: 700; }
.dot { width: 10px; height: 10px; border-radius: 999px; display: inline-block; }
.dot.primary { background: var(--primary); }
.dot.secondary { background: rgba(126, 84, 225, 0.9); }

.radar-box {
  position: relative;
  width: min(420px, 100%);
  aspect-ratio: 1;
  margin: 10px auto 0;
}
.radar-ring {
  position: absolute; inset: 0; border: 1px solid rgba(209, 213, 219, 0.45); border-radius: 999px;
}
.r2 { transform: scale(0.8); }
.r3 { transform: scale(0.6); }
.r4 { transform: scale(0.4); }
.r5 { transform: scale(0.2); }
.lbl {
  position: absolute;
  font-size: 12px;
  font-weight: 900;
  color: var(--text);
}
.lbl.top { top: -6px; left: 50%; transform: translateX(-50%); }
.lbl.right { top: 35%; right: -4px; transform: translateX(28%); }
.lbl.br { bottom: -6px; right: 18%; }
.lbl.bl { bottom: -6px; left: 18%; }
.lbl.left { top: 35%; left: -4px; transform: translateX(-28%); }

.radar-svg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  filter: drop-shadow(0 14px 20px rgba(16, 65, 129, 0.10));
}

.side {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
}

.ringCard {
  background: rgba(25, 107, 213, 0.06);
  border-color: rgba(25, 107, 213, 0.18);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}
.ring-left .ct { font-size: 16px; }
.ring-left .cs { text-transform: none; letter-spacing: 0; font-size: 12px; }
.big { font-size: 34px; font-weight: 1000; color: var(--primary); margin-top: 8px; }
.ring-right { position: relative; width: 104px; height: 104px; }
.mini-ring { width: 100%; height: 100%; transform: rotate(-90deg); }
.mini-ring .bg { fill: none; stroke: rgba(126, 84, 225, 0.16); stroke-width: 8; }
.mini-ring .fg { fill: none; stroke: var(--primary); stroke-width: 8; stroke-linecap: round; stroke-dasharray: 283; transition: stroke-dashoffset 0.8s ease; }
.mini-icon { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; color: var(--primary); }
.mini-icon .material-symbols-outlined { font-size: 30px; }

.next { position: relative; overflow: hidden; background: #f3f4f6; }
.next-row { margin-top: 12px; display: flex; gap: 12px; align-items: flex-start; }
.next-ic { width: 44px; height: 44px; border-radius: 14px; background: rgba(245, 158, 11, 0.12); color: #b45309; display: inline-flex; align-items: center; justify-content: center; }
.next-ic .material-symbols-outlined { font-size: 22px; }
.nx { font-weight: 1000; color: var(--text); }
.ns { margin-top: 6px; color: var(--text2); font-size: 13px; line-height: 1.6; }
.bg-icon { position: absolute; right: -12px; bottom: -12px; opacity: 0.10; transform: scale(1.6); color: var(--text); }
.bg-icon .material-symbols-outlined { font-size: 110px; }

.trend {
  display: grid;
  gap: 12px;
}
.trend-top { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.tt { font-size: 22px; font-weight: 1000; color: var(--text); }
.seg { background: #e5e7eb; border-radius: 12px; padding: 4px; display: inline-flex; gap: 4px; }
.seg-btn {
  border: 0; background: transparent; padding: 6px 10px; border-radius: 10px; cursor: pointer;
  font-weight: 900; font-size: 12px; color: var(--text2);
}
.seg-btn.on { background: #fff; color: var(--text); box-shadow: 0 8px 16px rgba(17, 24, 39, 0.06); }

.trend-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.bar-top { display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 10px; }
.bar-cap { font-size: 11px; font-weight: 900; letter-spacing: 0.14em; text-transform: uppercase; color: var(--text2); margin-bottom: 4px; }
.bar-title { font-weight: 1000; color: var(--text); }
.bar-val { font-size: 22px; font-weight: 1000; color: var(--primary); }
.bar-val.sec { color: var(--secondary); }
.bars { height: 120px; display: flex; align-items: flex-end; gap: 8px; }
.b { flex: 1; background: rgba(16, 65, 129, 0.18); border-radius: 10px 10px 0 0; transition: background 0.15s; }
.b:hover { background: rgba(16, 65, 129, 0.30); }
.b.last { background: linear-gradient(135deg, var(--primaryLight), var(--primary)); }
.bars.sec .b { background: rgba(126, 84, 225, 0.18); }
.b.last.sec { background: rgba(126, 84, 225, 0.85); }
.bar-x { margin-top: 10px; display: flex; justify-content: space-between; font-size: 10px; color: var(--text2); font-weight: 800; }

.break { border-radius: 32px; padding: 18px; }
.rows { margin-top: 14px; display: flex; flex-direction: column; gap: 10px; }
.r { display: grid; grid-template-columns: 48px 1fr 180px 64px; gap: 12px; align-items: center; padding: 12px; border-radius: 18px; background: rgba(255,255,255,0.96); border: 1px solid rgba(209, 213, 219, 0.4); }
.ric { width: 44px; height: 44px; border-radius: 14px; display: flex; align-items: center; justify-content: center; }
.ric .material-symbols-outlined { font-size: 22px; }
.rt .rh { font-weight: 1000; color: var(--text); }
.rt .rs { margin-top: 4px; font-size: 12px; color: var(--text2); line-height: 1.6; }
.trk { height: 10px; border-radius: 999px; background: #eef2ff; overflow: hidden; border: 1px solid rgba(209, 213, 219, 0.35); }
.fill { height: 100%; border-radius: 999px; }
.rv { font-weight: 1000; text-align: right; }

.t-primary { background: rgba(25, 107, 213, 0.12); color: var(--primary); }
.t-secondary { background: rgba(126, 84, 225, 0.12); color: var(--secondary); }
.t-tertiary { background: rgba(245, 158, 11, 0.14); color: #b45309; }
.fill.t-primary { background: linear-gradient(90deg, var(--primaryLight), var(--primary)); }
.fill.t-secondary { background: rgba(126, 84, 225, 0.85); }
.fill.t-tertiary { background: rgba(245, 158, 11, 0.85); }
.rv.t-primary { color: var(--primary); }
.rv.t-secondary { color: var(--secondary); }
.rv.t-tertiary { color: #b45309; }

@media (min-width: 1024px) {
  .grid { grid-template-columns: 7fr 5fr; grid-auto-rows: auto; }
  .radar { grid-column: 1 / 2; }
  .side { grid-column: 2 / 3; }
  .trend { grid-column: 1 / 3; }
  .break { grid-column: 1 / 3; }
}

@media (max-width: 980px) {
  .trend-grid { grid-template-columns: 1fr; }
  .r { grid-template-columns: 48px 1fr; grid-template-rows: auto auto; }
  .trk { grid-column: 1 / -1; }
  .rv { grid-column: 1 / -1; text-align: left; }
}
</style>

