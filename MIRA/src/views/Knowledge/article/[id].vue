<template>
  <div class="article-detail">
    <NavBar />
    
    <div class="container">
      <div class="article-content" v-if="article">
        <!-- 头部：左右布局 - 标题在左，作者信息在右 -->
        <div class="article-header">
          <!-- 左侧：标题区域 -->
          <div class="title-section">
            <h1 class="title">{{ article.title }}</h1>
            
            <!-- 标签 -->
            <div class="tags">
              <span v-for="tag in article.tags" :key="tag" class="tag">{{ tag }}</span>
            </div>
          </div>
          
          <!-- 右侧：作者信息（与左侧标签对齐） -->
          <div class="author-section">
            <div class="author-info">
              <span class="author">{{ article.author }}</span>
              <span class="date">{{ article.date }}</span>
            </div>
          </div>
        </div>

        <!-- 文章内容 -->
        <div class="content markdown-body" v-html="renderedContent"></div>

        <!-- 操作按钮区域 - 点赞和收藏放在一起 -->
        <div class="action-section">
          <!-- 点赞按钮 -->
          <button class="action-btn like-btn" @click="handleLike" :class="{ liked: hasLiked }">
            <img 
              :src="hasLiked ? likeFilledIcon : likeIcon" 
              alt="点赞" 
              class="btn-icon"
            >
            {{ article.likes }}
          </button>

          <!-- 收藏按钮 -->
          <button class="action-btn favorite-btn" @click="handleFavorite" :class="{ favorited: isFavorited }">
            <img 
              :src="isFavorited ? starFilledIcon : starIcon" 
              alt="收藏" 
              class="btn-icon"
            >
            {{ isFavorited ? '已收藏' : '收藏' }}
          </button>
        </div>

        <!-- 评论区 -->
        <div class="comments-section">
          <h3>全部回复 ({{ article.comments || comments.length }})</h3>
          
          <div class="comments-list">
            <div v-for="comment in comments" :key="comment.id" class="comment-item">
              <div class="comment-avatar">
                <img :src="comment.avatar" alt="">
              </div>
              <div class="comment-content">
                <div class="comment-header">
                  <span class="comment-author">{{ comment.author }}</span>
                  <span class="comment-time">{{ comment.time }}</span>
                </div>
                <p class="comment-text">{{ comment.content }}</p>
              </div>
            </div>
          </div>

          <!-- 评论框容器 - 左边输入框，右边按钮（自动增高） -->
          <div class="reply-container">
            <!-- 左侧：评论输入框（自动增高） -->
            <div class="reply-input-wrapper" :style="{ height: textareaHeight + 'px' }">
              <textarea 
                v-model="newComment" 
                placeholder="写下你的评论..."
                class="reply-textarea"
                ref="textareaRef"
                @input="autoResize"
              ></textarea>
            </div>
            
            <!-- 右侧：发表评论按钮（固定高度） -->
            <div class="reply-button-wrapper">
              <button class="reply-submit-btn" @click="submitComment" :disabled="!canSubmit">
                发表评论
              </button>
            </div>
          </div>
        </div>
      </div>

      <div v-else-if="articleLoaded && !article" class="loading">
        未找到该文章，可能已被删除或链接有误。
      </div>
      <div v-else class="loading">
        加载中...
      </div>
    </div>

    <FooterSection />
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import NavBar from '@/views/Home/components/NavBar.vue'
import FooterSection from '@/views/Home/components/FooterSection.vue'
import {
  currentUser,
  hasStoredAuthUser
} from '@/shared/data.js'
import { fetchKnowledgeArticleDetail } from '@/api/content.js'
import { addFavorite, favoriteExists, removeFavorite } from '@/api/favorites.js'
import { renderMarkdownToHtml } from '@/utils/markdown.js'

// 图标路径
const likeIcon = '/src/assets/images/like-article.png'
const likeFilledIcon = '/src/assets/images/like-article2.png'
const starIcon = '/src/assets/images/star.png'
const starFilledIcon = '/src/assets/images/star-w.png'

const route = useRoute()
const router = useRouter()
const article = ref(null)
const articleLoaded = ref(false)
const newComment = ref('')
const comments = ref([])

// 自动增高相关
const textareaRef = ref(null)
const textareaHeight = ref(42)

