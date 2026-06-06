import { createRouter, createWebHistory } from 'vue-router'
import { hasStoredAuthUser, parseStoredUser, isUserOnboarded } from '@/shared/data.js'

// 首页
import Home from '@/views/Home/index.vue'
// 社区、题库 使用静态导入，避免懒加载导致与社区混用同一页
import Community from '@/views/Community/index.vue'
import Knowledge from '@/views/Knowledge/index.vue'

// 定义路由规则
const routes = [
  {
    path: '/',
    name: 'home',
    component: Home,
    meta: { title: '首页 - MIRA模拟面试' } 
  },
  {
    path: '/community',
    name: 'community',
    component: Community,
    meta: { title: '社区 - MIRA模拟面试' } 
  },
  {
    path: '/community/post/:id',
    name: 'post-detail',
    component: () => import('@/views/Community/post/[id].vue'),
    meta: { title: '帖子详情 - MIRA模拟面试' } 
  },
  {
    path: '/knowledge',
    name: 'knowledge',
    component: Knowledge,
    meta: { title: '题库 - MIRA模拟面试' } 
  },
  {
    path: '/knowledge/article/:id',
    name: 'knowledge-detail',
    component: () => import('@/views/Knowledge/article/[id].vue'),
    meta: { title: '文章详情 - MIRA模拟面试' } 
  },
  {
    path: '/practice',
    name: 'practice',
    component: () => import('@/views/Practice/index.vue'),
    meta: {
      title: '专项练习 - MIRA模拟面试',
      requiresAuth: true
    }
  },
  {
    path: '/practice/session/:id',
    name: 'practice-session',
    component: () => import('@/views/Practice/session/[id].vue'),
    meta: {
      title: '答题模拟 - MIRA模拟面试',
      requiresAuth: true
    }
  },
  {
    path: '/interview',
    name: 'interview',
    // 模拟面试主页面（选择面试方式）
    component: () => import('@/views/Interview/index.vue'),
    meta: { title: '选择面试方式 - MIRA模拟面试' } 
  },
  {
    path: '/interview/digital-human',
    name: 'digital-human',
    // 数字人面试页面
    component: () => import('@/views/Interview/DigitalHuman/index.vue'),
    meta: { 
      title: '视频面试 - MIRA模拟面试',
      requiresAuth: true  // 需要登录
    }
  },
  {
    path: '/interview/text',
    name: 'text-interview',
    // 文字面试页面
    component: () => import('@/views/Interview/TextInterview/index.vue'),
    meta: { 
      title: '文字面试 - MIRA模拟面试',
      requiresAuth: true  // 需要登录
    }
  },
  {
    path: '/login',
    name: 'login',
    // 登录页
    component: () => import('@/views/Login/index.vue'),
    meta: { title: '登录 - MIRA模拟面试' } 
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('@/views/Register/index.vue'),
    meta: { title: '注册 - MIRA模拟面试' }
  },
  {
    path: '/chat',
    name: 'chat',
    component: () => import('@/views/Chat/index.vue'),
    meta: { 
      title: 'AI助手 - MIRA模拟面试',
      requiresAuth: true  // 需要登录
    }
  },
  {
    path: '/onboarding',
    name: 'onboarding',
    component: () => import('@/views/Onboarding/index.vue'),
    meta: {
      title: '个性化推送 - MIRA模拟面试',
      requiresAuth: true
    }
  },
  // 个人中心
  {
    path: '/profile',
    name: 'profile',
    component: () => import('@/views/Profile/index.vue'),
    meta: { 
      requiresAuth: true,
      title: '个人中心 - MIRA模拟面试' 
    },
    children: [
      {
        path: '',
        redirect: '/profile/posts'
      },
      {
        path: 'posts',
        name: 'ProfilePosts',
        component: () => import('@/views/Profile/posts/index.vue'),
        meta: { title: '我的帖子 - MIRA模拟面试' }
      },
      {
        path: 'favorites',
        name: 'ProfileFavorites',
        component: () => import('@/views/Profile/favorites/index.vue'),
        meta: { title: '我的收藏 - MIRA模拟面试' }
      },
      {
        path: 'interviews',
        name: 'ProfileInterviews',
        component: () => import('@/views/Profile/interviews/index.vue'),
        meta: { title: '面试记录 - MIRA模拟面试' }
      },
      {
        path: 'training',
        name: 'ProfileTraining',
        component: () => import('@/views/Profile/training/index.vue'),
        meta: { title: '专项训练 - MIRA模拟面试' }
      },
      {
        path: 'training/:id',
        name: 'ProfileTrainingDetail',
        component: () => import('@/views/Profile/training/[id].vue'),
        meta: { title: '专项训练详情 - MIRA模拟面试' }
      },
      {
        path: 'growth',
        name: 'ProfileGrowth',
        component: () => import('@/views/Profile/growth/index.vue'),
        meta: { title: '成长轨迹 - MIRA模拟面试' }
      },
      {
        path: 'interviews/:id',
        name: 'InterviewDetail',
        component: () => import('@/views/Profile/interviews/[id].vue'),
        meta: { title: '面试详情 - MIRA模拟面试' }
      },
      {
        path: 'settings',
        name: 'ProfileSettings',
        component: () => import('@/views/Profile/settings/index.vue'),
        meta: { title: '账户设置 - MIRA模拟面试' }
      }
    ]
  },
  {
    path: '/admin',
    component: () => import('@/views/Admin/AdminLayout.vue'),
    meta: {
      requiresAuth: true,
      requiresAdmin: true,
      title: '监管控制台 - MIRA'
    },
    children: [
      { path: '', redirect: '/admin/dashboard' },
      {
        path: 'dashboard',
        name: 'AdminDashboard',
        component: () => import('@/views/Admin/DashboardView.vue'),
        meta: { title: '任务控制 - MIRA监管', requiresAuth: true, requiresAdmin: true }
      },
      {
        path: 'sessions',
        name: 'AdminSessions',
        component: () => import('@/views/Admin/SessionStatusView.vue'),
        meta: { title: '面试会话 - MIRA监管', requiresAuth: true, requiresAdmin: true }
      },
      {
        path: 'system',
        name: 'AdminSystem',
        component: () => import('@/views/Admin/SystemView.vue'),
        meta: { title: '服务实例 - MIRA监管', requiresAuth: true, requiresAdmin: true }
      },
      {
        path: 'analytics',
        name: 'AdminAnalytics',
        component: () => import('@/views/Admin/AnalyticsView.vue'),
        meta: { title: '趋势分析 - MIRA监管', requiresAuth: true, requiresAdmin: true }
      },
      {
        path: 'events',
        name: 'AdminEvents',
        component: () => import('@/views/Admin/EventsView.vue'),
        meta: { title: '平台事件 - MIRA监管', requiresAuth: true, requiresAdmin: true }
      },
      {
        path: 'users',
        name: 'AdminUsers',
        component: () => import('@/views/Admin/UsersView.vue'),
        meta: { title: '用户概览 - MIRA监管', requiresAuth: true, requiresAdmin: true }
      }
    ]
  },
  {
    path: '/admin/forbidden',
    name: 'AdminForbidden',
    component: () => import('@/views/Admin/ForbiddenView.vue'),
    meta: { title: '无权访问 - MIRA' }
  }
]

// 创建路由实例
const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    } else {
      return { top: 0 }
    }
  }
})

// 路由守卫 - 修改网页标题和检查登录状态
router.beforeEach((to, from, next) => {
  // 设置网页标题
  if (to.meta.title) {
    document.title = to.meta.title
  } else {
    document.title = 'MIRA模拟面试'
  }
  
  if (to.meta.requiresAuth) {
    const isLogin = hasStoredAuthUser()

    if (!isLogin) {
      next({
        path: '/login',
        query: { redirect: to.fullPath }
      })
      return
    }

    // 登录后首次引导：未完成偏好设置则先去 onboarding
    if (to.path !== '/onboarding' && !isUserOnboarded()) {
      next({ path: '/onboarding' })
      return
    }

    if (to.meta.requiresAdmin) {
      const u = parseStoredUser()
      const isAdmin = !!u?.is_admin
      if (!isAdmin) {
        next({ name: 'AdminForbidden' })
        return
      }
    }

    next()
    return
  }

  next()
})

export default router