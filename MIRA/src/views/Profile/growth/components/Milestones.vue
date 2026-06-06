<template>
  <div class="ms">
    <div class="grid">
      <div class="card" v-for="m in items" :key="m.key" :class="{ achieved: !!m.achieved }">
        <div class="top">
          <div class="badge" :class="{ on: !!m.achieved }">
            {{ m.achieved ? '已点亮' : '未点亮' }}
          </div>
          <div class="icon">
            <span class="material-symbols-outlined">{{ m.achieved ? 'verified' : 'workspace_premium' }}</span>
          </div>
        </div>
        <div class="title">{{ m.title }}</div>
        <div class="desc">{{ m.desc }}</div>
        <div class="meta" v-if="metaText(m)">{{ metaText(m) }}</div>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  items: { type: Array, default: () => [] }
})

const metaText = (m) => {
  const meta = m?.meta || {}
  if (!meta || typeof meta !== 'object') return ''
  if (meta.best_accuracy != null) return `最佳正确率：${meta.best_accuracy}%`
  if (meta.best_score != null) return `最高综合分：${meta.best_score}/100`
  return ''
}
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}

.card {
  border: 1px solid $border-light;
  background: rgba(255, 255, 255, 0.96);
  border-radius: 16px;
  padding: 14px;
  transition: all 0.2s;
  position: relative;

  &:hover {
    border-color: rgba($primary, 0.28);
    box-shadow: 0 14px 28px rgba(16, 65, 129, 0.10);
  }

  &.achieved {
    border-color: rgba($success, 0.25);
  }
}

.top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.badge {
  font-size: 11px;
  font-weight: 900;
  color: $text-secondary;
  background: $bg-gray;
  border: 1px solid $border-light;
  padding: 3px 8px;
  border-radius: 999px;

  &.on {
    color: $success;
    background: rgba(16, 185, 129, 0.10);
    border-color: rgba(16, 185, 129, 0.18);
  }
}

.icon {
  width: 34px;
  height: 34px;
  border-radius: 12px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: rgba(25, 107, 213, 0.10);
  color: $primary;
  border: 1px solid rgba(25, 107, 213, 0.18);
  .material-symbols-outlined { font-size: 18px; }
}

.title {
  margin-top: 10px;
  font-weight: 1000;
  color: $text-primary;
  font-size: 15px;
}
.desc {
  margin-top: 6px;
  color: $text-secondary;
  font-size: 13px;
  line-height: 1.7;
}
.meta {
  margin-top: 10px;
  font-size: 12px;
  color: $primary;
  font-weight: 900;
}

@media (max-width: 980px) {
  .grid { grid-template-columns: 1fr; }
}
</style>