const isLogin = computed(() => hasStoredAuthUser())

// 当前用户信息
const currentUserInfo = computed(() => currentUser.value)

// 点赞状态
const hasLiked = ref(false)

// 收藏状态
const isFavorited = ref(false)

// 检查登录（通用方法）
const checkLogin = () => {
  if (!isLogin.value) {
    router.push('/login')
    return false
  }
  return true
}

// 根据路由 id 拉取题库文章详情
async function loadArticleById(id) {
  const raw = String(id ?? route.params?.id ?? '').trim()
  if (!raw) return null
  try {
    const data = await fetchKnowledgeArticleDetail(raw)
    if (typeof data.content !== 'string') data.content = data.summary || ''
    return data
  } catch (_) {
    return null
  }
}

const renderedContent = computed(() => {
  if (!article.value) return ''
  return renderMarkdownToHtml(article.value.content, { removeImages: true })
})

async function applyArticle() {
  articleLoaded.value = true
  const id = route.params?.id
  article.value = await loadArticleById(id)
  comments.value = []
  if (!article.value) return
  if (currentUserInfo.value) {
    try {
      const r = await favoriteExists('article', article.value.id)
      isFavorited.value = !!r.favorited
    } catch (_) {
      isFavorited.value = false
    }
  }
}

onMounted(async () => { await applyArticle() })
watch(() => route.params?.id, async () => { articleLoaded.value = false; await applyArticle() })

// 自动调整高度的函数
const autoResize = () => {
  const textarea = textareaRef.value
  if (textarea) {
    textarea.style.height = 'auto'
    const newHeight = Math.max(42, textarea.scrollHeight)
    textareaHeight.value = newHeight
  }
}

// 处理点赞（需要登录）
const handleLike = () => {
  if (!checkLogin()) return
  
  if (!hasLiked.value) {
    hasLiked.value = true
    article.value.likes++
  }
}

// 处理收藏（需要登录）
const handleFavorite = () => {
  if (!checkLogin()) return
  
  if (!currentUserInfo.value) return
  
  const run = async () => {
    if (isFavorited.value) {
      await removeFavorite('article', article.value.id)
      isFavorited.value = false
    } else {
      await addFavorite('article', article.value.id)
      isFavorited.value = true
    }
  }
  run().catch(() => {})
}

// 修改这里：只检查是否有内容，不检查登录状态
const canSubmit = computed(() => {
  return newComment.value.trim()
})

// 提交评论（需要登录）
const submitComment = () => {
  // 未登录时跳转登录页
  if (!checkLogin()) return
  if (!canSubmit.value) return
  
  const newCommentObj = {
    id: Date.now(),
    author: currentUserInfo.value?.name || '当前用户',
    time: '刚刚',
    content: newComment.value,
    avatar: currentUserInfo.value?.avatar || `https://randomuser.me/api/portraits/${Math.random() > 0.5 ? 'men' : 'women'}/${Math.floor(Math.random() * 100)}.jpg`
  }
  
  comments.value.push(newCommentObj)
  article.value.comments++
  newComment.value = ''
  
  // 重置评论框高度
  setTimeout(() => {
    textareaHeight.value = 42
  }, 0)
}
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.article-detail {
  background: $bg-body;
  min-height: 100vh;
}

.container {
  width: $container-width;
  margin: 0 auto;
  padding: 30px 0;
}

.article-content {
  background: $white;
  border-radius: 12px;
  padding: 40px;
  border: 1px solid $border-light;
}

/* 头部左右布局 */
.article-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 30px;
  padding-bottom: 20px;
  border-bottom: 1px solid $border-light;
}

/* 左侧标题区域 */
.title-section {
  flex: 1;

  .title {
    font-size: 28px;
    font-weight: 700;
    color: $text-primary;
    margin: 0 0 12px 0;
    line-height: 1.3;
  }

  .tags {
    display: flex;
    gap: 8px;

    .tag {
      font-size: 12px;
      padding: 2px 8px;
      background: $bg-gray;
      color: $text-secondary;
      border-radius: 4px;
    }
  }
}

/* 右侧作者区域 - 与左侧标签对齐 */
.author-section {
  min-width: 180px;
  text-align: right;
  margin-top: 38px;

  .author-info {
    .author {
      color: $primary;
      font-weight: 500;
      font-size: 14px;
      margin-right: 12px;
    }

    .date {
      color: $text-secondary;
      font-size: 12px;
    }
  }
}

