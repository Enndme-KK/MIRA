<template>
  <div class="practice-session">
    <NavBar />
    <main class="main" v-if="state.session">
      <div class="container">
        <div class="header">
          <div class="crumb">
            <span class="crumb-item">{{ state.session.job_name }}</span>
            <span class="material-symbols-outlined sep">chevron_right</span>
            <span class="crumb-item crumb-item--active">题目 {{ String(currentQuestion?.order_no || 1).padStart(2, '0') }}/{{ state.session.total_questions }}</span>
          </div>
          <div class="title-row">
            <h1 class="title">{{ state.session.job_name }} · 答题训练</h1>
            <div class="status">
              <div class="pill">
                <span class="material-symbols-outlined fill">timer</span>
                <span class="mono">{{ timeText }}</span>
              </div>
              <div class="pill pill--muted">
                <span class="material-symbols-outlined">stacked_line_chart</span>
                <span>{{ answeredCount }}/{{ state.session.total_questions }}</span>
              </div>
            </div>
          </div>
        </div>

        <div class="grid" v-if="currentQuestion">
          <section class="card question">
            <div class="accent" aria-hidden="true"></div>
            <div class="q-meta">
              <span class="q-index">第 {{ currentQuestion.order_no }} 题</span>
              <span class="q-tip" v-if="!showResult">请选择最佳答案</span>
              <span class="q-tip" v-else>已提交，可查看解析</span>
            </div>
            <div class="q-stem">{{ currentQuestion.stem }}</div>
            <div class="q-placeholder">
              <div class="placeholder-title">
                <span class="material-symbols-outlined">schema</span>
                参考示意（可选）
              </div>
              <div class="placeholder-box">
                <span class="material-symbols-outlined">image</span>
                <span>此题暂无配图</span>
              </div>
            </div>
          </section>

          <section class="options">
            <div class="options-hint">请选择最佳答案</div>
            <button
              v-for="(opt, i) in currentQuestion.options"
              :key="i"
              class="opt"
              type="button"
              :class="{
                active: selected === letters[i],
                right: showResult && currentQuestion.correct_answer === letters[i],
                wrong: showResult && selected === letters[i] && !currentQuestion.is_correct
              }"
              @click="choose(letters[i])"
              :disabled="showResult || submittingRound"
            >
              <span class="letter">{{ letters[i] }}</span>
              <span class="text">{{ opt }}</span>
            </button>
          </section>

          <!-- 横向铺满：与上方整体宽度对齐 -->
          <section class="analysis-wide card" v-if="showResult">
            <div class="analysis-body">
              <div class="analysis-top">
                <div class="badge" :class="{ ok: currentQuestion.is_correct, bad: !currentQuestion.is_correct }">
                  {{ currentQuestion.is_correct ? '回答正确' : '回答错误' }}
                </div>
                <div class="meta-row">
                  <div class="meta-box">
                    <div class="k">你的答案</div>
                    <div class="v mono">{{ currentQuestion.user_answer }}</div>
                  </div>
                  <div class="meta-box">
                    <div class="k">正确答案</div>
                    <div class="v mono">{{ currentQuestion.correct_answer }}</div>
                  </div>
                  <div class="meta-box">
                    <div class="k">结果</div>
                    <div class="v">{{ currentQuestion.is_correct ? '正确' : '错误' }}</div>
                  </div>
                </div>
              </div>

              <div class="analysis-title">解析</div>
              <pre class="analysis-pre">{{ currentQuestion.analysis }}</pre>
            </div>
          </section>
        </div>

      </div>
    </main>

    <footer class="actionbar" v-if="state.session && currentQuestion">
      <div class="actionbar-inner">
        <button class="ghost" type="button" @click="flag">反馈问题</button>
        <div class="right">
          <button class="ghost" type="button" @click="prevQuestion" :disabled="pointer <= 0">上一题</button>
          <button
            class="ghost"
            type="button"
            @click="nextQuestion"
            :disabled="pointer >= state.session.total_questions - 1"
          >
            下一题
          </button>
          <button class="ghost" type="button" @click="skip" :disabled="state.session.status === 'completed'">跳过</button>
          <button class="primary" type="button" :disabled="!canSubmitRound" @click="submitRound">
            <span class="btn-text">{{ submittingRound ? '提交中...' : '提交本轮' }}</span>
            <span class="material-symbols-outlined">check_circle</span>
          </button>
        </div>
      </div>
      <div class="progressbar" aria-hidden="true">
        <div class="progressbar-fill" :style="{ width: progressPercent + '%' }"></div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import NavBar from '@/views/Home/components/NavBar.vue'
