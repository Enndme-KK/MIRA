<template>
  <div class="onboarding-page">
    <NavBar />

    <main class="main">
      <div class="container">
        <header class="header">
          <h1 class="title">定制您的面试之路</h1>
          <p class="subtitle">选择您感兴趣的技术领域或目标岗位，我们将为您精准推送相关面试题和文章。</p>
        </header>

        <section class="section">
          <div class="section-head">
            <span class="line"></span>
            <h2 class="section-title">感兴趣的技术领域</h2>
            <span class="line"></span>
          </div>

          <div class="grid grid--4">
            <button
              v-for="it in interests"
              :key="it.key"
              class="pick-card"
              type="button"
              :class="{ active: selectedInterests.includes(it.key) }"
              @click="toggleInterest(it.key)"
            >
              <div class="card-top">
                <span class="icon" aria-hidden="true">
                  <img v-if="it.img" class="icon-img" :src="it.img" :alt="it.label" />
                  <span v-else class="material-symbols-outlined">{{ it.icon }}</span>
                </span>
                <span class="check material-symbols-outlined" aria-hidden="true">check_circle</span>
              </div>
              <div class="card-name">{{ it.label }}</div>
              <div class="card-desc">{{ it.desc }}</div>
            </button>
          </div>
        </section>

        <section class="section">
          <div class="section-head">
            <span class="line"></span>
            <h2 class="section-title">目标岗位</h2>
            <span class="line"></span>
          </div>

          <div class="grid grid--3">
            <button
              v-for="jr in jobRoles"
              :key="jr.key"
              class="role-card"
              type="button"
              :class="{ active: selectedRole === jr.key }"
              @click="selectedRole = jr.key"
            >
              <span class="material-symbols-outlined role-icon">{{ jr.icon }}</span>
              <span class="role-name">{{ jr.label }}</span>
              <span class="role-radio" aria-hidden="true">
                <span class="dot" :class="{ on: selectedRole === jr.key }"></span>
              </span>
            </button>
          </div>
        </section>

        <div class="cta">
          <button class="primary" type="button" @click="save" :disabled="saving">
            {{ saving ? '保存中...' : '开启我的个性化推送' }}
          </button>
          <p class="hint">您可以随时在设置中更改这些偏好</p>
        </div>
      </div>
    </main>

    <FooterSection />
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import NavBar from '@/views/Home/components/NavBar.vue'
import FooterSection from '@/views/Home/components/FooterSection.vue'
import { getCurrentUserId, setUserOnboarded } from '@/shared/data.js'

const router = useRouter()
const saving = ref(false)

const interests = [
  { key: 'java', label: 'Java', icon: 'terminal', img: '/img/IT类-java.png', desc: '集合 / 并发 / JVM / 工程实践' },
  { key: 'go', label: 'Go', icon: 'code', img: '/img/Go语言官方文档.png', desc: '并发模型 / 性能 / 工程化' },
  { key: 'python', label: 'Python', icon: 'api', img: '/img/Python.png', desc: '脚本 / Web / 数据处理' },
  { key: 'frontend', label: '前端开发', icon: 'web', img: '/img/网络计算机.png', desc: 'Vue / React / 工程化' },
  { key: 'backend', label: '后端架构', icon: 'layers', img: '/img/系统设计.png', desc: '高可用 / 中间件 / 调优' },
  { key: 'db', label: '数据库', icon: 'database', img: '/img/MYSQL-copy.png', desc: 'MySQL / Redis / 索引优化' },
  { key: 'distributed', label: '分布式系统', icon: 'hub', img: '/img/Redis缓存数据库-copy.png', desc: '一致性 / MQ / 微服务治理' },
  { key: 'ml', label: '机器学习', icon: 'psychology', img: '/img/算法.png', desc: '基础算法 / 应用入门' }
]

const jobRoles = [
  { key: 'java-dev', label: 'Java 开发工程师', icon: 'engineering' },
  { key: 'arch', label: '高级架构师', icon: 'account_tree' },
  { key: 'algo', label: '算法工程师', icon: 'auto_awesome' },
  { key: 'fe', label: '前端专家', icon: 'brush' },
  { key: 'pm', label: '产品经理（技术向）', icon: 'strategy' }
]

const selectedInterests = ref(['go', 'frontend'])
const selectedRole = ref('arch')

const storageKey = computed(() => `mira_push_prefs_${getCurrentUserId() || 'guest'}`)

const toggleInterest = (k) => {
  const idx = selectedInterests.value.indexOf(k)
  if (idx >= 0) selectedInterests.value.splice(idx, 1)
  else selectedInterests.value.push(k)
}

