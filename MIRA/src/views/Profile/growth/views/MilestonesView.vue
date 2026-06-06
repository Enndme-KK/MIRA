<template>
  <div class="g-ms">
    <section class="hero">
      <div class="ring">
        <svg class="big-ring" viewBox="0 0 256 256">
          <circle class="bg" cx="128" cy="128" r="110" />
          <circle class="fg" cx="128" cy="128" r="110" :style="{ strokeDashoffset: ringOffset(progressPct) }" />
        </svg>
        <div class="center">
          <div class="pct">{{ progressPct }}%</div>
          <div class="lab">进度</div>
        </div>
      </div>

      <div class="hero-text">
        <div class="badge">当前主攻目标</div>
        <div class="h">迈向“面试稳态”里程碑</div>
        <div class="p">当你的专项训练与面试表现都趋于稳定，系统会自动点亮关键里程碑并给出下一步训练建议。</div>
        <div class="btns">
          <button class="btn primary" type="button" @click="$emit('go', 'practice')">
            继续专项训练
            <span class="material-symbols-outlined">trending_up</span>
          </button>
          <button class="btn ghost" type="button" @click="$emit('go', 'interview')">去模拟面试</button>
        </div>
      </div>

      <div class="decor">
        <span class="material-symbols-outlined">potted_plant</span>
      </div>
    </section>

    <section class="sec">
      <div class="sec-top">
        <div>
          <div class="st">已达成里程碑</div>
          <div class="sp">每一个标记点都见证了你的积累与进步</div>
        </div>
      </div>

      <div class="grid">
        <div class="card" v-for="m in items" :key="m.key">
          <div class="ic" :class="{ on: !!m.achieved }">
            <span class="material-symbols-outlined" style="font-variation-settings:'FILL' 1;">{{ iconOf(m) }}</span>
          </div>
          <div class="ct">{{ m.title }}</div>
          <div class="cd">{{ m.desc }}</div>
          <div class="foot">
            <span>{{ metaText(m) || '-' }}</span>
            <span class="state" :class="{ on: !!m.achieved }">{{ m.achieved ? '已点亮' : '未点亮' }}</span>
          </div>
        </div>
      </div>
    </section>

    <section class="bottom">
      <div class="quote">
        <div class="img">
          <img
            class="motto-img"
            alt="growth motto"
            src="https://lh3.googleusercontent.com/aida-public/AB6AXuAh1ZvovcXYCZyBg0jSflWE8y31hTl8e78r6MXTGcy4zLn58k_Tgmu99lJ9Vv7Zyf8U-oD9TjrcCX4F-azyH2qTT4zj3ChakMM0qs3X6RURvV8OJ_O3EMozf4LbyuzQb_hLx5MQo2YYw6hQmJMUUmc6vZIYOiqXU62lbRGdfNEJKiv57FVurqPOOe6nLPBI7O0Rl2rXrkSEb4D7quUKmbb7_NeVmajKp0fnZZ4swwJMSeIojNpw8iKgRkNnsJ1bKfefqG8NfRVITpyb"
          />
        </div>
        <div>
          <div class="qh">成长格言</div>
          <div class="qp">“千里之行，始于足下。” 每一次训练与复盘，都会沉淀为你面试中的确定性。</div>
        </div>
      </div>
      <div class="count">
        <div class="ck">累计里程碑点亮</div>
        <div class="cv">{{ achievedCount }}</div>
        <div class="cs">坚持记录，系统会给出更精准的下一步建议</div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  items: { type: Array, default: () => [] },
  indices: { type: Object, default: () => ({}) },
  milestoneProgress: { type: Object, default: null }
})
defineEmits(['go'])

const achievedCount = computed(() => (props.items || []).filter((x) => !!x.achieved).length)

const progressPct = computed(() => {
  const p = props.milestoneProgress?.progress_pct
  if (p !== null && p !== undefined) {
    const v = Number(p || 0)
    return Math.max(0, Math.min(100, Math.round(v)))
  }
  // fallback：严格按点亮数/总数（真实）
  const total = Math.max((props.items || []).length, 1)
  return Math.round((achievedCount.value / total) * 100)
})

const ringOffset = (pct) => {
  const p = Math.max(0, Math.min(100, Number(pct || 0)))
  const C = 2 * Math.PI * 110
  return String(C - (C * p) / 100)
}

const iconOf = (m) => {
  const k = String(m?.key || '')
  if (k.includes('first')) return 'rocket_launch'
  if (k.includes('score')) return 'verified'
  if (k.includes('acc')) return 'auto_awesome'
  return 'workspace_premium'
}

const metaText = (m) => {
  const meta = m?.meta || {}
  if (meta.best_accuracy != null) return `最佳正确率 ${meta.best_accuracy}%`
  if (meta.best_score != null) return `最高综合分 ${meta.best_score}/100`
  return ''
}
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.g-ms {
  --primary: #{$primary};
  --primaryLight: #{$primary-light};
  --secondary: #{$secondary};
  --surface: #fff;
  --surfaceLow: #f3f4f6;
  --outline: rgba(209, 213, 219, 0.65);
  --text: #111827;
  --text2: #6b7280;
}

.hero {
  position: relative;
  overflow: hidden;
  background: var(--surfaceLow);
  border-radius: 32px;
  padding: 26px;
  display: grid;
  grid-template-columns: 280px 1fr;
  gap: 22px;
  align-items: center;
}