import { fetchPracticeSession, submitPracticeAnswer } from '@/api/practice.js'

const route = useRoute()
const sessionId = route.params.id
const state = ref({ session: null, questions: [] })

const letters = ['A', 'B', 'C', 'D']
const selected = ref('')
const pointer = ref(0)
const draftAnswers = ref({}) // { [questionId]: 'A'|'B'|'C'|'D' }
const submittingRound = ref(false)

const answeredCount = computed(() => state.value.questions.filter(q => q.user_answer).length)
const currentQuestion = computed(() => state.value.questions[pointer.value] || null)
const showResult = computed(() => !!currentQuestion.value?.user_answer)
const canSubmitRound = computed(() => {
  if (!state.value.session) return false
  if (submittingRound.value) return false
  if (state.value.session.status === 'completed') return false
  const qs = state.value.questions || []
  if (!qs.length) return false
  // 必须每题都有答案（已提交或草稿）
  return qs.every(q => (q.user_answer || draftAnswers.value[String(q.id)]))
})
const progressPercent = computed(() => {
  const total = Number(state.value.session?.total_questions || 0) || 0
  if (!total) return 0
  return Math.min(100, Math.max(0, (answeredCount.value / total) * 100))
})

// 轻量计时（UI 用），不依赖后端
const timerStart = ref(Date.now())
const nowTick = ref(Date.now())
let t = null
const timeText = computed(() => {
  const s = Math.max(0, Math.floor((nowTick.value - timerStart.value) / 1000))
  const mm = String(Math.floor(s / 60)).padStart(2, '0')
  const ss = String(s % 60).padStart(2, '0')
  return `${mm}:${ss}`
})

const load = async () => {
  const r = await fetchPracticeSession(sessionId)
  state.value = r
  const next = r.questions.findIndex(q => !q.user_answer)
  pointer.value = next >= 0 ? next : Math.max((r.questions.length || 1) - 1, 0)
  const cq = currentQuestion.value
  selected.value = (cq?.user_answer || draftAnswers.value[String(cq?.id)] || '')
}

onMounted(() => {
  timerStart.value = Date.now()
  nowTick.value = Date.now()
  t = setInterval(() => { nowTick.value = Date.now() }, 1000)
  load()
})
onUnmounted(() => {
  if (t) clearInterval(t)
  t = null
})

const choose = (v) => {
  selected.value = v
  if (currentQuestion.value?.id) {
    draftAnswers.value[String(currentQuestion.value.id)] = v
  }
}

const nextQuestion = async () => {
  if (pointer.value < state.value.questions.length - 1) {
    pointer.value += 1
    const cq = currentQuestion.value
    selected.value = (cq?.user_answer || draftAnswers.value[String(cq?.id)] || '')
  }
}

const prevQuestion = () => {
  if (pointer.value > 0) {
    pointer.value -= 1
    const cq = currentQuestion.value
    selected.value = (cq?.user_answer || draftAnswers.value[String(cq?.id)] || '')
  }
}

const skip = () => {
  if (pointer.value < state.value.questions.length - 1) {
    pointer.value += 1
    const cq = currentQuestion.value
    selected.value = (cq?.user_answer || draftAnswers.value[String(cq?.id)] || '')
  }
}

const submitRound = async () => {
  if (!canSubmitRound.value) return
  submittingRound.value = true
  try {
    for (const q of state.value.questions || []) {
      if (q.user_answer) continue
      const a = String(draftAnswers.value[String(q.id)] || '').toUpperCase()
      if (!a) continue
      const r = await submitPracticeAnswer(sessionId, { question_id: q.id, user_answer: a })
      // 用返回结果就地更新，避免必须 reload 才能看到解析
      q.user_answer = a
      q.is_correct = !!r.is_correct
      q.correct_answer = r.correct_answer || q.correct_answer
      q.analysis = r.analysis || q.analysis
    }
    await load()
  } finally {
    submittingRound.value = false
  }
}

const flag = () => {
  alert('已记录反馈，我们会尽快处理。')
}
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.practice-session {
  min-height: 100vh;
  background: $bg-body;
  display: flex;
  flex-direction: column;
}

.main { flex: 1; padding-bottom: 110px; }
.container { width: $container-width; margin: 18px auto 24px; }