const save = async () => {
  saving.value = true
  try {
    localStorage.setItem(
      storageKey.value,
      JSON.stringify({
        interests: selectedInterests.value,
        role: selectedRole.value,
        updated_at: Date.now()
      })
    )
    setUserOnboarded(true)
    router.push('/')
  } finally {
    saving.value = false
  }
}
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.onboarding-page {
  min-height: 100vh;
  background: $bg-body;
  display: flex;
  flex-direction: column;
}

.main { flex: 1; }
.container {
  width: $container-width;
  margin: 0 auto;
  padding: 28px 0 36px;
}

.header {
  text-align: center;
  margin: 6px 0 22px;
}
.title {
  margin: 0 0 10px;
  font-size: 36px;
  font-weight: 900;
  letter-spacing: -0.02em;
  color: $text-primary;
}
.subtitle {
  margin: 0 auto;
  max-width: 760px;
  color: $text-regular;
  font-size: 16px;
  line-height: 1.7;
}

.section { margin-top: 18px; }
.section-head {
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 22px 0 16px;
}
.line {
  height: 1px;
  background: rgba(17, 24, 39, 0.10);
  flex: 1;
}
.section-title {
  margin: 0;
  font-size: 18px;
  letter-spacing: 0.04em;
  text-transform: none;
  color: $primary;
  font-weight: 900;
  white-space: nowrap;
}

.grid {
  display: grid;
  gap: 12px;
}
.grid--4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
.grid--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }

.pick-card {
  border: 1px solid rgba(17, 24, 39, 0.10);
  border-radius: 16px;
  background: rgba(255, 255, 255, 0.96);
  padding: 14px;
  text-align: left;
  cursor: pointer;
  transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease, background 0.14s ease;
  &:hover {
    transform: translateY(-1px);
    border-color: rgba(16, 65, 129, 0.22);
    box-shadow: 0 18px 40px rgba(16, 65, 129, 0.10);
    background: white;
  }
}
.card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}
.icon {
  width: 32px;
  height: 32px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: $primary;
}
.icon-img {
  width: 28px;
  height: 28px;
  object-fit: contain;
}
.check {
  font-size: 22px;
  opacity: 0.14;
  color: $primary;
}
.card-name { font-size: 16px; font-weight: 900; color: $text-primary; margin-bottom: 6px; }
.card-desc { font-size: 12px; color: $text-regular; line-height: 1.5; }
.pick-card.active {
  border-color: rgba(16, 65, 129, 0.55);
  background: rgba(16, 65, 129, 0.06);
  .check { opacity: 0.95; }
}

.role-card {
  border: 1px solid rgba(17, 24, 39, 0.10);
  border-radius: 16px;
  background: rgba(255, 255, 255, 0.96);
  padding: 14px 14px;
  text-align: left;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 10px;
  transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease, background 0.14s ease;
  &:hover {
    transform: translateY(-1px);
    border-color: rgba(16, 65, 129, 0.22);
    box-shadow: 0 18px 40px rgba(16, 65, 129, 0.10);
    background: white;
  }
}
.role-icon { font-size: 22px; color: $primary; }
.role-name { font-weight: 800; color: $text-primary; }
.role-radio { margin-left: auto; }
.dot {
  width: 14px;
  height: 14px;
  border-radius: 999px;
  border: 2px solid rgba(16, 65, 129, 0.35);
  display: inline-block;
  position: relative;
}
.dot.on {
  border-color: $primary;
  &::after {
    content: '';
    position: absolute;
    inset: 3px;
    border-radius: 999px;
    background: $primary;
  }
}
.role-card.active {
  border-color: rgba(16, 65, 129, 0.55);
  background: rgba(16, 65, 129, 0.06);
}

.cta {
  margin-top: 22px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
}
.primary {
  height: 46px;
  padding: 0 26px;
  border-radius: 14px;
  border: none;
  background: linear-gradient(180deg, rgba(16, 65, 129, 1) 0%, rgba(12, 45, 92, 1) 100%);
  color: white;
  font-weight: 900;
  cursor: pointer;
  box-shadow: 0 18px 40px rgba(16, 65, 129, 0.18);
  transition: transform 0.12s ease, opacity 0.12s ease;
  &:hover:not(:disabled) { opacity: 0.95; }
  &:active:not(:disabled) { transform: scale(0.98); }
  &:disabled { opacity: 0.55; cursor: not-allowed; box-shadow: none; }
}
.hint {
  margin: 0;
  font-size: 12px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: rgba(75, 85, 99, 0.62);
  font-weight: 700;
  text-align: center;
}

@media (max-width: 1040px) {
  .grid--4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .grid--3 { grid-template-columns: 1fr; }
}
</style>

