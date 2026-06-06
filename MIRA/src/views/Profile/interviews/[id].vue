<template>
  <div class="interview-detail">
    <div class="detail-header">
      <button class="back-btn" @click="router.back()">
        <i class="fas fa-arrow-left"></i> 返回
      </button>
    </div>

    <div v-if="record" class="detail-content">
      <div class="title-section">
        <h1>{{ record.topic }}</h1>
        <div class="meta">
          <span class="type" :class="record.type">
            {{ record.type === 'video' ? '视频面试' : '文字面试' }}
          </span>
          <span class="date">{{ record.date }} {{ record.time }}</span>
        </div>
      </div>

      <!-- 评分卡片 -->
      <div class="score-card">
        <div class="overall-score">
          <div class="score-value">{{ record.score }}</div>
          <div class="score-label">综合评分</div>
          <div v-if="record.score100 !== null && record.score100 !== undefined" class="score-label">({{ record.score100 }}/100)</div>
          <div class="stars">
            <span v-for="i in 5" :key="i" class="star" :class="{ filled: i <= Math.floor(record.score) }">
              ★
            </span>
          </div>
        </div>
        <div class="score-details">
          <div class="detail-item">
            <span class="label">时长</span>
            <span class="value">{{ record.duration }}分钟</span>
          </div>
          <div class="detail-item">
            <span class="label">对话轮次</span>
            <span class="value">{{ record.rounds }}轮</span>
          </div>
        </div>
      </div>

      <!-- 分析卡片 -->
      <div class="analysis-card">
        <h3>AI复盘分析</h3>
        <p v-if="record.reasoning" class="reasoning">{{ record.reasoning }}</p>
        <p v-if="record.status === 'insufficient_data'" class="reasoning">
          本场作答不足，系统按规则标记为“数据不足”，综合分不作为有效评估结论。
        </p>
        
        <div class="strengths">
          <h4>优势</h4>
          <ul>
            <li v-for="(item, index) in record.strengths" :key="index">{{ item }}</li>
          </ul>
        </div>

        <div class="weaknesses">
          <h4>待改进</h4>
          <ul>
            <li v-for="(item, index) in record.weaknesses" :key="index">{{ item }}</li>
          </ul>
        </div>
      </div>

      <div v-if="dimensionItems.length" class="dimension-card">
        <h3>维度得分可视化</h3>
        <DimensionRadarChart :items="dimensionItems" />
        <div class="bar-list">
          <div v-for="item in dimensionItems" :key="item.label" class="bar-item">
            <div class="bar-head">
              <span class="dim-name">{{ item.label }}</span>
              <span class="dim-score">{{ item.score }}/100</span>
            </div>
            <div class="bar-track">
              <div class="bar-fill" :style="{ width: item.score + '%' }"></div>
            </div>
            <div class="dim-desc">{{ item.desc }}</div>
          </div>
        </div>
      </div>

      <!-- 对话回顾 -->
      <div class="conversation-card">
        <h3>对话回顾</h3>

        <div v-if="!normalizedConversation.length" class="empty-conversation">
          暂无对话回顾数据。可在“面试记录”页点击刷新后重试查看。
        </div>
        <div v-for="(item, index) in normalizedConversation" :key="index" class="conversation-item">
          <div class="question">
            <span class="q-label">{{ item.role === 'assistant' ? '面试官' : '候选人' }}:</span>
            {{ item.content }}
          </div>
        </div>
      </div>

      <!-- 操作按钮 -->
      <div class="action-buttons">
        <button class="action-btn primary" @click="retryInterview">
          <i class="fas fa-redo"></i> 再次面试
        </button>
        <button class="action-btn" @click="shareInterview">
          <i class="fas fa-share-alt"></i> 分享面经
        </button>
      </div>
    </div>

    <div v-else class="loading">
      加载中...
    </div>
  </div>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getInterviewRecord } from '@/shared/data.js'
import { fetchInterviewRecords, localDateTimeFromUtcIso } from '@/api/interview.js'
import DimensionRadarChart from './components/DimensionRadarChart.vue'

