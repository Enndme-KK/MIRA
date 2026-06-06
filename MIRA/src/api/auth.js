const API_BASE = import.meta.env.VITE_API_BASE || '/api'

async function request(path, options = {}) {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers || {})
    },
    ...options
  })
  const data = await res.json().catch(() => ({}))
  if (!res.ok) {
    const err = new Error(data.error || `Request failed: ${res.status}`)
    err.status = res.status
    err.payload = data
    throw err
  }
  return data
}

export async function register(payload) {
  return request('/auth/register', {
    method: 'POST',
    body: JSON.stringify(payload)
  })
}

export async function login(payload) {
  return request('/auth/login', {
    method: 'POST',
    body: JSON.stringify(payload)
  })
}

export async function me(token) {
  return request('/auth/me', {
    method: 'GET',
    headers: token ? { Authorization: `Bearer ${token}` } : {}
  })
}

export async function deleteAccount(token) {
  return request('/auth/account', {
    method: 'DELETE',
    headers: token ? { Authorization: `Bearer ${token}` } : {}
  })
}
