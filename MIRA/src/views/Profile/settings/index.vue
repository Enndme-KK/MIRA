<template>
  <div class="profile-settings">
    <div class="page-header">
      <h2>账户设置</h2>
    </div>

    <!-- 个性化推送偏好 -->
    <div class="settings-section">
      <h3>个性化推送偏好</h3>
      <p class="section-sub">用于在题库/首页优先展示你更关注的内容（可随时修改）。</p>

      <div class="pref-block">
        <div class="pref-title">感兴趣的技术领域</div>
        <div class="pref-grid pref-grid--4">
          <button
            v-for="it in interests"
            :key="it.key"
            class="pref-card"
            type="button"
            :class="{ active: selectedInterests.includes(it.key) }"
            @click="toggleInterest(it.key)"
          >
            <div class="pref-top">
              <span class="pref-icon" aria-hidden="true">
                <img v-if="it.img" class="pref-icon-img" :src="it.img" :alt="it.label" />
                <span v-else class="material-symbols-outlined">{{ it.icon }}</span>
              </span>
              <span class="pref-check material-symbols-outlined" aria-hidden="true">check_circle</span>
            </div>
            <div class="pref-name">{{ it.label }}</div>
            <div class="pref-desc">{{ it.desc }}</div>
          </button>
        </div>
      </div>

      <div class="pref-block">
        <div class="pref-title">目标岗位</div>
        <div class="pref-grid pref-grid--3">
          <button
            v-for="jr in jobRoles"
            :key="jr.key"
            class="role-card role-card--pref"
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
      </div>

      <div class="pref-actions">
        <button class="pref-save-btn" type="button" @click="savePrefs" :disabled="savingPrefs">
          {{ savingPrefs ? '保存中...' : '保存偏好' }}
        </button>
        <span class="pref-hint">保存后会立即影响推荐排序</span>
      </div>
    </div>

    <!-- 头像设置 -->
    <div class="settings-section">
      <h3>头像</h3>
      <div class="avatar-section">
        <img :src="userAvatar" alt="" class="avatar">
        <button class="upload-btn" @click="triggerFileUpload">
          <i class="fas fa-camera"></i> 上传新头像
        </button>
        <input 
          type="file" 
          ref="fileInput"
          style="display: none"
          accept="image/*"
          @change="handleAvatarUpload"
        >
      </div>
    </div>

    <!-- 基本信息 -->
    <div class="settings-section">
      <h3>基本信息</h3>
      
      <div class="form-item">
        <label>昵称</label>
        <div class="form-control">
          <input type="text" v-model="form.nickname" placeholder="请输入昵称">
          <button class="save-btn" @click="saveNickname">保存</button>
        </div>
      </div>

      <div class="form-item">
        <label>邮箱</label>
        <div class="form-control readonly">
          <input type="email" :value="userInfo?.email" readonly disabled>
          <span class="badge verified">已绑定</span>
        </div>
      </div>
    </div>

    <!-- 修改密码 -->
    <div class="settings-section">
      <h3>修改密码</h3>
      
      <div class="form-item">
        <label>当前密码</label>
        <input type="password" v-model="passwordForm.current" placeholder="请输入当前密码">
      </div>

      <div class="form-item">
        <label>新密码</label>
        <input type="password" v-model="passwordForm.new" placeholder="请输入新密码">
      </div>

      <div class="form-item password-with-button">
        <div class="password-input-wrapper">
          <label>确认新密码</label>
          <input type="password" v-model="passwordForm.confirm" placeholder="请再次输入新密码">
        </div>
        <button class="submit-btn password-submit" @click="changePassword">修改密码</button>
      </div>
    </div>

    <!-- 危险操作 -->
    <div class="settings-section danger">
      <h3>危险操作</h3>
      
      <div class="danger-item">
        <div class="info">
          <h4>注销账号</h4>
          <p>注销后，您的所有数据将被永久删除，且无法恢复</p>
        </div>
        <button class="danger-btn" @click="confirmDelete">注销账号</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { currentUser, updateUser, getStoredAuthToken, parseStoredUser, loadPushPrefs, savePushPrefs, setUserOnboarded } from '@/shared/data.js'
