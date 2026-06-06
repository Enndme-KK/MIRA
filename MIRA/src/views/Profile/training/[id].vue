<template>
  <div class="profile-training-detail">
    <div class="top">
      <button class="back" type="button" @click="router.back()">
        <span class="material-symbols-outlined">arrow_back</span>
        返回
      </button>
      <div class="title">
        <div class="h">{{ report?.session?.job_name || '专项训练详情' }}</div>
        <div class="sub">{{ fmtTime(report?.session?.completed_at || report?.session?.created_at) }}</div>
      </div>
    </div>

    <div class="card" v-if="loading">
      加载中...
      <div class="hint" v-if="generating">（正在首次生成 DeepSeek 深度建议，可能需要几十秒，生成后会自动刷新）</div>
    </div>
    <div class="card" v-else-if="error">{{ error }}</div>

    <div class="grid" v-else>
      <section class="card">
        <div class="sec-title">练习报告</div>
        <div class="metrics">
          <div class="m">
            <div class="k">正确率</div>
            <div class="v">{{ report?.session?.accuracy ?? 0 }}%</div>
          </div>
          <div class="m">
            <div class="k">答对/答题</div>
            <div class="v">{{ report?.session?.correct ?? 0 }}/{{ report?.session?.answered ?? 0 }}</div>
          </div>
          <div class="m">
            <div class="k">题量</div>
            <div class="v">{{ report?.session?.total_questions ?? 0 }}</div>
          </div>
        </div>
        <div class="advice">
          <div class="sec-title sec-title--small">建议</div>
          <div class="advice-rich" v-html="adviceHtml"></div>
          <div class="hint" v-if="generating">DeepSeek 建议生成中…完成后会自动更新本页。</div>
        </div>
      </section>

      <section class="card">
        <div class="sec-title">错题（系统会在下次优先出这些题直到做对）</div>
        <div class="empty" v-if="(report?.wrong_questions || []).length === 0">本轮没有错题</div>
        <div class="wrong-list" v-else>
          <div class="wrong" v-for="w in report.wrong_questions" :key="w.order_no">
            <div class="w-top">
              <div class="w-idx">第 {{ w.order_no }} 题</div>
              <div class="w-cat">{{ w.category || '未分类' }}</div>
            </div>
            <div class="w-stem">{{ w.stem }}</div>
            <div class="w-ans">
              <span>你的答案：<b class="bad">{{ w.user_answer || '-' }}</b></span>
              <span class="dot">·</span>
              <span>正确答案：<b class="ok">{{ w.correct_answer }}</b></span>
            </div>
            <div class="w-exp" v-if="w.explanation">{{ w.explanation }}</div>
            <details class="w-detail" v-if="w.analysis">
              <summary>查看详细解析</summary>
              <pre class="w-pre">{{ w.analysis }}</pre>
            </details>
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { fetchPracticeReport } from '@/api/practice.js'

const route = useRoute()
const router = useRouter()
const id = route.params.id

const report = ref(null)
const loading = ref(false)
const error = ref('')
const generating = ref(false)
let pollTimer = null

const escapeHtml = (s) =>
  String(s ?? '')
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#039;')

const isHeadingLine = (line) => {
  const t = String(line || '').trim()
  if (!t) return false
  // 常见“小标题”样式：①【xxx】 ②“下一轮训练清单：” ③“验收标准：”
  if (/^(\d+[\.\)、]|\-|\*)\s*【[^】]{2,}】/.test(t)) return true
  if (/^【[^】]{2,}】/.test(t)) return true
  if (/(：|:)\s*$/.test(t) && t.length <= 28) return true
  if (/(训练清单|下一轮|验收标准|常见误区|如何自测|复盘|结论|重点|建议)\s*(：|:)?$/.test(t)) return true
  return false
}

const adviceHtml = computed(() => {
  const raw = report.value?.advice || '-'
  const lines = String(raw).split(/\r?\n/)
  const blocks = []
  for (const line of lines) {
    const safe = escapeHtml(line)
    if (!String(line).trim()) {
      blocks.push('<div class="adv-spacer"></div>')
      continue
    }
    if (isHeadingLine(line)) {
      blocks.push(`<div class="adv-line adv-h"><strong>${safe}</strong></div>`)
    } else {
      blocks.push(`<div class="adv-line">${safe}</div>`)
    }
  }
  return blocks.join('')
})

