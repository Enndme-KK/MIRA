import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import { initUser, updateUser, getStoredAuthToken, currentUser } from '@/shared/data.js'
import { me } from '@/api/auth.js'
import { pingActivity } from '@/api/activity.js'
import 'highlight.js/styles/github.css'
import '@/styles/markdown.scss'

initUser()

async function refreshUserAndPingLoop() {
  const token = getStoredAuthToken()
  if (!token || !currentUser.value) return
  try {
    const r = await me(token)
    if (r.user) updateUser(r.user, token)
  } catch (e) {
    // token 失效/账号被删除：清理本地登录态并跳转登录
    if (e?.status === 401) {
      updateUser(null)
      router.replace({ path: '/login' }).catch(() => {})
      return
    }
  }
  const tick = () => {
    if (!getStoredAuthToken()) return
    pingActivity().catch(() => {})
  }
  tick()
  setInterval(tick, 60000)
}

refreshUserAndPingLoop()

const app = createApp(App)
app.use(router)
app.mount('#app')