import { deleteAccount } from '@/api/auth.js'

const router = useRouter()
const fileInput = ref(null)

// 用户信息
const userInfo = computed(() => currentUser.value)
const userAvatar = computed(() => userInfo.value?.avatar || 'https://randomuser.me/api/portraits/lego/1.jpg')

// 表单
const form = ref({
  nickname: userInfo.value?.name || ''
})

const passwordForm = ref({
  current: '',
  new: '',
  confirm: ''
})

const deletingAccount = ref(false)

// ==================== 个性化推送偏好 ====================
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

const initPrefs = () => {
  const v = loadPushPrefs()
  return {
    interests: v?.interests?.length ? v.interests : ['go', 'frontend'],
    role: v?.role || 'arch'
  }
}

const selectedInterests = ref(initPrefs().interests)
const selectedRole = ref(initPrefs().role)
const savingPrefs = ref(false)

const toggleInterest = (k) => {
  const idx = selectedInterests.value.indexOf(k)
  if (idx >= 0) selectedInterests.value.splice(idx, 1)
  else selectedInterests.value.push(k)
}

const savePrefs = async () => {
  savingPrefs.value = true
  try {
    savePushPrefs({ interests: selectedInterests.value, role: selectedRole.value })
    // 保存过偏好后，视为已完成引导
    setUserOnboarded(true)
    alert('偏好已保存')
  } finally {
    savingPrefs.value = false
  }
}

// 触发文件上传
const triggerFileUpload = () => {
  fileInput.value.click()
}

// 处理头像上传
const handleAvatarUpload = (e) => {
  const file = e.target.files[0]
  if (!file) return

  // 模拟上传（纯前端）
  const reader = new FileReader()
  reader.onload = (e) => {
    // 更新 localStorage 中的用户信息
    const prev = parseStoredUser()
    if (prev) {
      prev.avatar = e.target.result
      updateUser(prev, getStoredAuthToken())
    }
    alert('头像上传成功（模拟）')
  }
  reader.readAsDataURL(file)
}

// 保存昵称
const saveNickname = () => {
  if (!form.value.nickname.trim()) return

  // 更新 localStorage
  const prev = parseStoredUser()
  if (prev) {
    prev.name = form.value.nickname
    updateUser(prev, getStoredAuthToken())
    alert('昵称修改成功')
  }
}

// 修改密码
const changePassword = () => {
  if (!passwordForm.value.current || !passwordForm.value.new || !passwordForm.value.confirm) {
    alert('请填写所有密码字段')
    return
  }

  if (passwordForm.value.new !== passwordForm.value.confirm) {
    alert('两次输入的新密码不一致')
    return
  }

  // 模拟修改密码
  alert('密码修改成功（模拟）')
  passwordForm.value.current = ''
  passwordForm.value.new = ''
  passwordForm.value.confirm = ''
}

