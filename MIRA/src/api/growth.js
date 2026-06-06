import { getStoredAuthToken, updateUser } from '@/shared/data.js'

const API_BASE = import.meta.env.VITE_API_BASE || '/api'

async function request(path, options = {}) {
  const token = getStoredAuthToken()
  const res = await fetch(`${API_BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...(options.headers || {})
    },
    ...options
  })
  const data = await res.json().catch(() => ({}))
  if (!res.ok) {
    if (res.status === 401) {
      try {
        updateUser(null)
      } catch (_) {}
      throw new Error('请先登录')
    }
    throw new Error(data.error || `Request failed: ${res.status}`)
  }
  return data
}

export async function fetchGrowthTrajectory({ days = 30 } = {}) {
  const query = new URLSearchParams({ days: String(days) }).toString()
  return request(`/growth/trajectory?${query}`)
}