.header {
  background: linear-gradient(180deg, rgba(16, 65, 129, 0.09) 0%, rgba(16, 65, 129, 0.03) 100%);
  border: 1px solid rgba(16, 65, 129, 0.10);
  border-radius: 16px;
  padding: 18px 18px 16px;
  backdrop-filter: blur(8px);
}
.crumb {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: rgba(75, 85, 99, 0.78);
  margin-bottom: 10px;
}
.sep { font-size: 16px; opacity: 0.7; }
.crumb-item--active { color: $primary; font-weight: 800; }

.title-row {
  display: flex;
  gap: 12px;
  align-items: flex-end;
  justify-content: space-between;
  flex-wrap: wrap;
}
.title {
  margin: 0;
  font-size: 30px;
  font-weight: 900;
  letter-spacing: -0.02em;
  color: $text-primary;
}
.status {
  display: flex;
  gap: 10px;
  align-items: center;
}
.pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  height: 38px;
  padding: 0 12px;
  border-radius: 999px;
  border: 1px solid rgba(17, 24, 39, 0.08);
  background: rgba(255, 255, 255, 0.92);
  color: $text-regular;
  font-weight: 700;
  font-size: 13px;
  .material-symbols-outlined { font-size: 18px; color: $primary; }
  .fill { font-variation-settings: 'FILL' 1; }
}
.pill--muted { background: rgba(243, 244, 246, 0.85); }
.mono { font-variant-numeric: tabular-nums; font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace; }

.grid {
  margin-top: 14px;
  display: grid;
  grid-template-columns: 7fr 5fr;
  gap: 14px;
  align-items: start;
}

.card {
  background: rgba(255, 255, 255, 0.96);
  border: 1px solid rgba(17, 24, 39, 0.08);
  border-radius: 18px;
  box-shadow: 0 18px 40px rgba(17, 24, 39, 0.06);
}

