<template>
  <div class="practice-page">
    <NavBar />
    <main class="main">
      <section class="hero">
        <div class="hero-inner">
          <h1 class="hero-title">岗位专项练习</h1>
          <p class="hero-subtitle">选择岗位方向，开始模拟答题（判分 + 解析 + 记录）</p>
        </div>
      </section>

      <section class="content">
        <div class="toolbar">
          <div class="search">
            <span class="icon material-symbols-outlined">search</span>
            <input
              v-model="keyword"
              class="search-input"
              type="text"
              placeholder="搜索知识点、框架或岗位..."
            />
          </div>
          <div class="filters">
            <button
              v-for="c in chips"
              :key="c.key"
              class="chip"
              :class="{ 'chip--active': activeChip === c.key }"
              type="button"
              @click="activeChip = c.key"
            >
              {{ c.label }}
            </button>
          </div>
        </div>

        <div class="job-grid" v-if="filteredCards.length">
          <button
            class="job-card"
            v-for="t in filteredCards"
            :key="t.key"
            type="button"
            @click="start(t)"
          >
            <div class="job-icon" aria-hidden="true">
              <img v-if="t.icon" :src="t.icon" :alt="t.displayName" />
              <span v-else class="fallback material-symbols-outlined">extension</span>
            </div>

            <div class="job-body">
              <div class="job-name">{{ t.displayName }}</div>
              <div class="job-desc">
                {{ t.desc }}
              </div>

              <div class="job-tags" v-if="(t.children || []).length">
                <span class="tag" v-for="c in (t.children || []).slice(0, 4)" :key="c">{{ c }}</span>
              </div>
            </div>

            <div class="job-cta">
              <span class="cta">开始练习</span>
            </div>
          </button>
        </div>

        <div v-else class="empty">{{ emptyText }}</div>
      </section>
    </main>
    <FooterSection />
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import NavBar from '@/views/Home/components/NavBar.vue'
import FooterSection from '@/views/Home/components/FooterSection.vue'
import { fetchPracticeJobs, createPracticeSession } from '@/api/practice.js'

const router = useRouter()
const jobs = ref([])
const keyword = ref('')
const activeChip = ref('all')

onMounted(async () => {
  const r = await fetchPracticeJobs()
  jobs.value = r.jobs || []
})

const TOPICS = [
  {
    key: 'java',
    displayName: 'Java',
    match: /(java)/i,
    icon: '/img/IT类-java.png',
    desc: '集合/并发、JVM、泛型与常用设计模式，面试高频点专项突破。'
  },
  {
    key: 'spring',
    displayName: 'Spring Boot',
    match: /spring/i,
    icon: '/img/SPRING_BOOT.png',
    desc: 'IoC/AOP、自动装配、Spring MVC、事务与常见踩坑场景。'
  },
  {
    key: 'mysql',
    displayName: 'MySQL',
    match: /mysql/i,
    icon: '/img/MYSQL-copy.png',
    desc: '索引与执行计划、事务隔离、锁/死锁、慢查询与性能优化。'
  },
  {
    key: 'redis',
    displayName: 'Redis',
    match: /redis/i,
    icon: '/img/Redis缓存数据库-copy.png',
    desc: '缓存三大问题、持久化、哨兵/集群、分布式锁与限流。'
  },
  {
    key: 'os',
    displayName: '操作系统',
    match: /(操作系统|os|linux)/i,
    icon: '/img/操作系统.png',
    desc: '进程/线程、内存管理、IO/文件系统、死锁与 Linux 基础。'
  },
  {
    key: 'algo',
    displayName: '算法',
    match: /(算法|数据结构)/,
    icon: '/img/算法.png',
    desc: 'DP、二分/双指针、树/图、贪心与手撕题专项训练。'
  },
  {
    key: 'system-design',
    displayName: '系统设计',
    match: /(系统设计|架构)/,
    icon: '/img/系统设计.png',
    desc: '高并发/高可用、限流熔断、缓存策略、消息队列与一致性。'
  },
  {
    key: 'network',
    displayName: '计算机网络',
    match: /(网络|计算机网络)/,
    icon: '/img/网络计算机.png',
    desc: 'TCP/UDP、HTTP/HTTPS、DNS、TLS 握手与常见网络排障。'
  },
  {
    key: 'python',
    displayName: 'Python',
    match: /(python)/i,
    icon: '/img/Python.png',
    desc: '基础语法、迭代器/生成器、装饰器、并发与工程化实践。'
  },
  {
    key: 'go',
    displayName: 'Go',
    match: /\bgo\b/i,
    icon: '/img/Go语言官方文档.png',
    desc: 'GMP 调度、并发原语、内存/GC、工程化与常见面试题。'
  }
]

const topicCards = computed(() => {
  const list = jobs.value || []
  return TOPICS.map((t) => {
    const job = list.find((j) => t.match.test(String(j?.name || '')))
    return {
      ...t,
      jobName: job?.name || t.displayName,
      children: job?.children || []
    }
  })
})

const chips = computed(() => [
  { key: 'all', label: '全部' },
  ...TOPICS.map((t) => ({ key: t.key, label: t.displayName }))
])

const filteredCards = computed(() => {
  const k = String(keyword.value || '').trim().toLowerCase()
  let list = topicCards.value || []

  if (activeChip.value && activeChip.value !== 'all') {
    list = list.filter((t) => t.key === activeChip.value)
  }
  if (!k) return list

  return list.filter((t) => {
    const hay = [
      t.displayName,
      t.jobName,
      t.desc,
      ...(t.children || [])
    ]
      .filter(Boolean)
      .join(' ')
      .toLowerCase()
    return hay.includes(k)
  })
})