const fmtTime = (iso) => {
  if (!iso) return '-'
  try {
    const d = new Date(iso)
    const pad = (n) => String(n).padStart(2, '0')
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`
  } catch (_) {
    return String(iso)
  }
}

const load = async () => {
  loading.value = true
  error.value = ''
  try {
    const r = await fetchPracticeReport(id)
    report.value = r
    generating.value = !!r?.generating

    // 后端若在后台生成深度建议，则轮询直到生成完毕（下次将直接读库缓存）
    if (generating.value && !pollTimer) {
      pollTimer = setInterval(async () => {
        try {
          const r2 = await fetchPracticeReport(id)
          report.value = r2
          generating.value = !!r2?.generating
          if (!generating.value) {
            clearInterval(pollTimer)
            pollTimer = null
          }
        } catch (_) {}
      }, 3000)
    }
  } catch (e) {
    error.value = e?.message || '加载失败'
  } finally {
    loading.value = false
  }
}

onMounted(load)
onUnmounted(() => {
  if (pollTimer) clearInterval(pollTimer)
  pollTimer = null
})
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.profile-training-detail {
  width: 100%;
  font-family: "Microsoft YaHei", "微软雅黑", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue",
    Arial, "Noto Sans", "PingFang SC", "Hiragino Sans GB", "Source Han Sans SC", sans-serif;
}
.top {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}
.back {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  border: 1px solid $border-light;
  background: $white;
  border-radius: 10px;
  padding: 8px 10px;
  cursor: pointer;
}
.title .h {
  font-size: 18px;
  font-weight: 900;
  color: $text-primary;
}
.title .sub {
  margin-top: 4px;
  color: $text-secondary;
  font-size: 12px;
}
.grid {
  display: grid;
  grid-template-columns: 1.2fr 1fr;
  gap: 12px;
}
.card {
  background: $white;
  border: 1px solid $border-light;
  border-radius: 12px;
  padding: 16px;
}
.hint {
  margin-top: 8px;
  color: $text-secondary;
  font-size: 12px;
}
.sec-title {
  font-weight: 900;
  color: $text-primary;
  margin-bottom: 10px;
}
.sec-title--small {
  margin-top: 12px;
  margin-bottom: 10px;
  font-size: 14px;
  letter-spacing: 0.02em;
}
.metrics {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
}
.m {
  background: $bg-gray;
  border-radius: 12px;
  padding: 10px;
  .k {
    color: $text-secondary;
    font-size: 12px;
    margin-bottom: 6px;
  }
  .v {
    color: $primary;
    font-weight: 900;
    font-size: 18px;
  }
}
.advice-rich {
  color: $text-regular;
  font-size: 14px;
  line-height: 1.85;
}
.adv-line {
  white-space: pre-wrap;
  word-break: break-word;
}
.adv-h {
  color: $text-primary;
  margin-top: 10px;
  strong { font-weight: 900; }
}
.adv-spacer { height: 10px; }
.empty {
  color: $text-secondary;
  padding: 22px 0;
  text-align: center;
}
.wrong-list { display: flex; flex-direction: column; gap: 10px; }
.wrong {
  border: 1px solid $border-light;
  border-radius: 12px;
  padding: 10px;
  background: rgba(255, 255, 255, 0.96);
}
.w-top { display: flex; justify-content: space-between; gap: 10px; margin-bottom: 6px; }
.w-idx { font-weight: 900; color: $text-primary; }
.w-cat { font-size: 12px; color: $text-secondary; }
.w-stem { color: $text-primary; font-weight: 700; line-height: 1.65; font-size: 14px; }
.w-ans { margin-top: 6px; color: $text-secondary; font-size: 13px; }
.dot { margin: 0 6px; opacity: 0.6; }
.bad { color: $danger; }
.ok { color: $success; }
.w-exp { margin-top: 8px; color: $text-regular; font-size: 13px; line-height: 1.75; }
.w-detail { margin-top: 8px; }
.w-pre {
  margin: 8px 0 0;
  white-space: pre-wrap;
  font-size: 13px;
  line-height: 1.8;
  color: $text-regular;
  font-family: "Microsoft YaHei", "微软雅黑", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono',
    'Courier New', monospace;
}

@media (max-width: 980px) {
  .grid { grid-template-columns: 1fr; }
}
</style>