const route = useRoute()
const router = useRouter()
const record = ref(null)
const weightConfig = {
  text: {
    '岗位匹配度': 30,
    '专业硬实力': 40,
    '逻辑与思维': 30
  },
  video: {
    '岗位匹配度': 20,
    '专业硬实力': 30,
    '逻辑与思维': 20,
    '语言表达力': 15,
    '情感与仪态': 15
  }
}
const dimExplain = {
  '岗位匹配度': '由简历分数与岗位匹配分融合得出，体现回答与岗位目标的一致性。',
  '专业硬实力': '由技术正确性与知识深度融合得出，体现技术实现与深度。',
  '逻辑与思维': '由结构化回答与思维严密性融合得出，体现表达结构与推理质量。',
  '语言表达力': '结合流畅度、语速、口头禅等指标，体现表达质量。',
  '情感与仪态': '结合表情与稳定性等指标，体现视频面试状态。'
}
const normalizedConversation = computed(() => {
  const rows = record.value?.conversation || []
  const list = rows.map((item) => {
    if (item.question || item.answer) {
      return {
        role: 'assistant',
        content: `Q: ${item.question || ''} / A: ${item.answer || ''}`
      }
    }
    return {
      role: item.role || 'assistant',
      content: item.content || ''
    }
  })
  return list.filter((item) => String(item.content || '').trim())
})
const dimensionItems = computed(() => {
  if (!record.value) return []
  const dims = record.value.dimensions || {}
  const type = record.value.type === 'video' ? 'video' : 'text'
  const weights = weightConfig[type]
  return Object.keys(weights).map((name) => {
    const raw = Number(dims[name] ?? 0)
    const score = Number.isFinite(raw) ? Math.max(0, Math.min(100, raw)) : 0
    const shortLabel = name.replace('岗位', '').replace('专业', '')
    return {
      label: `${name}（权重 ${weights[name]}%）`,
      shortLabel,
      score,
      desc: dimExplain[name] || '该维度用于评估本轮面试表现。'
    }
  })
})

onMounted(async () => {
  const id = String(route.params.id || '')
  record.value = getInterviewRecord(id)
  if (!record.value) return
  const hasConversation = Array.isArray(record.value.conversation) && record.value.conversation.length > 0
  if (hasConversation || !record.value.sessionId) return
  try {
    const remote = await fetchInterviewRecords(120)
    const matched = (remote.records || []).find((item) => item.session_id === record.value.sessionId)
    if (!matched) return
    const { date, time } = localDateTimeFromUtcIso(
      matched.created_at,
      record.value.date,
      record.value.time
    )
    const patch = { date, time }
    if (Array.isArray(matched.transcript) && matched.transcript.length > 0) {
      patch.conversation = matched.transcript.map((msg) => ({
        role: msg.role,
        content: msg.content
      }))
    }
    record.value = { ...record.value, ...patch }
  } catch (e) {
    // ignore recover failure
  }
})

// 再次面试
const retryInterview = () => {
  router.push(`/interview?topic=${encodeURIComponent(record.value.topic)}`)
}

