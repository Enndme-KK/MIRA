<template>
  <div class="knowledge-create">
    <NavBar />
    
    <div class="container">
      <div class="knowledge-layout">
        <!-- 左侧知识库列表 -->
        <div class="knowledge-sidebar">
          <div class="sidebar-header">
            <h3>知识库</h3>
            <button class="add-btn" @click="showCreateModal = true">
              <i class="fas fa-plus"></i> 添加
            </button>
          </div>
          
          <ul class="knowledge-list">
            <li 
              v-for="kb in knowledgeBases" 
              :key="kb.id"
              class="knowledge-item"
              :class="{ active: currentKb?.id === kb.id }"
              @click="selectKnowledgeBase(kb)"
            >
              {{ kb.name }}
            </li>
          </ul>
        </div>
        
        <!-- 右侧知识库详情 -->
        <div class="knowledge-detail" v-if="currentKb">
          <div class="detail-header">
            <h2>{{ currentKb.name }}</h2>
            <button class="edit-btn" @click="editKnowledgeBase">
              <i class="fas fa-edit"></i> 编辑
            </button>
          </div>
          
          <!-- 配置信息 -->
          <div class="config-section">
            <div class="config-item">
              <span class="config-label">解析器:</span>
              <span class="config-value">{{ currentKb.parser || '内置解析' }}</span>
            </div>
            <div class="config-item">
              <span class="config-label">嵌入:</span>
              <span class="config-value">{{ currentKb.embedding || 'OpenAI | text-embedding-ada-002' }}</span>
            </div>
            <div class="config-item">
              <span class="config-label">重排:</span>
              <span class="config-value">{{ currentKb.rerank || 'BAAI/bge-reranker-base' }}</span>
            </div>
            <div class="config-item">
              <span class="config-label">视觉:</span>
              <span class="config-value">{{ currentKb.vision || 'GPT-4V' }}</span>
            </div>
          </div>
          
          <!-- 文档管理 -->
          <div class="doc-section">
            <div class="doc-header">
              <h3>文档 <span class="doc-count">{{ currentKb.documents?.length || 0 }}</span></h3>
              
              <!-- 上传按钮组 -->
              <div class="upload-buttons">
                <label class="upload-btn">
                  <i class="fas fa-cloud-upload-alt"></i> 上传文件
                  <input 
                    type="file" 
                    multiple 
                    @change="handleFileUpload"
                    style="display: none"
                    accept=".pdf,.doc,.docx,.txt,.md,.jpg,.png"
                  >
                </label>
                
                <button class="drag-btn" @click="showDragArea = !showDragArea">
                  <i class="fas fa-arrows-alt"></i> 拖拽上传
                </button>
              </div>
            </div>
            
            <!-- 拖拽上传区域 -->
            <div v-if="showDragArea" class="drag-area" 
              @dragover.prevent
              @dragenter.prevent
              @dragleave="dragLeave"
              @drop="handleDrop"
              :class="{ 'drag-over': isDragOver }"
            >
              <i class="fas fa-cloud-upload-alt"></i>
              <p>拖拽文件到此处上传</p>
              <p class="drag-hint">支持 .pdf .doc .docx .txt .md 等格式</p>
            </div>
            
            <!-- 上传进度提示 -->
            <div v-if="uploading" class="upload-progress">
              <div class="progress-bar">
                <div class="progress-fill" :style="{ width: uploadProgress + '%' }"></div>
              </div>
              <span>{{ uploadStatus }}</span>
            </div>
            
            <!-- 文档列表 -->
            <div class="doc-list" v-if="currentKb.documents?.length > 0">
              <div v-for="doc in currentKb.documents" :key="doc.id" class="doc-item">
                <i class="fas fa-file-alt"></i>
                <span class="doc-name">{{ doc.name }}</span>
                <span class="doc-size">{{ doc.size }}</span>
                <span class="doc-time">{{ doc.time }}</span>
                <button class="doc-delete" @click="deleteDocument(doc.id)">
                  <i class="fas fa-trash"></i>
                </button>
              </div>
            </div>
            
            <!-- 空状态 -->
            <div v-else class="doc-empty">
              <i class="fas fa-cloud-upload-alt"></i>
              <p>暂无文档</p>
              <!-- <label class="upload-btn empty-upload">
                <i class="fas fa-plus"></i> 上传文件
                <input 
                  type="file" 
                  multiple 
                  @change="handleFileUpload"
                  style="display: none"
                >
              </label> -->
            </div>
          </div>
        </div>
        
        <!-- 无知识库时的空状态 -->
        <div v-else class="knowledge-empty">
          <i class="fas fa-database"></i>
          <h3>暂无知识库</h3>
          <p>创建您的第一个知识库，开始添加文档，并通过上下文信息增强您的AI对话。</p>
          <button class="create-first-btn" @click="showCreateModal = true">
            + 创建首个知识库
          </button>
        </div>
      </div>
    </div>

    <!-- 创建知识库弹窗 -->
    <CreateModal 
      v-model:visible="showCreateModal"
      :edit-data="editKbData"
      @create="handleCreate"
      @update="handleUpdate"
    />

    <FooterSection />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import NavBar from '@/views/Home/components/NavBar.vue'
