import { getStoredAuthToken } from '@/shared/data.js'

const API_BASE = import.meta.env.VITE_API_BASE || '/api'

async function adminRequest(path, options = {}) {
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
    throw new Error(data.error || `Request failed: ${res.status}`)
  }
  return data
}

export function fetchAdminOverview() {
  return adminRequest('/admin/overview')
}

export function fetchAdminDailyMetrics(days = 7) {
  const q = new URLSearchParams({ days: String(days) }).toString()
  return adminRequest(`/admin/metrics/daily?${q}`)
}

export function fetchAdminUsers(page = 1, pageSize = 20) {
  const q = new URLSearchParams({ page: String(page), page_size: String(pageSize) }).toString()
  return adminRequest(`/admin/users?${q}`)
}

export function fetchAdminSystem() {
  return adminRequest('/admin/system')
}

export function fetchAdminEvents(limit = 50) {
  const q = new URLSearchParams({ limit: String(limit) }).toString()
  return adminRequest(`/admin/events?${q}`)
}
