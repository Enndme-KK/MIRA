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
      try { updateUser(null) } catch (_) {}
      throw new Error('请先登录')
    }
    throw new Error(data.error || `Request failed: ${res.status}`)
  }
  return data
}

export async function fetchFavorites(params = {}) {
  const query = new URLSearchParams(
    Object.entries(params)
      .filter(([, v]) => v !== undefined && v !== null && String(v) !== '')
      .map(([k, v]) => [k, String(v)])
  ).toString()
  return request(`/content/favorites${query ? `?${query}` : ''}`)
}

export async function favoriteExists(type, targetId) {
  const query = new URLSearchParams({ type: String(type || ''), target_id: String(targetId || '') }).toString()
  return request(`/content/favorites/exists?${query}`)
}

export async function addFavorite(type, targetId) {
  return request('/content/favorites', {
    method: 'POST',
    body: JSON.stringify({ type, target_id: targetId })
  })
}

export async function removeFavorite(type, targetId) {
  const query = new URLSearchParams({ type: String(type || ''), target_id: String(targetId || '') }).toString()
  return request(`/content/favorites?${query}`, { method: 'DELETE' })
}