.ring { position: relative; width: 256px; height: 256px; margin: 0 auto; }
.big-ring { width: 100%; height: 100%; transform: rotate(-90deg); }
.bg { fill: none; stroke: rgba(126, 84, 225, 0.16); stroke-width: 12; }
.fg { fill: none; stroke: var(--primary); stroke-width: 12; stroke-linecap: round; stroke-dasharray: 691.15; transition: stroke-dashoffset 0.9s ease; }
.center {
  position: absolute; inset: 0;
  display: flex; flex-direction: column;
  align-items: center; justify-content: center;
  text-align: center;
}
.pct { font-size: 40px; font-weight: 1000; color: var(--text); }
.lab { margin-top: 6px; font-size: 12px; font-weight: 900; color: var(--text2); letter-spacing: 0.16em; text-transform: uppercase; }

.hero-text .badge {
  display: inline-block;
  padding: 6px 10px;
  border-radius: 999px;
  background: rgba(25, 107, 213, 0.14);
  color: var(--primary);
  font-size: 12px;
  font-weight: 1000;
  letter-spacing: 0.02em;
}
.hero-text .h { margin-top: 12px; font-size: 38px; font-weight: 1000; color: var(--text); letter-spacing: -0.02em; }
.hero-text .p { margin-top: 12px; color: var(--text2); font-size: 15px; line-height: 1.85; max-width: 720px; }
.btns { margin-top: 14px; display: flex; gap: 12px; flex-wrap: wrap; }
.btn {
  border: 0; border-radius: 14px; padding: 12px 16px;
  font-weight: 1000; cursor: pointer; transition: all 0.15s ease;
  display: inline-flex; align-items: center; gap: 8px;
}
.btn.primary { background: linear-gradient(135deg, var(--primaryLight), var(--primary)); color: #fff; box-shadow: 0 18px 30px rgba(16, 65, 129, 0.18); }
.btn.primary:hover { transform: translateY(-1px); }
.btn.ghost { background: #fff; color: var(--text); border: 1px solid rgba(209, 213, 219, 0.75); }
.btn.ghost:hover { background: #f9fafb; }
.btn .material-symbols-outlined { font-size: 18px; }

.decor {
  position: absolute;
  right: -18px;
  bottom: -24px;
  opacity: 0.10;
  color: var(--text);
}
.decor .material-symbols-outlined { font-size: 220px; }

.sec { margin-top: 18px; }
.sec-top { display: flex; justify-content: space-between; align-items: flex-end; gap: 12px; margin-bottom: 12px; }
.st { font-size: 22px; font-weight: 1000; color: var(--text); }
.sp { margin-top: 6px; color: var(--text2); }

.grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
}
.card {
  background: var(--surface);
  border: 1px solid var(--outline);
  border-radius: 24px;
  padding: 18px;
  box-shadow: 0 14px 26px rgba(17, 24, 39, 0.04);
  transition: all 0.2s ease;
}
.card:hover { box-shadow: 0 22px 42px rgba(16, 65, 129, 0.10); transform: translateY(-1px); border-color: rgba(16, 65, 129, 0.20); }
.ic {
  width: 56px; height: 56px; border-radius: 18px;
  display: flex; align-items: center; justify-content: center;
  background: rgba(25, 107, 213, 0.10); color: var(--primary);
}
.ic.on { background: rgba(16, 185, 129, 0.12); color: #0f766e; }
.ic .material-symbols-outlined { font-size: 28px; }
.ct { margin-top: 12px; font-size: 18px; font-weight: 1000; color: var(--text); }
.cd { margin-top: 8px; color: var(--text2); font-size: 13px; line-height: 1.8; min-height: 44px; }
.foot {
  margin-top: 12px;
  padding-top: 10px;
  border-top: 1px solid rgba(209, 213, 219, 0.35);
  font-size: 12px;
  color: var(--text2);
  display: flex; justify-content: space-between; gap: 10px;
}
.state { font-weight: 1000; color: #9ca3af; }
.state.on { color: #0f766e; }

.bottom {
  margin-top: 18px;
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 12px;
}
.quote {
  /* 参考 stitch：淡青色叙事卡 */
  background: rgba(24, 160, 251, 0.10);
  border: 1px solid rgba(24, 160, 251, 0.18);
  border-radius: 32px;
  padding: 18px;
  display: flex;
  align-items: center;
  gap: 14px;
}
.img {
  width: 96px;
  height: 96px;
  border-radius: 24px;
  overflow: hidden;
  background: rgba(255, 255, 255, 0.7);
  border: 1px solid rgba(209, 213, 219, 0.45);
  box-shadow: 0 16px 26px rgba(16, 65, 129, 0.08);
  display: flex;
  align-items: center;
  justify-content: center;
}
.motto-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.qh { font-weight: 1000; color: #0b2a55; }
.qp { margin-top: 8px; color: rgba(11, 42, 85, 0.78); font-style: italic; line-height: 1.8; }

.count {
  /* 参考 stitch：金色统计卡 */
  background: #c49400;
  border: 1px solid rgba(196, 148, 0, 0.85);
  border-radius: 32px;
  padding: 18px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.ck { font-weight: 900; color: rgba(67, 48, 0, 0.72); letter-spacing: 0.14em; text-transform: uppercase; font-size: 12px; }
.cv { margin-top: 8px; font-size: 48px; font-weight: 1000; color: rgba(67, 48, 0, 0.95); }
.cs { margin-top: 8px; color: rgba(67, 48, 0, 0.78); font-weight: 800; font-size: 12px; line-height: 1.6; }

@media (max-width: 1100px) {
  .hero { grid-template-columns: 1fr; }
  .ring { width: 220px; height: 220px; }
}
@media (max-width: 980px) {
  .grid { grid-template-columns: 1fr; }
  .bottom { grid-template-columns: 1fr; }
}
</style>

