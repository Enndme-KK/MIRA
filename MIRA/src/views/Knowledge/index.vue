<!-- src/views/Knowledge/index.vue -->
<template>
  <div class="knowledge">
    <NavBar />
    
    <div class="container">
      <SearchBar 
        v-model="searchKeyword" 
        @search="handleSearch"
        @hot-search="handleHotSearch"
      />
      
      <div class="content-section">
        <FilterTabs 
          :tabs="tabs"
          :active-tab="activeTab"
          @tab-change="handleTabChange"
        />

        <div class="result-stats" v-if="searchKeyword">
          找到约 {{ filteredItems.length }} 条结果
        </div>

        <div class="article-list">
          <ArticleCard 
            v-for="item in paginatedItems" 
            :key="item.id"
            :article="item"
          />
        </div>

        <!-- 分页控件 -->
        <div class="pagination" v-if="totalPages > 1">
          <button 
            class="pagination-btn" 
            :disabled="currentPage === 1"
            @click="changePage(currentPage - 1)"
          >
            <i class="fas fa-chevron-left"></i> 上一页
          </button>
          
          <div class="pagination-pages">
            <button 
              v-for="page in displayedPages" 
              :key="page"
              class="pagination-page" 
              :class="{ active: currentPage === page }"
              @click="changePage(page)"
            >
              {{ page }}
            </button>
          </div>
          
          <button 
            class="pagination-btn" 
            :disabled="currentPage === totalPages"
            @click="changePage(currentPage + 1)"
          >
            下一页 <i class="fas fa-chevron-right"></i>
          </button>
        </div>
      </div>
    </div>

    <!-- 回到顶部按钮 -->
    <BackToTop />

    <FooterSection />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import NavBar from '@/views/Home/components/NavBar.vue'
import FooterSection from '@/views/Home/components/FooterSection.vue'
import BackToTop from './components/BackToTop.vue'
import SearchBar from './components/SearchBar.vue'
import FilterTabs from './components/FilterTabs.vue'
import ArticleCard from './components/ArticleCard.vue'
import { fetchKnowledgeArticles } from '@/api/content.js'
import { loadPushPrefs } from '@/shared/data.js'

const searchKeyword = ref('')
const activeTab = ref('全部')
const currentPage = ref(1)
const pageSize = 6

const tabs = ['全部', '面经', '八股文', '算法题', 'JavaScript', 'Vue', 'React', '网络']
const allItems = ref([])

const prefs = ref(loadPushPrefs())

const INTEREST_KEYWORDS = {
  java: ['Java', 'JVM', '并发', 'Spring', 'MySQL', 'Redis'],
  go: ['Go', 'Golang', 'GMP', '协程', 'channel'],
  python: ['Python', 'Django', 'Flask', '爬虫'],
  frontend: ['前端', 'JavaScript', 'TypeScript', 'Vue', 'React', '浏览器', 'CSS'],
  backend: ['后端', '架构', '高并发', '高可用', '中间件', '微服务', '消息队列'],
  db: ['MySQL', 'Redis', '索引', '事务', 'SQL'],
  distributed: ['分布式', '一致性', 'MQ', '微服务', 'RPC', 'CAP'],
  ml: ['机器学习', '深度学习', '模型', '训练', '特征', '算法']
}

const preferenceScore = (item, interests) => {
  if (!item || !Array.isArray(interests) || interests.length === 0) return 0
  const hay = [
    item.category,
    item.title,
    item.summary,
    ...(Array.isArray(item.tags) ? item.tags : [])
  ]
    .filter(Boolean)
    .join(' ')
    .toLowerCase()

  let score = 0
  for (const k of interests) {
    const kws = INTEREST_KEYWORDS[k] || []
    for (const w of kws) {
      if (!w) continue
      if (hay.includes(String(w).toLowerCase())) score += 1
    }
  }
  return score
}

const filteredItems = computed(() => {
  let items = allItems.value

  if (activeTab.value !== '全部') {
    items = items.filter(item => item.category === activeTab.value)
  }

  if (searchKeyword.value.trim()) {
    const keyword = searchKeyword.value.toLowerCase()
    items = items.filter(item =>
      (item.title || '').toLowerCase().includes(keyword) ||
      (item.summary || '').toLowerCase().includes(keyword) ||
      (item.tags || []).some(tag => String(tag).toLowerCase().includes(keyword))
    )
  }

  // 最小可用：未搜索 + 全部 tab 时，按偏好做“推荐排序”（不影响分页/筛选）
  if (activeTab.value === '全部' && !searchKeyword.value.trim()) {
    const interests = prefs.value?.interests || []
    if (Array.isArray(interests) && interests.length) {
      items = [...items].sort((a, b) => preferenceScore(b, interests) - preferenceScore(a, interests))
    }
  }

  return items
})

const totalPages = computed(() => Math.ceil(filteredItems.value.length / pageSize))

const paginatedItems = computed(() => {
  const start = (currentPage.value - 1) * pageSize
  const end = start + pageSize
  return filteredItems.value.slice(start, end)
})

const displayedPages = computed(() => {
  const pages = []
  let start = Math.max(1, currentPage.value - 2)
  let end = Math.min(totalPages.value, start + 4)

  if (end - start < 4) {
    start = Math.max(1, end - 4)
  }

  for (let i = start; i <= end; i++) {
    pages.push(i)
  }
  return pages
})

const loadArticles = async () => {
  const res = await fetchKnowledgeArticles()
  allItems.value = res.items || []
  // 进入页面时刷新一次偏好（用户可能在设置中改过）
  prefs.value = loadPushPrefs()
}

onMounted(async () => {
  await loadArticles()
})

const changePage = (page) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }
}

const handleSearch = () => {
  currentPage.value = 1
}

const handleHotSearch = (keyword) => {
  searchKeyword.value = keyword
  currentPage.value = 1
}

const handleTabChange = (tab) => {
  activeTab.value = tab
  currentPage.value = 1
}
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.knowledge {
  background: $bg-body;
  min-height: 100vh;
  position: relative;
}

.container {
  width: $container-width;
  margin: 0 auto;
  padding: 30px 0;
}

.content-section {
  margin-top: 30px;
}

.result-stats {
  color: $text-secondary;
  font-size: 14px;
  margin: 20px 0;
}

.article-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
  margin-bottom: 40px;
}

// 分页样式（与社区一致）
.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 20px;
  margin-top: 40px;
  padding: 20px 0;
}

.pagination-btn {
  padding: 8px 16px;
  background: white;
  border: 1px solid $border-light;
  border-radius: 6px;
  color: $text-regular;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: all 0.3s;
  
  &:hover:not(:disabled) {
    border-color: $primary;
    color: $primary;
  }
  
  &:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }
  
  i {
    font-size: 12px;
  }
}

.pagination-pages {
  display: flex;
  gap: 8px;
}

.pagination-page {
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: white;
  border: 1px solid $border-light;
  border-radius: 6px;
  color: $text-regular;
  cursor: pointer;
  transition: all 0.3s;
  
  &:hover {
    border-color: $primary;
    color: $primary;
  }
  
  &.active {
    background: $primary;
    border-color: $primary;
    color: white;
  }
}

// 手机适配
@media (max-width: 768px) {
  .container {
    width: 100%;
    padding: 0 20px;
  }

  .pagination {
    gap: 10px;
  }

  .pagination-page {
    width: 32px;
    height: 32px;
    font-size: 14px;
  }
}
</style>