// 确认注销
const confirmDelete = () => {
  if (deletingAccount.value) return
  if (!confirm('确定要注销账号吗？此操作不可逆！')) return
  deletingAccount.value = true
  const token = getStoredAuthToken()
  deleteAccount(token)
    .then(() => {
      updateUser(null)
      router.replace({ path: '/login' }).catch(() => {})
      alert('账号已注销，数据已删除')
    })
    .catch((e) => {
      alert(e?.message || '注销失败，请稍后重试')
    })
    .finally(() => {
      deletingAccount.value = false
    })
}
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.profile-settings {
  font-family: "Microsoft YaHei", "微软雅黑", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue",
    Arial, "Noto Sans", "PingFang SC", "Hiragino Sans GB", "Source Han Sans SC", sans-serif;

  .page-header {
    margin-bottom: 24px;
    padding-bottom: 16px;
    border-bottom: 1px solid $border-light;

    h2 {
      color: $text-primary;
      font-size: 20px;
      font-weight: 600;
    }
  }

  .settings-section {
    margin-bottom: 32px;
    padding-bottom: 32px;
    border-bottom: 1px solid $border-light;

    &:last-child {
      margin-bottom: 0;
      padding-bottom: 0;
      border-bottom: none;
    }

    h3 {
      color: $text-primary;
      font-size: 16px;
      font-weight: 600;
      margin-bottom: 20px;
    }

    &.danger {
      h3 {
        color: $danger;
      }
    }
  }

  .section-sub {
    margin: -8px 0 18px;
    color: $text-secondary;
    font-size: 13px;
    line-height: 1.6;
  }

  .pref-block { margin-top: 14px; }
  .pref-title {
    font-weight: 800;
    color: $text-primary;
    margin-bottom: 10px;
    font-size: 14px;
  }
  .pref-grid {
    display: grid;
    gap: 12px;
  }
  .pref-grid--4 { grid-template-columns: repeat(4, minmax(0, 1fr)); }
  .pref-grid--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }

  .pref-card {
    border: 1px solid rgba(17, 24, 39, 0.10);
    border-radius: 14px;
    background: rgba(255, 255, 255, 0.96);
    padding: 12px;
    text-align: left;
    cursor: pointer;
    transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease, background 0.14s ease;
    &:hover {
      transform: translateY(-1px);
      border-color: rgba(16, 65, 129, 0.22);
      box-shadow: 0 16px 36px rgba(16, 65, 129, 0.10);
      background: white;
    }
    &.active {
      border-color: rgba(16, 65, 129, 0.55);
      background: rgba(16, 65, 129, 0.06);
      .pref-check { opacity: 0.95; }
    }
  }
  .pref-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 10px;
  }
  .pref-icon {
    width: 32px;
    height: 32px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    color: $primary;
  }
  .pref-icon-img {
    width: 26px;
    height: 26px;
    object-fit: contain;
  }
  .pref-check {
    font-size: 20px;
    opacity: 0.14;
    color: $primary;
  }
  .pref-name { font-size: 15px; font-weight: 900; color: $text-primary; margin-bottom: 6px; }
  .pref-desc { font-size: 12px; color: $text-regular; line-height: 1.5; }

  .role-card--pref {
    width: 100%;
    border: 1px solid rgba(17, 24, 39, 0.10);
    border-radius: 14px;
    background: rgba(255, 255, 255, 0.96);
    padding: 12px 14px;
    text-align: left;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 10px;
    transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease, background 0.14s ease;
    &:hover {
      transform: translateY(-1px);
      border-color: rgba(16, 65, 129, 0.22);
      box-shadow: 0 16px 36px rgba(16, 65, 129, 0.10);
      background: white;
    }
    &:active {
      transform: translateY(0);
    }
    .role-icon {
      width: 34px;
      height: 34px;
      border-radius: 12px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: rgba(16, 65, 129, 0.08);
      color: $primary;
      font-size: 20px;
      flex-shrink: 0;
    }
    .role-name {
      font-weight: 900;
      color: $text-primary;
      font-size: 14px;
      letter-spacing: -0.01em;
    }
    .role-radio {
      margin-left: auto;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 18px;
      height: 18px;
    }
    .dot {
      width: 14px;
      height: 14px;
      border-radius: 999px;
      border: 2px solid rgba(16, 65, 129, 0.35);
      display: inline-block;
      position: relative;
      transition: border-color 0.14s ease, background 0.14s ease;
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
    &.active {
      border-color: rgba(16, 65, 129, 0.55);
      background: rgba(16, 65, 129, 0.06);
      .role-icon {
        background: rgba(16, 65, 129, 0.12);
      }
    }
  }

  .pref-actions {
    margin-top: 16px;
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .pref-save-btn {
    height: 40px;
    padding: 0 18px;
    border-radius: 12px;
    border: none;
    cursor: pointer;
    font-size: 14px;
    font-weight: 900;
    color: white;
    background: linear-gradient(180deg, rgba(16, 65, 129, 1) 0%, rgba(12, 45, 92, 1) 100%);
    box-shadow: 0 14px 28px rgba(16, 65, 129, 0.18);
    transition: transform 0.12s ease, opacity 0.12s ease, box-shadow 0.12s ease;
    &:hover:not(:disabled) {
      opacity: 0.95;
      box-shadow: 0 18px 34px rgba(16, 65, 129, 0.22);
    }
    &:active:not(:disabled) {
      transform: scale(0.98);
    }
    &:disabled {
      opacity: 0.55;
      cursor: not-allowed;
      box-shadow: none;
    }
  }
  .pref-hint {
    color: $text-secondary;
    font-size: 12px;
    line-height: 1.4;
  }

  @media (max-width: 1040px) {
    .pref-grid--4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .pref-grid--3 { grid-template-columns: 1fr; }
  }

  .avatar-section {
    display: flex;
    align-items: center;
    gap: 24px;

    .avatar {
      width: 80px;
      height: 80px;
      border-radius: 50%;
      object-fit: cover;
    }

    .upload-btn {
      padding: 8px 16px;
      background: transparent;
      border: 1px solid $border-color;
      border-radius: 6px;
      color: $text-regular;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;

      i {
        font-size: 14px;
      }

      &:hover {
        border-color: $primary;
        color: $primary;
      }
    }
  }

  .form-item {
    margin-bottom: 20px;

    label {
      display: block;
      color: $text-regular;
      font-size: 14px;
      margin-bottom: 6px;
    }

    input {
      width: 100%;
      max-width: 400px;
      padding: 10px 12px;
      border: 1px solid $border-color;
      border-radius: 6px;
      font-size: 14px;

      &:focus {
        outline: none;
        border-color: $primary;
      }

      &:disabled {
        background: $bg-gray;
        cursor: not-allowed;
      }
    }

    .form-control {
      display: flex;
      gap: 12px;
      align-items: center;

      input {
        flex: 1;
        max-width: 400px;
      }

      &.readonly {
        input {
          background: $bg-gray;
        }
      }

      .save-btn {
        padding: 10px 20px;
        background: $primary;
        border: none;
        border-radius: 6px;
        color: white;
        font-size: 14px;
        cursor: pointer;

        &:hover {
          background: $primary-dark;
        }
      }

      .badge {
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 12px;

        &.verified {
          background: rgba($success, 0.1);
          color: $success;
        }
      }
    }
  }

  // 修改密码区域的新样式
  .password-with-button {
    display: flex;
    align-items: flex-end;
    gap: 0px;
    
    .password-input-wrapper {
      flex: 1;
      
      input {
        width: 100%;
        max-width: 400px;
      }
    }
    
    .password-submit {
      margin-bottom: 0;  // 移除可能的底部边距
      height: 42px;      // 与输入框高度保持一致
      white-space: nowrap;
      padding: 0 24px;
	  transform: translateX(-270px); // 添加这行，向左移动10像素
    }
  }

  .submit-btn {
    padding: 10px 24px;
    background: $primary;
    border: none;
    border-radius: 6px;
    color: white;
    font-size: 14px;
    cursor: pointer;

    &:hover {
      background: $primary-dark;
    }
  }

  .danger-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px;
    background: rgba($danger, 0.05);
    border-radius: 8px;

    .info {
      h4 {
        color: $danger;
        font-size: 14px;
        font-weight: 600;
        margin-bottom: 4px;
      }

      p {
        color: $text-secondary;
        font-size: 13px;
      }
    }

    .danger-btn {
      padding: 8px 16px;
      background: transparent;
      border: 1px solid $danger;
      border-radius: 6px;
      color: $danger;
      font-size: 13px;
      cursor: pointer;

      &:hover {
        background: $danger;
        color: white;
      }
    }
  }
}

// 手机适配
@media (max-width: 768px) {
  .profile-settings {
    .password-with-button {
      flex-direction: column;
      align-items: stretch;
      
      .password-submit {
        width: 100%;
      }
    }
  }
}
</style>