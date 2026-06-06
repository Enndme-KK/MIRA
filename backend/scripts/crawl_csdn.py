# -*- coding: utf-8 -*-
"""
从 CSDN 抓取与 seed_community_knowledge 主题对应的文章与评论，保存到项目下的 CSDN 文件夹。
使用方式（在 backend 目录下）: python -m scripts.crawl_csdn
可选参数: --max-articles 20  --delay 2  --out-dir ../CSDN

正文默认使用 HTML→Markdown（保留代码块、标题、列表、图片 URL；可选下载图片到 _images/）。
若需旧版纯文本行为: --legacy-plain-text
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import quote_plus, urljoin, urlparse

# 保证 backend 为包根
_backend = Path(__file__).resolve().parent.parent
if str(_backend) not in sys.path:
    sys.path.insert(0, str(_backend))

try:
    import requests
    from bs4 import BeautifulSoup, NavigableString, Tag
except ImportError:
    print("请先安装依赖: pip install requests beautifulsoup4")
    sys.exit(1)


# 与 seed 中社区/题库主题对应的搜索关键词（每个关键词抓取若干篇）
# 当搜索未返回链接时使用的备用文章 URL（与主题对应的可访问文章）
FALLBACK_URLS = [
    "https://blog.csdn.net/parade0393/article/details/145992593",   # Vue3 响应式
    "https://blog.csdn.net/My_wife_QBL/article/details/140120318",  # Vue3 响应式数据原理
    "https://blog.csdn.net/weixin_58540586/article/details/137973306",  # Vue3 响应性
    "https://blog.csdn.net/yuanlong12178/article/details/139188620",    # Vue3 性能
    "https://blog.csdn.net/m0_37946517/article/details/145518586",  # Vue3 核心架构
]

KEYWORDS = [
    "字节跳动前端面经",
    "Vue3响应式原理",
    "Vue3和React",
    "前端学习路线",
    "35岁程序员",
    "TypeScript高级技巧",
    "阿里P7面试题",
    "Node.js性能优化",
    "前端工具推荐",
    "系统设计面试",
    "大厂福利待遇",
    "React18新特性",
    "前端工程化",
    "Vue3响应式详解",
    "二叉树遍历 算法",
    "JavaScript闭包",
    "浏览器渲染原理",
    "React Hooks原理",
]

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": USER_AGENT,
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Referer": "https://www.csdn.net/",
})

# 正文中常见广告/推荐块（class 子串匹配，小写）
_NOISE_CLASS_SUBSTR = (
    "hide-article",
    "recommend-nps",
    "report-box",
    "blog-footer",
    "template-box",
    "related-article",
    "directory-box",
    "hide-box",
)

# 匹配 CSDN 文章详情页 URL（用于从页面中提取）
_ARTICLE_URL_RE = re.compile(
    r"https?://blog\.csdn\.net/([^/]+)/article/details/(\d+)",
    re.I
)


def _sanitize_text(t: str | None) -> str:
    if not t:
        return ""
    return re.sub(r"\s+", " ", t).strip()


def _parse_int(s: str | None) -> int:
    if not s:
        return 0
    m = re.search(r"\d+", s.replace(",", ""))
    return int(m.group(0)) if m else 0


def _article_key_from_url(url: str) -> str:
    m = re.search(r"/article/details/(\d+)", url)
    if m:
        return m.group(1)
    return hashlib.md5(url.encode("utf-8")).hexdigest()[:12]


def _img_effective_src(img: Tag) -> str:
    for attr in ("data-original", "data-src", "src"):
        v = (img.get(attr) or "").strip()
        if v and not v.startswith("data:"):
            return v
    return ""


def _guess_ext(url: str, content_type: str | None) -> str:
    path = urlparse(url).path.lower()
    for ext in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"):
        if path.endswith(ext):
            return ext if ext != ".jpeg" else ".jpg"
    if content_type:
        if "png" in content_type:
            return ".png"
        if "jpeg" in content_type or "jpg" in content_type:
            return ".jpg"
        if "gif" in content_type:
            return ".gif"
        if "webp" in content_type:
            return ".webp"
        if "svg" in content_type:
            return ".svg"
    return ".img"


def _download_image(
    session: requests.Session,
    img_url: str,
    dest: Path,
    referer: str,
) -> bool:
    try:
        if img_url.startswith("//"):
            img_url = "https:" + img_url
        r = session.get(
            img_url,
            timeout=25,
            headers={"Referer": referer, "User-Agent": USER_AGENT},
        )
        r.raise_for_status()
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(r.content)
        return True
    except Exception:
        return False


def _remove_noise(content_root: Tag) -> None:
    to_drop: list[Tag] = []
    for el in content_root.find_all(True):
        if not isinstance(el, Tag):
            continue
        cls = el.get("class") or []
        blob = " ".join(str(c) for c in cls).lower()
        if any(s in blob for s in _NOISE_CLASS_SUBSTR):
            to_drop.append(el)
    for el in to_drop:
        el.decompose()


def _infer_code_lang(pre_or_code: Tag) -> str:
    code = pre_or_code.find("code") if pre_or_code.name == "pre" else pre_or_code
    target = code if code else pre_or_code
    for c in target.get("class") or []:
        cs = str(c).lower()
        if "language-" in cs:
            return cs.split("language-")[-1].split()[0].strip(": ")
        if "lang-" in cs:
            return cs.split("lang-")[-1].split()[0]
    return ""


def _pre_to_fence(pre: Tag) -> str:
    code = pre.find("code")
    text = (code.get_text() if code else pre.get_text()) or ""
    text = text.replace("\r\n", "\n").rstrip()
    lang = _infer_code_lang(pre)
    return "```%s\n%s\n```" % (lang, text)


def _inline_rich_text(el: Tag) -> str:
    """将 p、li 等内部的 code/a/br 转为近似 Markdown。"""
    parts: list[str] = []
    for child in el.children:
        if isinstance(child, NavigableString):
            parts.append(str(child))
        elif isinstance(child, Tag):
            if child.name == "br":
                parts.append("\n")
            elif child.name == "code":
                inner = child.get_text()
                parts.append("`%s`" % inner.replace("`", "\\`"))
            elif child.name == "a" and child.get("href"):
                parts.append("[%s](%s)" % (child.get_text().strip(), child.get("href").strip()))
            elif child.name in ("strong", "b"):
                parts.append("**%s**" % child.get_text().strip())
            elif child.name in ("em", "i"):
                parts.append("*%s*" % child.get_text().strip())
            else:
                parts.append(child.get_text())
        else:
            parts.append("")
    return "".join(parts).strip()


def _convert_img(
    img: Tag,
    *,
    article_url: str,
    image_dir: Path | None,
    image_rel_prefix: str,
    img_counter: list[int],
    download: bool,
    session: requests.Session,
) -> str:
    raw = _img_effective_src(img)
    if not raw:
        return ""
    if raw.startswith("//"):
        raw = "https:" + raw
    alt = (img.get("alt") or "image").strip() or "image"
    if download and image_dir is not None:
        img_counter[0] += 1
        n = img_counter[0]
        ext = _guess_ext(raw, None)
        fname = "%s_%03d%s" % (_article_key_from_url(article_url), n, ext)
        dest = image_dir / fname
        if _download_image(session, raw, dest, referer=article_url):
            rel = "%s/%s" % (image_rel_prefix.rstrip("/"), fname)
            return "![%s](%s)" % (alt, rel)
    return "![%s](%s)" % (alt, raw)


def _convert_children(
    node: Tag,
    *,
    article_url: str,
    image_dir: Path | None,
    image_rel_prefix: str,
    img_counter: list[int],
    download_images: bool,
    session: requests.Session,
    list_depth: int = 0,
) -> list[str]:
    lines: list[str] = []
    for child in node.children:
        if isinstance(child, NavigableString):
            t = str(child).strip()
            if t:
                lines.append(t)
            continue
        if not isinstance(child, Tag):
            continue
        name = child.name.lower()
        if name in ("script", "style", "noscript"):
            continue

        if name == "pre":
            fence = _pre_to_fence(child)
            if fence.strip("` \n"):
                lines.append(fence)
            continue

        if name in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(name[1])
            text = _sanitize_text(child.get_text()) or child.get_text().strip()
            lines.append("%s %s" % ("#" * level, text))
            lines.append("")
            continue

        if name == "blockquote":
            inner = _convert_children(
                child,
                article_url=article_url,
                image_dir=image_dir,
                image_rel_prefix=image_rel_prefix,
                img_counter=img_counter,
                download_images=download_images,
                session=session,
                list_depth=list_depth,
            )
            for L in inner:
                if L.strip():
                    lines.extend("> %s" % x for x in L.split("\n"))
            lines.append("")
            continue

        if name == "ul":
            for li in child.find_all("li", recursive=False):
                inner = _convert_children(
                    li,
                    article_url=article_url,
                    image_dir=image_dir,
                    image_rel_prefix=image_rel_prefix,
                    img_counter=img_counter,
                    download_images=download_images,
                    session=session,
                    list_depth=list_depth + 1,
                )
                body = _inline_rich_text(li) if li.find("p") is None else "\n".join(x for x in inner if x).strip()
                if not body.strip():
                    body = "\n".join(x for x in inner if x).strip()
                indent = "  " * list_depth
                lines.append("%s- %s" % (indent, body.replace("\n", "\n%s  " % indent)))
            lines.append("")
            continue

        if name == "ol":
            for idx, li in enumerate(child.find_all("li", recursive=False), start=1):
                inner = _convert_children(
                    li,
                    article_url=article_url,
                    image_dir=image_dir,
                    image_rel_prefix=image_rel_prefix,
                    img_counter=img_counter,
                    download_images=download_images,
                    session=session,
                    list_depth=list_depth + 1,
                )
                body = _inline_rich_text(li) if li.find("p") is None else "\n".join(x for x in inner if x).strip()
                if not body.strip():
                    body = "\n".join(x for x in inner if x).strip()
                indent = "  " * list_depth
                lines.append("%s%d. %s" % (indent, idx, body.replace("\n", "\n%s   " % indent)))
            lines.append("")
            continue

        if name == "img":
            md = _convert_img(
                child,
                article_url=article_url,
                image_dir=image_dir,
                image_rel_prefix=image_rel_prefix,
                img_counter=img_counter,
                download=download_images,
                session=session,
            )
            if md:
                lines.append(md)
                lines.append("")
            continue

        if name == "p":
            if child.find("pre"):
                lines.extend(
                    _convert_children(
                        child,
                        article_url=article_url,
                        image_dir=image_dir,
                        image_rel_prefix=image_rel_prefix,
                        img_counter=img_counter,
                        download_images=download_images,
                        session=session,
                        list_depth=list_depth,
                    )
                )
            else:
                line = _inline_rich_text(child)
                if line:
                    lines.append(line)
                    lines.append("")
            continue

        if name == "div":
            lines.extend(
                _convert_children(
                    child,
                    article_url=article_url,
                    image_dir=image_dir,
                    image_rel_prefix=image_rel_prefix,
                    img_counter=img_counter,
                    download_images=download_images,
                    session=session,
                    list_depth=list_depth,
                )
            )
            continue

        if name == "table":
            lines.append(child.get_text("\n", strip=True))
            lines.append("")
            continue

        # 其它块级：递归
        if child.find_all(["p", "pre", "h1", "h2", "h3", "h4", "ul", "ol", "img"], recursive=False):
            lines.extend(
                _convert_children(
                    child,
                    article_url=article_url,
                    image_dir=image_dir,
                    image_rel_prefix=image_rel_prefix,
                    img_counter=img_counter,
                    download_images=download_images,
                    session=session,
                    list_depth=list_depth,
                )
            )
        else:
            t = _inline_rich_text(child) if child.name in ("span", "section", "article") else ""
            if not t:
                t = child.get_text(separator="\n", strip=True)
            if t:
                lines.append(t)
                lines.append("")

    return lines


def content_views_to_markdown(
    content_node: Tag,
    *,
    article_url: str,
    images_parent: Path | None = None,
    download_images: bool = False,
    session: requests.Session | None = None,
) -> str:
    """
    将 CSDN #content_views 转为 Markdown。
    images_parent: 输出根目录（如 CSDN/），图片写入 images_parent/_images/，MD 内为相对路径 _images/xxx。
    """
    root = content_node
    for tag in root.find_all(["script", "style"]):
        tag.decompose()
    _remove_noise(root)

    image_dir: Path | None = None
    rel_prefix = "_images"
    if download_images and images_parent is not None:
        image_dir = images_parent / "_images"
        image_dir.mkdir(parents=True, exist_ok=True)

    sess = session or SESSION
    img_counter = [0]
    lines = _convert_children(
        root,
        article_url=article_url,
        image_dir=image_dir,
        image_rel_prefix=rel_prefix,
        img_counter=img_counter,
        download_images=download_images,
        session=sess,
    )
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text


def _content_quality_hint(md: str) -> dict:
    """简单质量提示：代码围栏数量、疑似碎行率。"""
    fences = len(re.findall(r"^```", md, re.M))
    lines = [L for L in md.splitlines() if L.strip()]
    if not lines:
        return {"fences": fences, "fragment_score": 1.0, "note": "empty"}
    short = sum(1 for L in lines if len(L.strip()) <= 2)
    frag = short / max(len(lines), 1)
    return {
        "fences": fences,
        "line_count": len(lines),
        "fragment_score": round(frag, 3),
        "note": "fragment_score 高表示可能仍像一词一行，需检查页面结构",
    }


def _extract_article_urls(html: str, base_url: str, max_results: int) -> list[str]:
    """从 HTML 中提取不重复的文章详情 URL。"""
    seen = set()
    urls = []
    for m in _ARTICLE_URL_RE.finditer(html):
        user, aid = m.group(1), m.group(2)
        full = "https://blog.csdn.net/%s/article/details/%s" % (user, aid)
        if full not in seen:
            seen.add(full)
            urls.append(full)
            if len(urls) >= max_results:
                break
    return urls


def search_article_urls(keyword: str, max_results: int = 5) -> list[str]:
    """通过 CSDN 搜索获取文章详情页 URL 列表。"""
    urls = []
    for search_url in [
        "https://so.csdn.net/so/search/s.do?q=%s&t=blog" % quote_plus(keyword),
        "https://so.csdn.net/so/search?q=" + quote_plus(keyword),
    ]:
        if len(urls) >= max_results:
            break
        try:
            r = SESSION.get(search_url, timeout=15)
            r.raise_for_status()
            r.encoding = r.apparent_encoding or "utf-8"
            html = r.text
            soup = BeautifulSoup(html, "html.parser")
            for a in soup.find_all("a", href=True):
                href = a.get("href", "")
                full = urljoin(search_url, href)
                m = _ARTICLE_URL_RE.search(full)
                if m:
                    u = "https://blog.csdn.net/%s/article/details/%s" % (m.group(1), m.group(2))
                    if u not in urls:
                        urls.append(u)
                        if len(urls) >= max_results:
                            break
            if not urls:
                urls = _extract_article_urls(html, search_url, max_results)
        except Exception as e:
            print("  搜索失败 %s: %s" % (keyword, e))
    return urls[:max_results]


def fetch_article_detail(
    url: str,
    *,
    legacy_plain_text: bool = False,
    download_images: bool = False,
    output_dir: Path | None = None,
) -> dict | None:
    """抓取单篇文章详情：标题、作者、正文（默认 Markdown）、时间、阅读量等。"""
    try:
        r = SESSION.get(url, timeout=15)
        r.raise_for_status()
        r.encoding = r.apparent_encoding or "utf-8"
        soup = BeautifulSoup(r.text, "html.parser")

        title = ""
        t = soup.find("h1", class_="title-article") or soup.find("h1", id="articleContentId")
        if t:
            title = _sanitize_text(t.get_text())

        author = ""
        a_tag = soup.find("a", class_="follow-nickName") or soup.find("span", class_="name")
        if a_tag:
            author = _sanitize_text(a_tag.get_text())
        if not author:
            for m in soup.find_all("meta", attrs={"name": "author"}):
                if m.get("content"):
                    author = _sanitize_text(m.get("content"))
                    break
        if not author:
            author = "CSDN用户"

        content_node = soup.find("div", id="content_views") or soup.find("div", id="article_content")
        content = ""
        quality: dict = {}
        if content_node:
            if legacy_plain_text:
                cn = content_node
                for tag in cn.find_all(["script", "style"]):
                    tag.decompose()
                content = cn.get_text(separator="\n", strip=True)
                content = re.sub(r"\n{3,}", "\n\n", content)
            else:
                imgs_root = output_dir if output_dir is not None else _backend.parent / "CSDN"
                content = content_views_to_markdown(
                    content_node,
                    article_url=url,
                    images_parent=imgs_root,
                    download_images=download_images,
                    session=SESSION,
                )
                quality = _content_quality_hint(content)

        if not content and title:
            content = "(正文解析失败，请查看原文: %s)" % url

        summary = (content[:300] + "...") if len(content) > 300 else content

        time_str = ""
        for cls in ("time", "publish-time", "date"):
            el = soup.find(class_=re.compile(cls))
            if el:
                time_str = _sanitize_text(el.get_text())
                break

        views = 0
        for el in soup.find_all(string=re.compile(r"阅读|访问|阅读数")):
            parent = el.parent
            if parent:
                views = _parse_int(parent.get_text()) or _parse_int(str(el))
                if views:
                    break
        if views == 0:
            for span in soup.find_all("span", class_=re.compile(r"read|count|view")):
                views = _parse_int(span.get_text())
                if views:
                    break

        comments = 0
        for el in soup.find_all(string=re.compile(r"评论")):
            parent = el.parent
            if parent:
                comments = _parse_int(parent.get_text())
                if comments:
                    break

        out = {
            "source_url": url,
            "title": title or "(无标题)",
            "author": author,
            "content": content,
            "summary": summary,
            "views": views,
            "likes": 0,
            "comments": comments,
            "time_str": time_str,
            "crawled_at": datetime.now().isoformat(),
        }
        if quality:
            out["content_quality"] = quality
        return out
    except Exception as e:
        print("  抓取失败 %s: %s" % (url[:60], e))
        return None


def fetch_comments_for_article(article_url: str, max_comments: int = 20) -> list[dict]:
    """尝试获取文章下的评论（CSDN 评论常为异步加载，可能取不到）。"""
    replies = []
    try:
        r = SESSION.get(article_url, timeout=15)
        r.encoding = r.apparent_encoding or "utf-8"
        soup = BeautifulSoup(r.text, "html.parser")
        comment_block = soup.find("div", id="comment") or soup.find("div", class_=re.compile("comment"))
        if comment_block:
            for item in comment_block.find_all("div", class_=re.compile("comment-item|reply")):
                author_el = item.find(class_=re.compile("name|user|author"))
                content_el = item.find(class_=re.compile("content|text|desc"))
                if content_el:
                    replies.append({
                        "author": _sanitize_text(author_el.get_text()) if author_el else "匿名",
                        "content": _sanitize_text(content_el.get_text()),
                    })
                if len(replies) >= max_comments:
                    break
    except Exception:
        pass
    return replies


def save_to_folder(articles: list[dict], output_dir: Path, save_md: bool = True) -> None:
    """将抓取结果写入 CSDN 目录：汇总 JSON + 每篇可选 MD。"""
    output_dir.mkdir(parents=True, exist_ok=True)

    out = {
        "crawled_at": datetime.now().isoformat(),
        "total": len(articles),
        "articles": articles,
    }
    json_path = output_dir / "articles.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("已保存: %s" % json_path)

    if save_md:
        for i, a in enumerate(articles):
            safe_title = re.sub(r'[\\/:*?"<>|]', "_", a.get("title", "")[:50])
            md_path = output_dir / ("%02d_%s.md" % (i + 1, safe_title))
            with open(md_path, "w", encoding="utf-8") as f:
                f.write("# %s\n\n" % a.get("title", ""))
                f.write("作者: %s  |  来源: %s\n\n" % (a.get("author", ""), a.get("source_url", "")))
                cq = a.get("content_quality")
                if cq:
                    f.write(
                        "<!-- content_quality: fences=%s fragment_score=%s lines=%s -->\n\n"
                        % (cq.get("fences"), cq.get("fragment_score"), cq.get("line_count"))
                    )
                f.write("---\n\n%s\n" % a.get("content", ""))
            print("  已保存: %s" % md_path.name)


def main():
    parser = argparse.ArgumentParser(description="抓取 CSDN 与社区/题库主题对应的文章，保存到 CSDN 文件夹")
    parser.add_argument("--max-articles", type=int, default=15, help="每关键词最多抓取文章数")
    parser.add_argument("--max-total", type=int, default=30, help="总共最多抓取文章数")
    parser.add_argument("--delay", type=float, default=2.0, help="请求间隔秒数")
    parser.add_argument("--out-dir", type=str, default=None, help="输出目录，默认项目根目录下 CSDN")
    parser.add_argument("--no-md", action="store_true", help="不生成每篇的 .md 文件")
    parser.add_argument("--fallback-only", action="store_true", help="仅抓取备用 URL（跳过搜索，适合搜索无结果时）")
    parser.add_argument(
        "--legacy-plain-text",
        action="store_true",
        help="正文使用旧版整段 get_text（易产生一词一行，仅用于对比）",
    )
    parser.add_argument(
        "--download-images",
        action="store_true",
        help="将正文图片下载到 输出目录/_images/，MD 中使用相对路径 _images/xxx",
    )
    parser.add_argument("-i", "--interactive", action="store_true", help="交互模式：在终端输入搜索内容后再爬取")
    parser.add_argument("query", nargs="*", help="直接传入搜索关键词（与 -i 二选一）")
    args = parser.parse_args()

    if args.out_dir:
        output_dir = Path(args.out_dir)
    else:
        output_dir = _backend.parent / "CSDN"

    if args.interactive:
        try:
            raw = input("请输入搜索内容（将按此关键词在 CSDN 搜索并爬取）: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n已取消")
            return
        keywords = [raw] if raw else KEYWORDS
        if not raw:
            print("未输入内容，使用内置关键词列表。")
    elif args.query:
        keywords = [" ".join(args.query)]
    else:
        keywords = KEYWORDS

    print("输出目录: %s" % output_dir.resolve())
    seen_urls = set()
    articles = []

    def grab(url: str) -> None:
        detail = fetch_article_detail(
            url,
            legacy_plain_text=args.legacy_plain_text,
            download_images=args.download_images,
            output_dir=output_dir,
        )
        time.sleep(args.delay)
        if detail:
            detail["replies"] = fetch_comments_for_article(url)
            articles.append(detail)
            print("  已抓取: %s" % detail.get("title", "")[:50])

    if args.fallback_only:
        print("仅使用备用 URL 抓取（共 %d 个）" % len(FALLBACK_URLS))
        for url in FALLBACK_URLS:
            if len(articles) >= args.max_total:
                break
            if url in seen_urls:
                continue
            seen_urls.add(url)
            grab(url)
        if articles:
            save_to_folder(articles, output_dir, save_md=not args.no_md)
            print("完成，共 %d 篇，已保存到 %s" % (len(articles), output_dir.resolve()))
        else:
            print("备用 URL 全部抓取失败，请检查网络。")
        return

    if len(keywords) == 1:
        print("搜索关键词: 「%s」" % keywords[0])
    else:
        print("搜索关键词共 %d 个: %s" % (len(keywords), "、".join(keywords[:5]) + (" ..." if len(keywords) > 5 else "")))
    for kw in keywords:
        if len(articles) >= args.max_total:
            break
        per_keyword = min(args.max_articles, args.max_total - len(articles))
        if per_keyword <= 0:
            break
        print("搜索: %s" % kw)
        want = min(10 if len(keywords) == 1 else 3, per_keyword)
        urls = search_article_urls(kw, max_results=want)
        time.sleep(args.delay)
        for url in urls:
            if url in seen_urls:
                continue
            if len(articles) >= args.max_total:
                break
            seen_urls.add(url)
            grab(url)
        time.sleep(args.delay)

    if not articles and FALLBACK_URLS:
        print("搜索未得到结果，尝试备用 URL...")
        for url in FALLBACK_URLS:
            if len(articles) >= args.max_total:
                break
            if url in seen_urls:
                continue
            seen_urls.add(url)
            grab(url)
    if not articles:
        print("未抓取到任何文章，请检查网络或 CSDN 页面结构是否变化。")
        return
    save_to_folder(articles, output_dir, save_md=not args.no_md)
    print("完成，共 %d 篇，已保存到 %s" % (len(articles), output_dir.resolve()))


if __name__ == "__main__":
    main()