/* 文章内容 */
.content {
  color: $text-regular;
  line-height: 1.8;
  font-size: 16px;

  h2 {
    font-size: 22px;
    color: $text-primary;
    margin: 30px 0 15px;
  }

  h3 {
    font-size: 18px;
    color: $text-primary;
    margin: 25px 0 10px;
  }

  p {
    margin-bottom: 15px;
  }
}

/* 操作按钮区域 - 点赞和收藏放在一起 */
.action-section {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin: 40px 0 20px;

  .action-btn {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 8px 24px;
    border: 2px solid $primary;
    border-radius: 30px;
    background: transparent;
    color: $primary;
    font-size: 16px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.3s;

    &.liked {
      background: $primary;
      color: white;

      .btn-icon {
        filter: brightness(0) invert(1);
      }
    }

    &.favorited {
      background: $primary;
      border-color: $primary;
      color: white;

      .btn-icon {
        filter: brightness(0) invert(1);
      }
    }

    .btn-icon {
      width: 20px;
      height: 20px;
      object-fit: contain;
    }

    &:hover:not(.liked):not(.favorited) {
      background: rgba($primary, 0.1);
    }
  }
}

/* 评论区 */
.comments-section {
  margin-top: 40px;
  padding-top: 30px;
  border-top: 1px solid $border-light;

  h3 {
    color: $text-primary;
    font-size: 18px;
    font-weight: 600;
    margin-bottom: 20px;
  }
}

.comments-list {
  margin-bottom: 30px;
}

.comment-item {
  display: flex;
  gap: 15px;
  padding: 20px 0;
  border-bottom: 1px solid $border-light;

  &:last-child {
    border-bottom: none;
  }
}

.comment-avatar {
  width: 40px;
  height: 40px;
  flex-shrink: 0;

  img {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    object-fit: cover;
  }
}

.comment-content {
  flex: 1;
}

.comment-header {
  display: flex;
  gap: 15px;
  margin-bottom: 5px;

  .comment-author {
    font-weight: 600;
    color: $text-primary;
    font-size: 14px;
  }

  .comment-time {
    color: $text-secondary;
    font-size: 12px;
  }
}

.comment-text {
  color: $text-regular;
  line-height: 1.6;
  font-size: 14px;
}

/* 评论容器 - 与社区一致 */
.reply-container {
  display: flex;
  gap: 15px;
  margin-top: 20px;
  align-items: flex-start;
}

/* 左侧：评论输入框容器 - 自动高度 */
.reply-input-wrapper {
  flex: 1;
  min-height: 42px;
  border: 1px solid $border-color;
  border-radius: 8px;
  overflow: hidden;
  transition: height 0.1s ease;
}

/* 评论输入框 */
.reply-textarea {
  width: 100%;
  height: 100%;
  padding: 10px 12px;
  border: none;
  font-size: 14px;
  line-height: 1.5;
  resize: none;
  overflow-y: hidden;

  &:focus {
    outline: none;
  }
}

/* 右侧：按钮容器 - 固定高度 */
.reply-button-wrapper {
  width: 90px;
  height: 42px;
  flex-shrink: 0;
}

/* 发表评论按钮 */
.reply-submit-btn {
  width: 100%;
  height: 100%;
  background: $primary;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;

  &:hover {
    background: $primary-dark;
  }

  &:disabled {
    background: $text-placeholder;
    cursor: not-allowed;
  }
}

.loading {
  text-align: center;
  padding: 100px 0;
  color: $text-secondary;
}

// 手机适配
@media (max-width: 768px) {
  .container {
    width: 100%;
    padding: 0 20px;
  }

  .article-header {
    flex-direction: column;
    gap: 20px;
  }

  .author-section {
    text-align: left;
    width: 100%;
    margin-top: 0;
  }

  .action-section {
    flex-direction: column;
    gap: 10px;
    
    .action-btn {
      width: 100%;
      justify-content: center;
    }
  }

  .reply-container {
    flex-direction: column;
    gap: 10px;
  }

  .reply-button-wrapper {
    width: 100%;
    height: 42px;
  }
}
</style>