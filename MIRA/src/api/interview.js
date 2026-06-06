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

export const createSessionId = (prefix = 'sess') => `${prefix}-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`

export async function chatInterview(payload) {
  return request('/interview/chat', {
    method: 'POST',
    body: JSON.stringify(payload)
  })
}

export async function extendInterview(sessionId, count = 6) {
  return request('/interview/extend', {
    method: 'POST',
    body: JSON.stringify({ session_id: sessionId, count })
  })
}

export async function endInterviewSession(sessionId) {
  return request('/interview/end', {
    method: 'POST',
    body: JSON.stringify({ session_id: sessionId })
  })
}

export async function finalizeInterview(payload) {
  return request('/evaluation/final', {
    method: 'POST',
    body: JSON.stringify(payload)
  })
}

export async function transcribeInterviewAudio(payload) {
  return request('/asr/rtasr', {
    method: 'POST',
    body: JSON.stringify(payload)
  })
}

export async function fetchAliyunRealtimeAsrToken() {
  return request('/asr/aliyun/token', {
    method: 'GET'
  })
}

/**
 * 后端 created_at 为 UTC（ISO）；按用户本机时区拆成列表展示用的 date / time。
 */
export function localDateTimeFromUtcIso(iso, fallbackDate, fallbackTime) {
  if (!iso) return { date: fallbackDate, time: fallbackTime }
  const d = new Date(iso)
  if (Number.isNaN(d.getTime())) return { date: fallbackDate, time: fallbackTime }
  const pad = (n) => String(n).padStart(2, '0')
  return {
    date: `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`,
    time: `${pad(d.getHours())}:${pad(d.getMinutes())}`
  }
}

/** 与面试记录卡片右上角一致：YYYY-MM-DD HH:mm（本机时区，由 UTC ISO 换算） */
export function formatInterviewListDateTime(iso) {
  if (!iso) return ''
  const { date, time } = localDateTimeFromUtcIso(iso)
  if (!date) return String(iso)
  return `${date} ${time}`
}

export async function fetchInterviewRecords(limit = 50) {
  const query = new URLSearchParams({ limit: String(limit) }).toString()
  return request(`/interview/records?${query}`)
}

export async function deleteInterviewRecord(sessionId) {
  return request(`/interview/records/${encodeURIComponent(sessionId)}`, {
    method: 'DELETE'
  })
}

