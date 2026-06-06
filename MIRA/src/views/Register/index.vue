<template>
  <div class="register-container">
    <NavBar />
    <div class="container">
      <div class="auth-card">
        <div class="auth-header">
          <h2>注册</h2>
          <p>已有账号？<a href="javascript:;" @click="goLogin">立即登录</a></p>
        </div>

        <form class="auth-form" @submit.prevent="handleRegister">
          <div class="form-group">
            <label>昵称</label>
            <input v-model="registerForm.nickname" type="text" placeholder="请输入昵称" required>
          </div>
          <div class="form-group">
            <label>邮箱</label>
            <input v-model="registerForm.email" type="email" placeholder="请输入邮箱" required>
          </div>
          <div class="form-group">
            <label>密码</label>
            <input v-model="registerForm.password" type="password" placeholder="请输入密码" required>
          </div>
          <div class="form-group">
            <label>确认密码</label>
            <input v-model="registerForm.confirmPassword" type="password" placeholder="请再次输入密码" required>
          </div>

          <div class="form-group captcha-group">
            <label>图灵验证</label>
            <div class="captcha-row">
              <div class="captcha-question">{{ captchaQuestion }}</div>
              <input v-model="captchaAnswer" type="text" placeholder="请输入结果" required>
              <button type="button" class="captcha-refresh" @click="generateCaptcha">刷新</button>
            </div>
          </div>

          <button type="submit" class="submit-btn" :disabled="loading">
            <span v-if="!loading">注册并登录</span>
            <i v-else class="fas fa-spinner fa-spin"></i>
          </button>
        </form>
      </div>
    </div>
    <FooterSection />
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import NavBar from '@/views/Home/components/NavBar.vue'
import FooterSection from '@/views/Home/components/FooterSection.vue'
import { registerUser } from '@/shared/auth.js'
import { updateUser, isUserOnboarded } from '@/shared/data.js'

const router = useRouter()
const loading = ref(false)
const captchaQuestion = ref('')
const captchaAnswer = ref('')
const captchaResult = ref('')

const registerForm = reactive({
  nickname: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const generateCaptcha = () => {
  const a = Math.floor(Math.random() * 9) + 1
  const b = Math.floor(Math.random() * 9) + 1
  captchaQuestion.value = `${a} + ${b} = ?`
  captchaResult.value = String(a + b)
  captchaAnswer.value = ''
}

const goLogin = () => {
  router.push('/login')
}

const handleRegister = async () => {
  if (registerForm.password !== registerForm.confirmPassword) {
    alert('两次输入的密码不一致')
    return
  }
  if (captchaAnswer.value.trim() !== captchaResult.value) {
    alert('图灵验证未通过，请重试')
    generateCaptcha()
    return
  }
  loading.value = true
  try {
    const auth = await registerUser({
      nickname: registerForm.nickname,
      email: registerForm.email,
      password: registerForm.password
    })
    updateUser(auth.user, auth.token)
    router.push(isUserOnboarded() ? '/' : '/onboarding')
  } catch (e) {
    alert(e.message || '注册失败')
    generateCaptcha()
  } finally {
    loading.value = false
  }
}

generateCaptcha()
</script>

<style lang="scss" scoped>
@import '@/styles/var.scss';

.register-container {
  background: $bg-body;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.container {
  width: $container-width;
  margin: 0 auto;
  padding: 40px 0;
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
}

.auth-card {
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 480px;
  padding: 40px;
}

.auth-header {
  text-align: center;
  margin-bottom: 24px;
  h2 { margin-bottom: 8px; }
  a { color: $primary; text-decoration: none; }
}

.auth-form {
  .form-group {
    margin-bottom: 16px;
    label {
      display: block;
      margin-bottom: 8px;
      font-size: 14px;
      color: $text-regular;
    }
    input {
      width: 100%;
      height: 44px;
      border: 1px solid $border-color;
      border-radius: 8px;
      padding: 0 12px;
    }
  }
}

.captcha-row {
  display: grid;
  grid-template-columns: 120px 1fr auto;
  gap: 10px;
  align-items: center;
}

.captcha-question {
  height: 44px;
  border: 1px solid $border-color;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: $bg-gray;
  font-weight: 600;
}

.captcha-refresh {
  height: 44px;
  border: 1px solid $primary;
  background: #ffffff;
  color: $primary;
  border-radius: 8px;
  padding: 0 12px;
  cursor: pointer;
}

.submit-btn {
  width: 100%;
  height: 44px;
  border: none;
  border-radius: 8px;
  color: #ffffff;
  background: $primary;
  cursor: pointer;
}
</style>