.question {
  position: relative;
  padding: 18px;
  overflow: hidden;
}
.accent {
  position: absolute;
  top: 0;
  left: 0;
  width: 4px;
  height: 100%;
  background: linear-gradient(180deg, $primary 0%, #0b2f60 100%);
}
.q-meta {
  display: flex;
  gap: 10px;
  align-items: center;
  justify-content: space-between;
  padding-left: 6px;
  margin-bottom: 10px;
  color: rgba(75, 85, 99, 0.82);
  font-size: 12px;
  font-weight: 700;
}
.q-index { letter-spacing: 0.08em; text-transform: uppercase; }
.q-tip { font-weight: 600; }
.q-stem {
  padding-left: 6px;
  font-size: 18px;
  font-weight: 900;
  color: $text-primary;
  line-height: 1.65;
}

.q-placeholder { margin-top: 14px; padding-left: 6px; }
.placeholder-title {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: rgba(75, 85, 99, 0.78);
  font-weight: 900;
  margin-bottom: 10px;
  .material-symbols-outlined { font-size: 18px; color: rgba(16, 65, 129, 0.85); }
}
.placeholder-box {
  height: 170px;
  border-radius: 14px;
  border: 1px dashed rgba(16, 65, 129, 0.26);
  background: rgba(16, 65, 129, 0.03);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  color: rgba(75, 85, 99, 0.72);
  font-weight: 700;
  .material-symbols-outlined { color: rgba(16, 65, 129, 0.75); }
}

.options {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.options-hint {
  padding: 0 6px;
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: rgba(75, 85, 99, 0.78);
  font-weight: 900;
  margin: 8px 0 2px;
}
.opt {
  width: 100%;
  text-align: left;
  border-radius: 18px;
  border: 1px solid rgba(17, 24, 39, 0.10);
  background: rgba(255, 255, 255, 0.96);
  padding: 14px 14px;
  display: flex;
  gap: 12px;
  align-items: flex-start;
  cursor: pointer;
  transition: transform 0.12s ease, border-color 0.12s ease, box-shadow 0.12s ease, background 0.12s ease;
  &:hover:enabled {
    transform: translateY(-1px);
    border-color: rgba(16, 65, 129, 0.25);
    box-shadow: 0 16px 34px rgba(16, 65, 129, 0.10);
    background: white;
  }
  &:disabled { cursor: not-allowed; opacity: 0.92; }
}
.letter {
  width: 32px;
  height: 32px;
  border-radius: 12px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-weight: 900;
  background: $gray-100;
  border: 1px solid rgba(17, 24, 39, 0.08);
  color: rgba(75, 85, 99, 0.85);
  flex-shrink: 0;
}
.text { color: $text-primary; font-weight: 700; line-height: 1.55; }

.opt.active {
  border-color: rgba(16, 65, 129, 0.50);
  background: rgba(16, 65, 129, 0.06);
  .letter {
    background: $primary;
    color: white;
    border-color: $primary;
  }
}
.opt.right {
  border-color: rgba(16, 185, 129, 0.55);
  background: rgba(16, 185, 129, 0.06);
}
.opt.wrong {
  border-color: rgba(239, 68, 68, 0.55);
  background: rgba(239, 68, 68, 0.06);
}

.analysis-wide {
  grid-column: 1 / -1;
  margin-top: 0;
  padding: 14px;
}
.analysis-top { margin-bottom: 10px; }
.badge {
  display: inline-flex;
  align-items: center;
  height: 30px;
  padding: 0 12px;
  border-radius: 999px;
  font-weight: 900;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  font-size: 12px;
  border: 1px solid rgba(17, 24, 39, 0.10);
  background: rgba(243, 244, 246, 0.7);
  margin-bottom: 10px;
}
.badge.ok { color: $success; border-color: rgba(16, 185, 129, 0.35); background: rgba(16, 185, 129, 0.08); }
.badge.bad { color: $danger; border-color: rgba(239, 68, 68, 0.35); background: rgba(239, 68, 68, 0.08); }

.meta-row {
  display: flex;
  gap: 10px;
  align-items: stretch;
}
.meta-box {
  flex: 1;
  min-width: 0;
  border: 1px solid rgba(17, 24, 39, 0.08);
  background: rgba(249, 250, 251, 0.9);
  border-radius: 14px;
  padding: 10px 12px;
}
.meta-box .k {
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: rgba(75, 85, 99, 0.78);
  font-weight: 900;
  margin-bottom: 6px;
}
.meta-box .v {
  font-size: 14px;
  font-weight: 900;
  color: $text-primary;
}
.meta-box .mono {
  font-variant-numeric: tabular-nums;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace;
}
.analysis-title {
  font-size: 12px;
  font-weight: 900;
  color: rgba(75, 85, 99, 0.88);
  letter-spacing: 0.14em;
  text-transform: uppercase;
  margin-bottom: 8px;
}
.analysis-pre {
  margin: 0;
  white-space: pre-wrap;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', 'Courier New', monospace;
  font-size: 14px;
  line-height: 1.75;
  color: rgba(31, 41, 55, 0.88);
}


.actionbar {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.92);
  border-top: 1px solid rgba(17, 24, 39, 0.08);
  backdrop-filter: blur(14px);
  z-index: 50;
}
.actionbar-inner {
  width: $container-width;
  margin: 0 auto;
  height: 80px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}
.right { display: flex; gap: 10px; align-items: center; }

.ghost {
  height: 42px;
  padding: 0 14px;
  border-radius: 12px;
  border: 1px solid rgba(17, 24, 39, 0.10);
  background: rgba(243, 244, 246, 0.7);
  color: rgba(75, 85, 99, 0.9);
  font-weight: 800;
  cursor: pointer;
  transition: all 0.14s ease;
  &:hover:enabled {
    background: rgba(238, 244, 255, 0.9);
    border-color: rgba(16, 65, 129, 0.20);
    color: $primary;
  }
  &:disabled { opacity: 0.6; cursor: not-allowed; }
}
.primary {
  height: 42px;
  padding: 0 16px;
  border-radius: 12px;
  border: none;
  background: linear-gradient(180deg, rgba(16, 65, 129, 1) 0%, rgba(12, 45, 92, 1) 100%);
  color: white;
  font-weight: 900;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 16px 34px rgba(16, 65, 129, 0.20);
  transition: transform 0.12s ease, opacity 0.12s ease;
  &:hover:enabled { opacity: 0.95; }
  &:active:enabled { transform: scale(0.98); }
  &:disabled { opacity: 0.55; cursor: not-allowed; box-shadow: none; }
  .material-symbols-outlined { font-size: 18px; }
}

.btn-text {
  display: inline-block;
  line-height: 1;
}

.progressbar { height: 4px; background: rgba(17, 24, 39, 0.06); }
.progressbar-fill { height: 100%; background: $primary; transition: width 0.2s ease; }

@media (max-width: 980px) {
  .grid { grid-template-columns: 1fr; }
  .report-grid { grid-template-columns: 1fr; }
  .meta-row { grid-template-columns: 1fr; }
}
</style>