// 分享面经
const shareInterview = () => {
  // 跳转到社区发布页面，自动填充内容
  router.push({
    path: '/community',
    query: {
      share: 'interview',
      topic: record.value.topic,
      content: (record.value.conversation || [])
        .map(c => `${c.role === 'assistant' ? '面试官' : '候选人'}: ${c.content || ''}`)
        .join('\n\n')
    }
  })
}
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.interview-detail {
  .detail-header {
    margin-bottom: 24px;

    .back-btn {
      background: transparent;
      border: none;
      color: $text-regular;
      font-size: 14px;
      cursor: pointer;
      padding: 8px 0;

      &:hover {
        color: $primary;
      }

      i {
        margin-right: 4px;
      }
    }
  }

  .detail-content {
    .title-section {
      margin-bottom: 24px;
      padding-bottom: 16px;
      border-bottom: 1px solid $border-light;

      h1 {
        color: $text-primary;
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 8px;
      }

      .meta {
        display: flex;
        gap: 16px;
        align-items: center;

        .type {
          font-size: 13px;
          font-weight: 500;
          padding: 4px 8px;
          border-radius: 4px;

          &.video {
            background: rgba($primary, 0.1);
            color: $primary;
          }

          &.text {
            background: rgba($success, 0.1);
            color: $success;
          }
        }

        .date {
          color: $text-secondary;
          font-size: 13px;
        }
      }
    }

    .score-card {
      background: $bg-gray;
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;

      .overall-score {
        text-align: center;

        .score-value {
          color: $primary;
          font-size: 48px;
          font-weight: 700;
          line-height: 1;
          margin-bottom: 4px;
        }

        .score-label {
          color: $text-secondary;
          font-size: 12px;
          margin-bottom: 8px;
        }

        .stars {
          display: flex;
          gap: 4px;

          .star {
            color: $border-color;
            font-size: 20px;

            &.filled {
              color: #ffc107;
            }
          }
        }
      }

      .score-details {
        display: flex;
        gap: 32px;

        .detail-item {
          text-align: center;

          .label {
            display: block;
            color: $text-secondary;
            font-size: 12px;
            margin-bottom: 4px;
          }

          .value {
            color: $text-primary;
            font-size: 20px;
            font-weight: 600;
          }
        }
      }
    }

    .analysis-card {
      background: $white;
      border: 1px solid $border-light;
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;

      h3 {
        color: $text-primary;
        font-size: 18px;
        font-weight: 600;
        margin-bottom: 20px;
      }

      .strengths, .weaknesses {
        margin-bottom: 16px;

        h4 {
          font-size: 14px;
          margin-bottom: 8px;
        }

        ul {
          list-style: none;
          padding: 0;

          li {
            padding: 8px 12px;
            background: $bg-gray;
            border-radius: 6px;
            margin-bottom: 8px;
            font-size: 14px;
            color: $text-regular;
          }
        }
      }

      .reasoning {
        font-size: 14px;
        color: $text-regular;
        line-height: 1.7;
        margin-bottom: 16px;
      }

      .strengths h4 {
        color: $success;
      }

      .weaknesses h4 {
        color: $warning;
      }
    }

    .dimension-card {
      background: $white;
      border: 1px solid $border-light;
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;

      h3 {
        color: $text-primary;
        font-size: 18px;
        font-weight: 600;
        margin-bottom: 16px;
      }

      .bar-list {
        display: flex;
        flex-direction: column;
        gap: 14px;
      }

      .bar-item {
        .bar-head {
          display: flex;
          justify-content: space-between;
          font-size: 13px;
          color: $text-regular;
          margin-bottom: 6px;
        }

        .bar-track {
          height: 10px;
          border-radius: 8px;
          background: $bg-gray;
          overflow: hidden;
        }

        .bar-fill {
          height: 100%;
          border-radius: 8px;
          background: linear-gradient(90deg, #5a8cff 0%, #30c5ff 100%);
        }

        .dim-desc {
          margin-top: 6px;
          font-size: 12px;
          color: $text-secondary;
          line-height: 1.5;
        }
      }
    }

    .conversation-card {
      background: $white;
      border: 1px solid $border-light;
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;

      h3 {
        color: $text-primary;
        font-size: 18px;
        font-weight: 600;
        margin-bottom: 20px;
      }

      .empty-conversation {
        color: $text-secondary;
        font-size: 14px;
        background: $bg-gray;
        border-radius: 8px;
        padding: 12px;
      }

      .conversation-item {
        margin-bottom: 24px;
        padding-bottom: 24px;
        border-bottom: 1px solid $border-light;

        &:last-child {
          margin-bottom: 0;
          padding-bottom: 0;
          border-bottom: none;
        }

        .question, .answer, .evaluation {
          margin-bottom: 12px;
          font-size: 14px;
          line-height: 1.6;
        }

        .q-label, .a-label, .e-label {
          font-weight: 600;
          margin-right: 8px;
        }

        .q-label {
          color: $primary;
        }

        .e-label {
          color: $text-secondary;
        }

        .evaluation {
          padding: 12px;
          background: $bg-gray;
          border-radius: 8px;

          &.good {
            background: rgba($success, 0.1);
          }
        }
      }
    }

    .action-buttons {
      display: flex;
      gap: 12px;

      .action-btn {
        flex: 1;
        padding: 12px;
        border: 1px solid $border-color;
        border-radius: 8px;
        background: transparent;
        color: $text-regular;
        font-size: 14px;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 8px;

        i {
          font-size: 16px;
        }

        &.primary {
          background: $primary;
          border-color: $primary;
          color: white;

          &:hover {
            background: $primary-dark;
          }
        }

        &:hover:not(.primary) {
          border-color: $primary;
          color: $primary;
        }
      }
    }
  }

  .loading {
    text-align: center;
    padding: 60px 0;
    color: $text-secondary;
  }
}
</style>