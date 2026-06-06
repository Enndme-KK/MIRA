<!-- src/views/Chat/index.vue -->
<template>
  <div class="chat">
    <NavBar />
    
    <div class="chat-container">
      <!-- 左侧会话列表 -->
      <ConversationList 
        :conversations="conversations"
        :current-id="currentConversationId"
        @select="selectConversation"
        @new="newConversation"
        @delete="deleteConversation"
      />
      
      <!-- 右侧聊天区域 -->
      <div class="chat-main">
        <div class="import-toolbar">
          <select v-model="selectedInterviewSessionId" class="import-select">
            <option value="">选择一次面试记录导入分析</option>
            <option v-for="item in interviewRecordOptions" :key="item.session_id" :value="item.session_id">
              {{ item.label }}
            </option>
          </select>
          <button class="import-btn" @click="importInterviewRecord" :disabled="!selectedInterviewSessionId || !currentConversationId">
            导入到当前对话
          </button>
        </div>

        <!-- 消息列表 -->
        <MessageList 
          :messages="currentMessages"
          :loading="loading && loadingConversationId === currentConversationId"
        />
        
        <!-- 输入区域 -->
        <InputArea 
          @send="sendMessage"
          :disabled="!currentConversationId"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import NavBar from '@/views/Home/components/NavBar.vue'
import ConversationList from './components/ConversationList.vue'
import MessageList from './components/MessageList.vue'
import InputArea from './components/InputArea.vue'
import { chatInterview, createSessionId, fetchInterviewRecords } from '@/api/interview.js'
import { currentUser, interviewRecords, upsertRealInterviewRecords } from '@/shared/data.js'

const CHAT_STORAGE_KEY_PREFIX = 'mira_chat_history_v1'
const getChatStorageKey = () => `${CHAT_STORAGE_KEY_PREFIX}_${currentUser.value?.id || 'guest'}`

const loadChatState = () => {
  try {
    const saved = JSON.parse(localStorage.getItem(getChatStorageKey()) || '{}')
    if (saved && Array.isArray(saved.conversations) && saved.messagesMap) {
      return saved
    }
  } catch (e) {
    console.warn('读取聊天历史失败，使用默认会话', e)
  }
  return {
    conversations: [],
    messagesMap: {},
    currentConversationId: null
  }
}

const persistChatState = () => {
  localStorage.setItem(
    getChatStorageKey(),
    JSON.stringify({
      conversations: conversations.value,
      messagesMap: messagesMap.value,
      currentConversationId: currentConversationId.value
    })
  )
}

const state = loadChatState()
const conversations = ref(state.conversations)

const currentConversationId = ref(state.currentConversationId)

const loadingConversationId = ref(null)
const loading = computed(() => loadingConversationId.value !== null)
const interviewRecordOptions = computed(() => {
  return (interviewRecords.value || [])
    .filter(item => {
      if (!(item.sessionId || item.id) || item.isMock !== false) return false
      if (String(item.sessionId || '').startsWith('assistant-')) return false
      return true
    })
    .map(item => {
      const transcript = (item.conversation || [])
        .map(m => `${m.role === 'assistant' ? '面试官' : '候选人'}: ${m.content || ''}`)
        .join('\n')
      const dimensionsText = item.dimensions ? JSON.stringify(item.dimensions, null, 2) : '{}'
      const label = `${item.topic || item.job || '面试记录'} | ${item.date || ''} ${item.time || ''}`.trim()
      return {
        session_id: String(item.sessionId || item.id),
        label,
        context:
          `主题: ${item.topic || '未知'}\n` +
          `岗位: ${item.job || item.tags?.[0] || '未知'}\n` +
          `日期: ${item.date || ''} ${item.time || ''}\n` +
          `轮次: ${item.rounds || 0}\n` +
          `总分: ${item.score100 ?? item.score ?? '暂无'}\n` +
          `维度评分: ${dimensionsText}\n` +
          `评语: ${item.reasoning || ''}\n` +
          `对话:\n${transcript}`
      }
    })
})
const selectedInterviewSessionId = ref('')
const importedContextByConversation = ref({})

const messagesMap = ref(state.messagesMap || {})

if (!currentConversationId.value || !messagesMap.value[currentConversationId.value]) {
  const newId = createSessionId('assistant')
  conversations.value.unshift({
    id: newId,
    title: '新对话',
    lastMessage: '',
    time: '刚刚',
    unread: 0
  })
  messagesMap.value[newId] = []
  currentConversationId.value = newId
  persistChatState()
}

// 当前会话的消息
const currentMessages = computed(() => {
  return messagesMap.value[currentConversationId.value] || []
})

// 切换会话
const selectConversation = (id) => {
  // 找到当前要选中的会话
  const targetConv = conversations.value.find(c => c.id === id)
  if (targetConv) {
    targetConv.unread = 0
  }
  
  // 切换当前会话
  currentConversationId.value = id
  persistChatState()
}

// 新建会话
const newConversation = () => {
  const newId = createSessionId('assistant')
  conversations.value.unshift({
    id: newId,
    title: '新对话',
    lastMessage: '',
    time: '刚刚',
    unread: 0
  })
  
  messagesMap.value[newId] = []
  currentConversationId.value = newId
  persistChatState()
}

// 删除会话
const deleteConversation = (id) => {
  // 从会话列表中删除
  const index = conversations.value.findIndex(c => c.id === id)
  if (index !== -1) {
    conversations.value.splice(index, 1)
  }
  
  // 删除对应的消息
  delete messagesMap.value[id]
  
  // 如果删除的是当前选中的会话，自动选中第一个会话
  if (currentConversationId.value === id) {
    currentConversationId.value = conversations.value[0]?.id || null
  }
  
  // 如果删除的是正在加载的会话，清除加载状态
  if (loadingConversationId.value === id) {
    loadingConversationId.value = null
  }
  persistChatState()
}

