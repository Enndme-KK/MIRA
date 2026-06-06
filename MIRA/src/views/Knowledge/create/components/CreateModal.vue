<template>
  <Transition name="fade">
    <div v-if="visible" class="modal-overlay" @click.self="close">
      <div class="modal-container">
        <div class="modal-header">
          <h3>{{ isEdit ? '编辑知识库' : '创建知识库' }}</h3>
          <button class="close-btn" @click="close">
            <i class="fas fa-times"></i>
          </button>
        </div>
        
        <div class="modal-body">
          <!-- 知识库名称 -->
          <div class="form-group">
            <label>新知识库名称</label>
            <input 
              v-model="form.name" 
              type="text"
              placeholder="输入知识库名称"
              class="form-input"
            >
          </div>
          
          <!-- 模型提供方 -->
          <div class="form-group">
            <label>模型提供方</label>
            <select v-model="form.provider" class="form-select">
              <option value="Chatbox AI">Chatbox AI</option>
              <option value="自定义">自定义</option>
            </select>
          </div>
          
          <!-- 文档解析器 -->
          <div class="form-group">
            <label>文档解析器</label>
            <div class="parser-option">
              <input 
                type="radio" 
                id="builtin" 
                value="内置解析" 
                v-model="form.parser"
              >
              <label for="builtin">
                <strong>内置解析</strong>
                <span class="desc">使用内置文档解析功能，支持常见文件类型。免费使用，不消耗计算点数。</span>
              </label>
            </div>
          </div>
          
          <!-- 嵌入模型 -->
          <div class="form-group">
            <label>嵌入模型 <span class="required">*</span></label>
            <select v-model="form.embedding" class="form-select" required>
              <option value="SiliconFlow | BAAI/bge-m3">SiliconFlow | BAAI/bge-m3</option>
              <option value="OpenAI | text-embedding-ada-002">OpenAI | text-embedding-ada-002</option>
              <option value="本地模型">本地模型</option>
            </select>
            <span class="hint">用于提取文本特征向量，添加到配置 - 提供商 - 模型列表</span>
          </div>
          
          <!-- 重排模型 (可选) -->
          <div class="form-group">
            <label>重排模型 (可选)</label>
            <select v-model="form.rerank" class="form-select">
              <option value="">无</option>
              <option value="BAAI/bge-reranker-base">BAAI/bge-reranker-base</option>
              <option value="BAAI/bge-reranker-large">BAAI/bge-reranker-large</option>
            </select>
            <span class="hint">用于获取更准确的搜索结果</span>
          </div>
          
          <!-- 视觉模型 (可选) -->
          <div class="form-group">
            <label>视觉模型 (可选)</label>
            <select v-model="form.vision" class="form-select">
              <option value="">无</option>
              <option value="GPT-4V">GPT-4V</option>
              <option value="Claude-3">Claude-3</option>
            </select>
            <span class="hint">用于预处理图像文件，需要启用视觉能力的模型</span>
          </div>
        </div>
        
        <div class="modal-footer">
          <button class="cancel-btn" @click="close">取消</button>
          <button class="create-btn" @click="handleSubmit" :disabled="!form.name || !form.embedding">
            {{ isEdit ? '保存' : '创建' }}
          </button>
        </div>
      </div>
    </div>
  </Transition>
</template>

<script setup>
import { reactive, watch, computed } from 'vue'

const props = defineProps({
  visible: Boolean,
  editData: {
    type: Object,
    default: null
  }
})
const emit = defineEmits(['update:visible', 'create', 'update'])

const isEdit = computed(() => !!props.editData)

const form = reactive({
  name: '',
  provider: 'Chatbox AI',
  parser: '内置解析',
  embedding: 'SiliconFlow | BAAI/bge-m3',
  rerank: '',
  vision: ''
})

// 监听 editData 变化，填充表单
watch(() => props.editData, (newVal) => {
  if (newVal) {
    form.name = newVal.name || ''
    form.provider = newVal.provider || 'Chatbox AI'
    form.parser = newVal.parser || '内置解析'
    form.embedding = newVal.embedding || 'SiliconFlow | BAAI/bge-m3'
    form.rerank = newVal.rerank || ''
    form.vision = newVal.vision || ''
  } else {
    // 清空表单
    form.name = ''
    form.provider = 'Chatbox AI'
    form.parser = '内置解析'
    form.embedding = 'SiliconFlow | BAAI/bge-m3'
    form.rerank = ''
    form.vision = ''
  }
}, { immediate: true })

const close = () => {
  emit('update:visible', false)
}

const handleSubmit = () => {
  if (!form.name || !form.embedding) return
  
  const kbData = {
    id: isEdit.value ? props.editData.id : Date.now(),
    name: form.name,
    provider: form.provider,
    parser: form.parser,
    embedding: form.embedding,
    rerank: form.rerank || '无',
    vision: form.vision || '无',
    documents: isEdit.value ? props.editData.documents || [] : [],
    createdAt: isEdit.value ? props.editData.createdAt : new Date().toLocaleDateString()
  }
  
  if (isEdit.value) {
    emit('update', kbData)
  } else {
    emit('create', kbData)
  }
  
  close()
}
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-container {
  background: white;
  width: 100%;
  max-width: 500px;
  border-radius: 16px;
  padding: 30px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.2);
  max-height: 80vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
  
  h3 {
    color: $text-primary;
    font-size: 20px;
    font-weight: 600;
    margin: 0;
  }
  
  .close-btn {
    background: none;
    border: none;
    color: $text-regular;
    font-size: 20px;
    cursor: pointer;
    padding: 4px;
    
    &:hover {
      color: $primary;
    }
  }
}

.modal-body {
  margin-bottom: 30px;
}

.form-group {
  margin-bottom: 20px;
  
  label {
    display: block;
    color: $text-primary;
    font-size: 14px;
    font-weight: 500;
    margin-bottom: 6px;
    
    .required {
      color: $danger;
    }
  }
  
  .form-input, .form-select {
    width: 100%;
    padding: 10px 12px;
    border: 1px solid $border-color;
    border-radius: 8px;
    font-size: 14px;
    
    &:focus {
      outline: none;
      border-color: $primary;
    }
  }
  
  .hint {
    display: block;
    color: $text-secondary;
    font-size: 12px;
    margin-top: 4px;
  }
}

.parser-option {
  background: $bg-gray;
  border-radius: 8px;
  padding: 12px;
  
  input[type="radio"] {
    margin-right: 8px;
  }
  
  label {
    display: inline;
    font-weight: normal;
    
    strong {
      color: $text-primary;
      font-weight: 600;
      margin-right: 8px;
    }
    
    .desc {
      color: $text-regular;
      font-size: 12px;
    }
  }
}

.modal-footer {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  
  button {
    padding: 10px 24px;
    border-radius: 8px;
    font-size: 14px;
    cursor: pointer;
    transition: all 0.3s;
    border: none;
  }
  
  .cancel-btn {
    background: transparent;
    border: 1px solid $border-color;
    color: $text-regular;
    
    &:hover {
      background: $bg-gray;
    }
  }
  
  .create-btn {
    background: $primary;
    color: white;
    
    &:hover:not(:disabled) {
      background: $primary-dark;
    }
    
    &:disabled {
      background: $text-placeholder;
      cursor: not-allowed;
    }
  }
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>