import FooterSection from '@/views/Home/components/FooterSection.vue'
import CreateModal from './components/CreateModal.vue'

const router = useRouter()
const showCreateModal = ref(false)
const editKbData = ref(null)
const knowledgeBases = ref([])
const currentKb = ref(null)

// 文件上传相关
const showDragArea = ref(false)
const isDragOver = ref(false)
const uploading = ref(false)
const uploadProgress = ref(0)
const uploadStatus = ref('')

// 加载知识库列表
onMounted(() => {
  const saved = localStorage.getItem('knowledgeBases')
  if (saved) {
    knowledgeBases.value = JSON.parse(saved)
    if (knowledgeBases.value.length > 0) {
      currentKb.value = knowledgeBases.value[0]
    }
  }
})

// 选择知识库
const selectKnowledgeBase = (kb) => {
  currentKb.value = kb
}

// 处理创建知识库
const handleCreate = (newKb) => {
  knowledgeBases.value.push(newKb)
  localStorage.setItem('knowledgeBases', JSON.stringify(knowledgeBases.value))
  currentKb.value = newKb
  showCreateModal.value = false
  editKbData.value = null
}

// 处理更新知识库
const handleUpdate = (updatedKb) => {
  const index = knowledgeBases.value.findIndex(k => k.id === updatedKb.id)
  if (index !== -1) {
    knowledgeBases.value[index] = updatedKb
    currentKb.value = updatedKb
    localStorage.setItem('knowledgeBases', JSON.stringify(knowledgeBases.value))
  }
  showCreateModal.value = false
  editKbData.value = null
}

// 编辑知识库
const editKnowledgeBase = () => {
  editKbData.value = currentKb.value
  showCreateModal.value = true
}

// 处理文件上传
const handleFileUpload = (event) => {
  const files = Array.from(event.target.files)
  processFiles(files)
}

// 处理拖拽
const handleDrop = (event) => {
  event.preventDefault()
  isDragOver.value = false
  showDragArea.value = false
  
  const files = Array.from(event.dataTransfer.files)
  processFiles(files)
}

const dragLeave = () => {
  isDragOver.value = false
}

// 处理文件（模拟上传）
const processFiles = (files) => {
  if (files.length === 0) return
  
  uploading.value = true
  uploadProgress.value = 0
  uploadStatus.value = `正在上传 ${files.length} 个文件...`
  
  // 模拟上传进度
  let progress = 0
  const interval = setInterval(() => {
    progress += 10
    uploadProgress.value = progress
    
    if (progress >= 100) {
      clearInterval(interval)
      
      // 添加文件到列表
      files.forEach(file => {
        const newDoc = {
          id: Date.now() + Math.random(),
          name: file.name,
          size: (file.size / 1024 / 1024).toFixed(2) + 'MB',
          time: new Date().toLocaleDateString(),
          type: file.type
        }
        
        if (!currentKb.value.documents) {
          currentKb.value.documents = []
        }
        currentKb.value.documents.push(newDoc)
      })
      
      // 更新存储
      const index = knowledgeBases.value.findIndex(k => k.id === currentKb.value.id)
      knowledgeBases.value[index] = currentKb.value
      localStorage.setItem('knowledgeBases', JSON.stringify(knowledgeBases.value))
      
      uploading.value = false
      uploadStatus.value = '上传完成！'
      
      setTimeout(() => {
        uploadStatus.value = ''
      }, 3000)
    }
  }, 200)
}