const emptyText = computed(() => {
  if (!jobs.value?.length) return '加载岗位中...'
  if ((topicCards.value || []).length && !(filteredCards.value || []).length) return '没有匹配的方向，换个关键词试试'
  return '暂无可用岗位'
})

const start = async (topic) => {
  const jobName = String(topic?.jobName || topic?.displayName || '')
  const r = await createPracticeSession({ job_name: jobName, count: 5 })
  router.push(`/practice/session/${r.session_id}`)
}
</script>

<style scoped lang="scss">
@import '@/styles/var.scss';

.practice-page {
  min-height: 100vh;
  background: $bg-body;
  display: flex;
  flex-direction: column;
}

.main { flex: 1; }

.hero {
  background: #f6f8fc;
  padding: 42px 0 72px;
  border-bottom: 1px solid rgba(17, 24, 39, 0.06);
}
.hero-inner {
  width: $container-width;
  margin: 0 auto;
  text-align: center;
  color: $text-primary;
}
.hero-title {
  font-size: 40px;
  font-weight: 900;
  letter-spacing: -0.02em;
  margin: 0 0 10px;
  color: $primary;
}
.hero-subtitle {
  margin: 0;
  font-size: 16px;
  font-weight: 400;
  color: $text-regular;
}

.content {
  width: $container-width;
  margin: -48px auto 56px;
}

.toolbar {
  background: rgba(255, 255, 255, 0.92);
  border: 1px solid rgba(16, 65, 129, 0.08);
  border-radius: 16px;
  padding: 16px;
  box-shadow: 0 16px 40px rgba(17, 24, 39, 0.06);
  backdrop-filter: blur(10px);
  display: flex;
  gap: 12px;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
}

.search {
  position: relative;
  flex: 1;
  min-width: 260px;
  max-width: 420px;
}
.icon {
  position: absolute;
  left: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: rgba(75, 85, 99, 0.8);
  font-size: 20px;
}
.search-input {
  width: 100%;
  height: 40px;
  border-radius: 12px;
  border: 1px solid rgba(17, 24, 39, 0.08);
  background: $gray-100;
  padding: 0 14px 0 44px;
  font-size: 14px;
  outline: none;
  transition: all 0.2s ease;
  &:focus {
    border-color: rgba(16, 65, 129, 0.55);
    box-shadow: 0 0 0 4px rgba(16, 65, 129, 0.08);
    background: white;
  }
}

.filters {
  display: flex;
  gap: 8px;
  overflow-x: auto;
  padding-bottom: 2px;
}
.chip {
  border: 1px solid rgba(17, 24, 39, 0.08);
  background: $gray-100;
  color: $text-regular;
  font-size: 12px;
  font-weight: 600;
  padding: 8px 12px;
  border-radius: 999px;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.18s ease;
  &:hover {
    background: #eef4ff;
    border-color: rgba(16, 65, 129, 0.2);
    color: $primary;
  }
}
.chip--active {
  background: $primary;
  border-color: $primary;
  color: white;
}

.job-grid {
  margin-top: 18px;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 14px;
}

.job-card {
  text-align: left;
  border: 1px solid rgba(17, 24, 39, 0.08);
  background: rgba(255, 255, 255, 0.9);
  border-radius: 18px;
  padding: 18px;
  cursor: pointer;
  display: grid;
  grid-template-columns: 56px 1fr;
  grid-template-rows: auto auto;
  gap: 14px 14px;
  position: relative;
  transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease, background 0.18s ease;
  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 18px 40px rgba(16, 65, 129, 0.12);
    border-color: rgba(16, 65, 129, 0.22);
    background: rgba(255, 255, 255, 1);
  }
}

.job-icon {
  width: 56px;
  height: 56px;
  border-radius: 14px;
  background: #f2f6ff;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  border: 1px solid rgba(16, 65, 129, 0.08);
  img {
    width: 34px;
    height: 34px;
    object-fit: contain;
  }
  .fallback { color: $primary; font-size: 26px; }
}

.job-body { grid-column: 2 / 3; }
.job-name {
  font-weight: 900;
  font-size: 18px;
  letter-spacing: -0.01em;
  color: $text-primary;
  margin-bottom: 8px;
}
.job-desc {
  color: $text-regular;
  font-size: 13px;
  line-height: 1.5;
  margin-bottom: 12px;
}
.job-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.tag {
  background: $gray-100;
  border: 1px solid rgba(17, 24, 39, 0.06);
  color: $text-secondary;
  border-radius: 999px;
  padding: 4px 10px;
  font-size: 12px;
}

.job-cta {
  position: absolute;
  inset: auto 14px 14px auto;
  pointer-events: none;
  .cta {
    background: linear-gradient(180deg, rgba(16, 65, 129, 1) 0%, rgba(12, 45, 92, 1) 100%);
    color: white;
    font-size: 12px;
    font-weight: 800;
    padding: 8px 12px;
    border-radius: 12px;
    box-shadow: 0 14px 28px rgba(16, 65, 129, 0.18);
  }
}

.empty {
  padding: 56px 0;
  color: $text-secondary;
  text-align: center;
}

@media (max-width: 1100px) {
  .job-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
}
@media (max-width: 860px) {
  .hero-title { font-size: 34px; }
  .job-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 520px) {
  .job-grid { grid-template-columns: 1fr; }
  .job-card { grid-template-columns: 52px 1fr; }
  .job-icon { width: 52px; height: 52px; border-radius: 14px; }
}
</style>
