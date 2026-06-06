<template>
  <div class="profile-training">
    <div class="header">
      <div>
        <h2>专项训练</h2>
        <p class="sub">这里展示真实的专项训练记录与练习报告（刷题页面已不再显示）。</p>
      </div>
    </div>

    <div class="card" v-if="loading">加载中...</div>
    <div class="card" v-else-if="error">{{ error }}</div>
    <div class="card" v-else>
      <div class="empty" v-if="items.length === 0">暂无专项训练记录</div>
      <div class="list" v-else>
        <button class="item" v-for="it in items" :key="it.id" type="button" @click="goDetail(it.id)">
          <div class="left">
            <div class="title">{{ it.job_name }}</div>
            <div class="meta">
              <span>正确率 {{ it.accuracy }}%</span>
              <span class="dot">·</span>
              <span>{{ it.correct }}/{{ it.answered || it.total_questions }} 题</span>
              <span class="dot">·</span>
              <span>{{ fmtTime(it.completed_at || it.created_at) }}</span>
            </div>
          </div>
          <div class="right">
            <span class="status" :class="{ done: it.status === 'completed' }">{{ it.status === 'completed' ? '已完成' : '进行中' }}</span>
            <button
              class="icon-btn danger"
              type="button"
              title="删除记录"
              @click.stop="onDelete(it)"
              :disabled="deletingId === it.id"
            >
              <span class="material-symbols-outlined">{{ deletingId === it.id ? 'hourglass_top' : 'delete' }}</span>
            </button>
            <span class="material-symbols-outlined">chevron_right</span>
          </div>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { fetchTrainingSessions, deleteTrainingSession } from '@/api/training.js'

const router = useRouter()
const items = ref([])
const loading = ref(false)
const error = ref('')
const deletingId = ref(null)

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

const goDetail = (id) => router.push(`/profile/training/${encodeURIComponent(id)}`)

const onDelete = async (it) => {
  const id = it?.id
  if (!id) return
  const ok = window.confirm(`确定要删除这条专项训练记录吗？\n\n${it.job_name || ''} · ${fmtTime(it.completed_at || it.created_at)}\n\n删除后不可恢复。`)
  if (!ok) return

  deletingId.value = id
  try {
    await deleteTrainingSession(id)
    items.value = items.value.filter(x => x.id !== id)
  } catch (e) {
    alert(e?.message || '删除失败')
  } finally {
    deletingId.value = null
  }
}

const load = async () => {
  loading.value = true
  error.value = ''
  try {
    const data = await fetchTrainingSessions({ page: 1, page_size: 50 })
    items.value = Array.isArray(data.items) ? data.items : []
  } catch (e) {
    error.value = e?.message || '加载失败'
  } finally {
    loading.value = false
  }
}

onMounted(load)
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.profile-training {
  width: 100%;
}
.header {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 14px;
  h2 {
    margin: 0;
    font-size: 20px;
    font-weight: 800;
    color: $text-primary;
  }
  .sub {
    margin: 6px 0 0;
    color: $text-secondary;
    font-size: 13px;
  }
}
.card {
  background: $white;
  border: 1px solid $border-light;
  border-radius: 12px;
  padding: 14px;
}
.empty {
  color: $text-secondary;
  text-align: center;
  padding: 30px 0;
}
.list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.item {
  width: 100%;
  text-align: left;
  border: 1px solid $border-light;
  border-radius: 12px;
  padding: 12px;
  background: rgba(255, 255, 255, 0.96);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  cursor: pointer;
  transition: all 0.2s;
  &:hover {
    border-color: rgba($primary, 0.35);
    box-shadow: 0 10px 24px rgba(16, 65, 129, 0.08);
  }
}
.title {
  font-weight: 800;
  color: $text-primary;
  margin-bottom: 6px;
}
.meta {
  color: $text-secondary;
  font-size: 12px;
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 6px;
}
.dot {
  opacity: 0.6;
}
.right {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: $text-secondary;
}
.icon-btn {
  width: 34px;
  height: 34px;
  border-radius: 10px;
  border: 1px solid $border-light;
  background: rgba(243, 244, 246, 0.7);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.15s ease;
  .material-symbols-outlined { font-size: 18px; }
  &:hover:enabled {
    background: rgba(238, 244, 255, 0.9);
    border-color: rgba($primary, 0.20);
    color: $primary;
  }
  &:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
  &.danger:hover:enabled {
    background: rgba(239, 68, 68, 0.08);
    border-color: rgba(239, 68, 68, 0.25);
    color: $danger;
  }
}
.status {
  font-size: 12px;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 999px;
  background: $bg-gray;
  &.done {
    background: rgba($success, 0.12);
    color: $success;
  }
}
</style>