// 删除文档
const deleteDocument = (docId) => {
  currentKb.value.documents = currentKb.value.documents.filter(d => d.id !== docId)
  
  // 更新存储
  const index = knowledgeBases.value.findIndex(k => k.id === currentKb.value.id)
  knowledgeBases.value[index] = currentKb.value
  localStorage.setItem('knowledgeBases', JSON.stringify(knowledgeBases.value))
}
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.knowledge-create {
  background: $bg-body;
  min-height: 100vh;
}

.container {
  width: $container-width;
  margin: 0 auto;
  padding: 30px 0;
}

.knowledge-layout {
  display: flex;
  gap: 30px;
  background: $white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.05);
  min-height: 600px;
}

// 左侧边栏
.knowledge-sidebar {
  width: 240px;
  background: $bg-gray;
  border-right: 1px solid $border-light;
  padding: 20px 0;
}

.sidebar-header {
  padding: 0 20px 15px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid $border-light;
  
  h3 {
    color: $text-primary;
    font-size: 16px;
    font-weight: 600;
    margin: 0;
  }
  
  // 加号改小
  .add-btn {
    background: transparent;
    border: 1px solid $primary;
    color: $primary;
    padding: 2px 8px;
    border-radius: 12px;
    font-size: 12px;
    cursor: pointer;
    transition: all 0.3s;
    display: flex;
    align-items: center;
    gap: 2px;
    line-height: 1;
    
    i {
      font-size: 10px;
    }
    
    &:hover {
      background: $primary;
      color: white;
    }
  }
}

.knowledge-list {
  list-style: none;
  padding: 10px 0;
  margin: 0;
}

.knowledge-item {
  padding: 12px 20px;
  color: $text-regular;
  cursor: pointer;
  transition: all 0.2s;
  font-size: 14px;
  
  &:hover {
    background: rgba($primary, 0.05);
    color: $primary;
  }
  
  &.active {
    background: rgba($primary, 0.1);
    color: $primary;
    font-weight: 500;
    border-left: 3px solid $primary;
  }
}

// 右侧详情
.knowledge-detail {
  flex: 1;
  padding: 30px;
}

.detail-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
  
  h2 {
    color: $text-primary;
    font-size: 24px;
    font-weight: 600;
    margin: 0;
  }
  
  .edit-btn {
    background: transparent;
    border: 1px solid $border-color;
    color: $text-regular;
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 14px;
    cursor: pointer;
    transition: all 0.3s;
    display: flex;
    align-items: center;
    gap: 4px;
    
    i {
      font-size: 14px;
    }
    
    &:hover {
      background: $primary;
      border-color: $primary;
      color: white;
    }
  }
}

// 配置信息
.config-section {
  background: $bg-gray;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 30px;
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
}

.config-item {
  flex: 1;
  min-width: 150px;
  
  .config-label {
    display: block;
    color: $text-secondary;
    font-size: 12px;
    margin-bottom: 4px;
  }
  
  .config-value {
    color: $text-primary;
    font-size: 14px;
    font-weight: 500;
  }
}

// 文档区域
.doc-section {
  .doc-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
    
    h3 {
      color: $text-primary;
      font-size: 18px;
      margin: 0;
      
      .doc-count {
        color: $text-secondary;
        font-size: 14px;
        margin-left: 8px;
      }
    }
  }
}

