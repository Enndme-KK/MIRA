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
  if (!res.ok) throw new Error(data.error || `Request failed: ${res.status}`)
  return data
}

export async function fetchCommunityPosts(params = {}) {
  const query = new URLSearchParams(
    Object.entries(params)
      .filter(([, v]) => v !== undefined && v !== null && String(v) !== '')
      .map(([k, v]) => [k, String(v)])
  ).toString()
  return request(`/content/community/posts${query ? `?${query}` : ''}`)
}

export async function fetchCommunityPostDetail(postId) {
  return request(`/content/community/posts/${encodeURIComponent(postId)}`)
}

export async function fetchKnowledgeArticles(params = {}) {
  const query = new URLSearchParams(
    Object.entries(params)
      .filter(([, v]) => v !== undefined && v !== null && String(v) !== '')
      .map(([k, v]) => [k, String(v)])
  ).toString()
  return request(`/content/knowledge/articles${query ? `?${query}` : ''}`)
}

export async function fetchKnowledgeArticleDetail(articleId) {
  return request(`/content/knowledge/articles/${encodeURIComponent(articleId)}`)
}

export async function fetchHotContent() {
  return request('/content/hot')
}
