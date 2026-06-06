import { getStoredAuthToken } from '@/shared/data.js'

const API_BASE = import.meta.env.VITE_API_BASE || '/api'

export async function pingActivity() {
  const token = getStoredAuthToken()
  const res = await fetch(`${API_BASE}/activity/ping`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {})
    }
  })
  const data = await res.json().catch(() => ({}))
  if (!res.ok) throw new Error(data.error || `Request failed: ${res.status}`)
  return data
}