// 上传按钮组
.upload-buttons {
  display: flex;
  gap: 10px;
  
  .upload-btn {
    background: $primary;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 8px;
    font-size: 14px;
    cursor: pointer;
    transition: all 0.3s;
    display: flex;
    align-items: center;
    gap: 6px;
    
    i {
      font-size: 14px;
    }
    
    &:hover {
      background: $primary-dark;
    }
  }
  
  .drag-btn {
    background: transparent;
    border: 1px solid $border-color;
    color: $text-regular;
    padding: 8px 16px;
    border-radius: 8px;
    font-size: 14px;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 6px;
    
    i {
      font-size: 14px;
    }
    
    &:hover {
      background: $bg-gray;
    }
  }
}

// 拖拽区域
.drag-area {
  border: 2px dashed $border-color;
  border-radius: 12px;
  padding: 30px;
  text-align: center;
  margin-bottom: 20px;
  background: $bg-gray;
  transition: all 0.3s;
  
  i {
    font-size: 40px;
    color: $text-placeholder;
    margin-bottom: 10px;
  }
  
  p {
    color: $text-regular;
    margin-bottom: 5px;
  }
  
  .drag-hint {
    color: $text-secondary;
    font-size: 12px;
  }
  
  &.drag-over {
    border-color: $primary;
    background: rgba($primary, 0.05);
    
    i {
      color: $primary;
    }
  }
}

// 上传进度
.upload-progress {
  margin-bottom: 20px;
  padding: 10px;
  background: $bg-gray;
  border-radius: 8px;
  
  .progress-bar {
    height: 4px;
    background: $border-color;
    border-radius: 2px;
    overflow: hidden;
    margin-bottom: 5px;
    
    .progress-fill {
      height: 100%;
      background: $primary;
      transition: width 0.3s;
    }
  }
  
  span {
    color: $text-secondary;
    font-size: 12px;
  }
}

// 文档列表
.doc-list {
  border: 1px solid $border-light;
  border-radius: 8px;
  overflow: hidden;
}

.doc-item {
  display: flex;
  align-items: center;
  padding: 12px 16px;
  border-bottom: 1px solid $border-light;
  
  &:last-child {
    border-bottom: none;
  }
  
  i {
    color: $primary;
    margin-right: 12px;
    font-size: 16px;
  }
  
  .doc-name {
    flex: 2;
    color: $text-primary;
    font-size: 14px;
  }
  
  .doc-size {
    flex: 1;
    color: $text-secondary;
    font-size: 12px;
  }
  
  .doc-time {
    flex: 1;
    color: $text-secondary;
    font-size: 12px;
  }
  
  .doc-delete {
    background: transparent;
    border: none;
    color: $text-placeholder;
    cursor: pointer;
    padding: 4px 8px;
    
    i {
      font-size: 14px;
      margin: 0;
    }
    
    &:hover {
      color: $danger;
    }
  }
}

// 空状态
.doc-empty {
  text-align: center;
  padding: 60px 20px;
  background: $bg-gray;
  border-radius: 8px;
  
  i {
    font-size: 48px;
    color: $text-placeholder;
    margin-bottom: 16px;
  }
  
  p {
    color: $text-secondary;
    margin-bottom: 20px;
  }
}

.empty-upload {
  display: inline-block;
  padding: 10px 24px;
  background: $primary;
  color: white;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
  
  i {
    font-size: 14px;
    margin-right: 4px;
  }
  
  &:hover {
    background: $primary-dark;
  }
}

// 空状态（无知识库）
.knowledge-empty {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px;
  text-align: center;
  
  i {
    font-size: 64px;
    color: $text-placeholder;
    margin-bottom: 24px;
  }
  
  h3 {
    color: $text-primary;
    font-size: 20px;
    margin-bottom: 12px;
  }
  
  p {
    color: $text-regular;
    margin-bottom: 24px;
    max-width: 400px;
  }
  
  .create-first-btn {
    background: $primary;
    color: white;
    border: none;
    padding: 12px 32px;
    border-radius: 30px;
    font-size: 16px;
    cursor: pointer;
    transition: all 0.3s;
    
    &:hover {
      background: $primary-dark;
      transform: translateY(-2px);
    }
  }
}
</style>