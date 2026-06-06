import MarkdownIt from 'markdown-it'
import DOMPurify from 'dompurify'
import hljs from 'highlight.js'

const md = new MarkdownIt({
  html: false,
  linkify: true,
  breaks: true,
  highlight(code, lang) {
    if (lang && hljs.getLanguage(lang)) {
      try {
        return `<pre class="hljs"><code>${hljs.highlight(code, { language: lang }).value}</code></pre>`
      } catch (_) {
        // ignore
      }
    }
    return `<pre class="hljs"><code>${md.utils.escapeHtml(code)}</code></pre>`
  }
})

function stripWeChatCssGarbage(raw) {
  // 一些抓取内容会把整段 CSS 以纯文本拼进正文（常见：body { ... } ._page_content { ... } 等）
  // 这里仅在“看起来像 CSS 且出现位置靠前”时做裁剪，避免误伤正常代码块。
  const headLimit = 9000
  const head = raw.slice(0, headLimit)
  const tail = raw.slice(headLimit)

  const looksLikeWeChatCss =
    /(?:^|\s)(?:body|blockquote|img|section|a)\s*\{/.test(head) ||
    /(?:^|\s)\._(?:page_content|meta|nick_name|copyright)\s*\{/.test(head) ||
    /font-family\s*:/.test(head)

  if (!looksLikeWeChatCss) return raw

  // 只清理头部中的“选择器 { ... }”样式规则
  const cleanedHead = head.replace(
    /(^|\n)\s*(?:body|blockquote|img|section|a|table|pre|code|p|h[1-6]|ul|ol|li|span|div|header|footer|\.[\w-]+|#[\w-]+)\s*\{[^}]*\}\s*/g,
    '$1'
  )

  return cleanedHead + tail
}

function stripImages(raw) {
  // 过滤 markdown 图片、html img、以及 data:image 超长内联图（常见 svg）
  let out = raw
  out = out.replace(/!\[[^\]]*?\]\((?:[^)]+)\)/g, '')
  out = out.replace(/<img\b[^>]*?>/gi, '')
  out = out.replace(/\(data:image\/[^\s)]+?\)/gi, '')
  out = out.replace(/^!\[[^\]]*?\]\s*$/gm, '')
  out = out.replace(/^\s*data:image\/[^\s]+.*$/gim, '')
  return out
}

function stripWeChatEncodedSvgNoise(raw) {
  // 微信抓取内容里经常把 SVG/图标以 URL 编码形式塞进正文（%3Csvg ...），非常长且不可读
  return String(raw ?? '')
    .split(/\r?\n/)
    .filter((line) => {
      const s = line.trim()
      if (!s) return true
      if (/%3C(?:svg|path|g|rect|circle|line|polyline|polygon)\b/i.test(s)) return false
      if (/xmlns=|viewBox=|stroke-linecap=|stroke-linejoin=|fill=\\?%23/i.test(s) && s.length > 120) return false
      if (/^!\[\]\(data:image\/svg\+xml/i.test(s)) return false
      return true
    })
    .join('\n')
}

function stripWeChatCssInlineLines(raw) {
  // 还有一种是：整段 CSS 被拼到“同一行正文”里（包含大量 : ; { } 等）
  // 用“像 CSS 的特征”直接按行丢弃（仅对超长行触发，尽量不误杀正常文本）
  const cssTokens = /(margin|padding|outline|font-family|font-size|line-height|word-break|text-size-adjust|hyphens|border|background|rgba\(|display|position|flex|justify-content|align-items)\s*:/i
  return String(raw ?? '')
    .split(/\r?\n/)
    .filter((line) => {
      const s = line.trim()
      if (!s) return true
      const isVeryLong = s.length > 180
      const looksLikeCss = cssTokens.test(s) && /[{};]/.test(s)
      // 典型：开头出现 “标题 { margin:0; ... } body { ... } ...”
      if (isVeryLong && looksLikeCss) return false
      // 也常见整行几乎全是 “;” “:” “{” “}”
      const punctRatio = (s.match(/[;:{}]/g)?.length || 0) / s.length
      if (s.length > 260 && punctRatio > 0.08 && cssTokens.test(s)) return false
      return true
    })
    .join('\n')
}

function stripBoilerplateBlocks(raw) {
  // 过滤“原文地址/来源/公众号”等整段块（不只尾巴）
  const lines = String(raw ?? '').split(/\r?\n/)
  const out = []
  for (let i = 0; i < lines.length; i++) {
    const s = lines[i].trim()
    if (!s) {
      out.push(lines[i])
      continue
    }

    // 原文地址：后面通常跟一个链接，整段都不展示
    if (/^(原文地址|原文链接|来源)\s*[:：]/.test(s)) {
      continue
    }
    // 单独一行微信链接，也去掉
    if (/^https?:\/\/\S+$/i.test(s) && /mp\.weixin\.qq\.com/i.test(s)) {
      continue
    }
    // 一些“阅读 赞 分享”之类也常跟编码 SVG 垃圾
    if (/^(阅读|赞|分享)\b/.test(s) && /%3C/i.test(s)) {
      continue
    }

    out.push(lines[i])
  }
  return out.join('\n')
}

function stripTrailingBoilerplate(raw) {
  // 常见尾巴：原文链接/公众号/转载声明等，尽量只删“非常像尾注”的行
  const lines = String(raw ?? '').split(/\r?\n/)
  while (lines.length) {
    const s = lines[lines.length - 1].trim()
    if (!s) {
      lines.pop()
      continue
    }
    if (
      /^原文\b/.test(s) ||
      /^原文链接\b/.test(s) ||
      /^来源\b/.test(s) ||
      /微信公众号/.test(s) ||
      /未能在公众号内引用/.test(s)
    ) {
      lines.pop()
      continue
    }
    // 结尾只有一个裸链接时（尤其是 mp.weixin.qq.com），通常也是尾注
    if (/^(https?:\/\/\S+)$/.test(s) && /mp\.weixin\.qq\.com|mp\.weixin\.qq\.com\/s\//.test(s)) {
      lines.pop()
      continue
    }
    break
  }
  return lines.join('\n')
}

function normalizeWhitespace(raw) {
  return String(raw ?? '')
    .replace(/\r\n/g, '\n')
    .replace(/\n{4,}/g, '\n\n\n')
    .trim()
}

export function sanitizeMarkdownText(input, options = {}) {
  const { removeImages = true } = options

  let raw = String(input ?? '')
  raw = stripWeChatCssGarbage(raw)
  raw = stripWeChatCssInlineLines(raw)
  raw = stripWeChatEncodedSvgNoise(raw)
  raw = stripBoilerplateBlocks(raw)
  raw = stripTrailingBoilerplate(raw)
  if (removeImages) raw = stripImages(raw)
  raw = normalizeWhitespace(raw)
  return raw
}

export function renderMarkdownToHtml(input, options = {}) {
  const { removeImages = true } = options

  const raw = sanitizeMarkdownText(input, { removeImages })

  const html = md.render(raw)
  return DOMPurify.sanitize(html, {
    USE_PROFILES: { html: true }
  })
}