// 发送消息
const sendMessage = async (content) => {
  if (!content.trim() || !currentConversationId.value) return
  
  const conversationId = currentConversationId.value // 保存当前会话ID
  
  // 用户消息
  const userMessage = {
    id: Date.now(),
    role: 'user',
    content: content,
    time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  }
  
  messagesMap.value[conversationId] = messagesMap.value[conversationId] || []
  messagesMap.value[conversationId].push(userMessage)
  
  // 更新会话列表的最后一条消息
  const conversation = conversations.value.find(c => c.id === conversationId)
  if (conversation) {
    conversation.lastMessage = content
    conversation.time = '刚刚'
  }
  
  loadingConversationId.value = conversationId

  const backendMessages = []
  const importedContext = importedContextByConversation.value[conversationId]
  if (importedContext) {
    backendMessages.push({
      role: 'system',
      content: `你是专业面试辅导助手。用户已导入一场历史面试记录，请在回答中优先结合该记录做系统分析，再结合RAG知识库补充建议。\n\n【导入面试记录】\n${importedContext}`
    })
  }
  backendMessages.push(...messagesMap.value[conversationId].map(m => ({ role: m.role, content: m.content })))
  try {
    const res = await chatInterview({
      mode: 'assistant',
      session_id: String(conversationId),
      persist_history: false,
      messages: backendMessages
    })
    const aiContent = res.reply || '我已收到你的问题，请换个角度再问我一次。'
    const aiMessage = {
      id: Date.now() + 1,
      role: 'assistant',
      content: aiContent,
      time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
    }
    if (messagesMap.value[conversationId]) {
      messagesMap.value[conversationId].push(aiMessage)
      const targetConv = conversations.value.find(c => c.id === conversationId)
      if (targetConv) {
        targetConv.lastMessage = aiMessage.content
      }
      if (currentConversationId.value !== conversationId && targetConv) {
        targetConv.unread = (targetConv.unread || 0) + 1
      }
    }
  } catch (e) {
    const errMsg = {
      id: Date.now() + 1,
      role: 'assistant',
      content: `请求失败：${e.message || '请稍后再试'}`,
      time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
    }
    if (messagesMap.value[conversationId]) {
      messagesMap.value[conversationId].push(errMsg)
    }
  } finally {
    loadingConversationId.value = null
    persistChatState()
  }
}

const importInterviewRecord = () => {
  if (!currentConversationId.value || !selectedInterviewSessionId.value) return
  const picked = interviewRecordOptions.value.find(item => item.session_id === selectedInterviewSessionId.value)
  if (!picked) return
  importedContextByConversation.value[currentConversationId.value] = picked.context
  messagesMap.value[currentConversationId.value] = messagesMap.value[currentConversationId.value] || []
  messagesMap.value[currentConversationId.value].push({
    id: Date.now(),
    role: 'assistant',
    content: `已导入面试记录「${picked.label}」。现在你可以让我基于该记录 + RAG知识库 + DeepSeek做更系统的复盘分析。`,
    time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  })
  persistChatState()
}

onMounted(async () => {
  try {
    const res = await fetchInterviewRecords(100)
    const incoming = []
    for (const item of res.records || []) {
      const exists = interviewRecords.value.some((local) => String(local.sessionId || '') === String(item.session_id || ''))
      if (exists) continue
      incoming.push({
        id: `real-${item.session_id}`,
        sessionId: item.session_id,
        isMock: false,
        type: 'text',
        date: item.date,
        time: item.time,
        topic: `${item.job || '未指定岗位'}面试`,
        duration: 0,
        rounds: Number(item.rounds || 0),
        score: typeof item.total === 'number' ? Number((item.total / 20).toFixed(1)) : 0,
        score100: item.total ?? null,
        tags: [item.job || '岗位待定', '真实面试'],
        strengths: [],
        weaknesses: [],
        conversation: item.transcript || [],
        dimensions: item.dimensions || {},
        reasoning: item.reasoning || ''
      })
    }
    if (incoming.length) {
      upsertRealInterviewRecords(incoming)
    }
  } catch (e) {
    console.warn('加载面试记录选项失败', e)
  }
})
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.chat {
  background: $bg-body;
  height: 100vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  
  // 隐藏所有滚动条
  ::-webkit-scrollbar {
    display: none;
    width: 0;
    height: 0;
  }
  scrollbar-width: none;
  -ms-overflow-style: none;
}

.chat-container {
  width: $container-width;
  margin: 20px auto;
  display: flex;
  gap: 20px;
  flex: 1;
  min-height: 0;
  height: calc(100vh - 100px);
  
  // 子组件也继承隐藏滚动条
  ::-webkit-scrollbar {
    display: none;
  }
}

.chat-main {
  flex: 1;
  background: $white;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  min-height: 0;
}

.import-toolbar {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 14px;
  border-bottom: 1px solid $border-light;
  background: rgba($bg-gray, 0.55);

  .import-select {
    flex: 1;
    min-width: 0;
    padding: 8px 10px;
    border: 1px solid $border-color;
    border-radius: 8px;
    font-size: 13px;
    color: $text-regular;
    background: #fff;
  }

  .import-btn {
    border: 1px solid $primary;
    background: $primary;
    color: #fff;
    border-radius: 8px;
    font-size: 13px;
    padding: 8px 12px;
    cursor: pointer;

    &:disabled {
      opacity: 0.5;
      cursor: not-allowed;
    }
  }
}
</style>