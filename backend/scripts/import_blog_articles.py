# -*- coding: utf-8 -*-
"""
扫描 backend/blog/*.md，按分类规则分流写入 MySQL：
  - 社区：community_posts   （面经分享 / 技术问答 / 求职吐槽 / 资源推荐）
  - 题库：knowledge_articles （八股文 / 算法题 / JavaScript / Vue / React / 网络 / 面经）

每篇文章只进一个表，不重复。

执行：
  cd backend
  python -m scripts.import_blog_articles
"""
# ============================================================
# 分类规则说明（关键词匹配文件名，优先级从上到下，先命中先用）
# ============================================================
# 【题库 knowledge_articles】侧重知识点/八股文/算法：
#   八股文  ← Golang/MySQL/Redis/Linux/操作系统/RPC/消息队列/设计模式/面向对象
#   算法题  ← 算法/数据结构/排序/动态规划/Bellman/SPFA/Floyd/Dijkstra/Prim/最短路
#   Vue     ← vue/pinia/composition
#   React   ← react/hooks
#   JavaScript ← javascript/js/闭包/原型链/异步/promise
#   网络    ← http/tcp/udp/网络协议/浏览器/跨域/三次握手
#   面经    ← 面试题/面经知识（仅知识性的，非经历分享）
#
# 【社区 community_posts】侧重经历/分享/讨论：
#   求职吐槽 ← 年终总结/规划/吐槽/求职/招聘/实习/随笔/感悟/说一些
#   资源推荐 ← Cookbook/书单/教育优惠/学习路线/参考项目/笔记合集
#   技术问答 ← AI/大模型/GPT/Codex/RAG/Agent/LLM/开发实践/帮同学
#   面经分享 ← 大厂/面经/offer/字节/腾讯/阿里/美团/百度/我在上海
# ============================================================
from __future__ import annotations

import re
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

from sqlalchemy import create_engine, inspect, text

_backend = Path(__file__).resolve().parent.parent
if str(_backend) not in sys.path:
    sys.path.insert(0, str(_backend))

from app.core.config import settings


# ------------------------------------------------------------------
# 分类规则：(关键词列表, 目标表, 分类名称)
# 按优先级排列，文件名（小写）命中第一条规则即采用
# ------------------------------------------------------------------
_RULES: list[tuple[list[str], str, str]] = [
    # ---- 题库 knowledge_articles ----
    (["golang", "go语言", "goroutine", "协程同步", "常用库sync", "go并发", "go内存",
      "go参考项目", "beego", "gin框架"],                                     "knowledge", "八股文"),
    (["mysql", "索引", "mvcc", "多版本并发", "主从", "innodb", "慢查询", "最左前缀"],  "knowledge", "八股文"),
    (["redis", "淘汰", "穿透", "雪崩", "击穿", "布隆", "bloom", "rehash", "哈希冲突",
      "redis数据结构"],                                                       "knowledge", "八股文"),
    (["linux", "操作系统", "内存管理", "io多路", "中断", "i_o"],                    "knowledge", "八股文"),
    (["rpc", "消息队列", "rabbitmq", "kafka", "设计模式", "面向对象"],              "knowledge", "八股文"),
    (["每周一问"],                                                             "knowledge", "八股文"),
    (["算法", "bellman", "spfa", "floyd", "dijkstra", "prim",
      "排序", "动态规划", "最短路", "数据结构", "链表", "稀疏矩阵",
      "二叉树", "栈和队列", "顺序表"],                                          "knowledge", "算法题"),
    (["机器学习"],                                                             "knowledge", "算法题"),
    (["vue", "pinia", "composition"],                                         "knowledge", "Vue"),
    (["react", "usestate", "useeffect"],                                      "knowledge", "React"),
    (["javascript", " js ", "闭包", "原型链", "promise"],                      "knowledge", "JavaScript"),
    (["http", "tcp", "udp", "网络协议", "浏览器", "跨域", "三次握手", "四次挥手",
      "time_wait", "网络系统"],                                                "knowledge", "网络"),

    # ---- 社区 community_posts ----
    (["年终总结", "大学规划", "规划", "吐槽", "求职", "招聘", "实习",
      "随笔", "感悟", "说一些", "年度总结", "知乎", "转正"],                      "community", "求职吐槽"),
    (["cookbook", "书单", "教育优惠", "学习路线", "参考项目",
      "笔记合集", "公众号", "猫cookbook", "猫_cookbook"],                       "community", "资源推荐"),
    (["大模型", "chatgpt", "gpt", "codex", "rag", "agent", "llm",
      "ai的", "学ai", "站长_ai", "帮同学", "微信加入", "微信机器人",
      "远程操控", "实验_gpt"],                                                  "community", "技术问答"),
    (["大厂", "offer", "字节", "腾讯", "阿里", "美团", "百度",
      "上海活", "面经分享", "旅游", "打卡"],                                     "community", "面经分享"),
]

# 兜底：无法命中任何规则时的默认目标
_DEFAULT_TARGET = ("community", "技术问答")


def _classify(filename: str) -> tuple[str, str]:
    """返回 (target, category)，target='community'|'knowledge'"""
    name = filename.lower()
    for keywords, target, category in _RULES:
        if any(kw in name for kw in keywords):
            return target, category
    return _DEFAULT_TARGET


def _extract_title(content: str, stem: str) -> str:
    """从 markdown 内容中提取第一个一级标题，兜底用文件名"""
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("# "):
            title = line[2:].strip()
            if title:
                return title
    # 无标题则清理文件名作标题
    return re.sub(r"[_\-]{2,}", " ", stem).strip() or stem


def _extract_text(content: str) -> str:
    """去除 markdown 头部 HTML/CSS 块，返回纯文本正文"""
    lines = content.splitlines()
    # 跳过开头的 HTML/CSS（微信公众号导出格式）
    start = 0
    in_html_head = False
    for i, line in enumerate(lines):
        stripped = line.strip()
        if i == 0 and stripped.startswith("<") and "font-family" in stripped:
            in_html_head = True
        if in_html_head:
            # HTML 头部结束标志：遇到一级标题或 "=====" 分隔
            if stripped.startswith("# ") or stripped.startswith("="):
                start = i
                break
        else:
            start = 0
            break
    return "\n".join(lines[start:]).strip()


def _make_summary(text: str, max_len: int = 500) -> str:
    """截取摘要，去掉 markdown 语法符号"""
    clean = re.sub(r"[#*`>\[\]!\-]{1,3}", "", text)
    clean = re.sub(r"\s+", " ", clean).strip()
    return clean[:max_len]


def _load_md_articles(blog_dir: Path) -> list[dict]:
    articles = []
    for p in sorted(blog_dir.glob("*.md")):
        try:
            raw = p.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        text_body = _extract_text(raw)
        if not text_body:
            continue
        title = _extract_title(raw, p.stem)
        target, category = _classify(p.name)
        articles.append(
            {
                "path": p,
                "title": title,
                "content": text_body,
                "summary": _make_summary(text_body),
                "target": target,
                "category": category,
                "author": "blog-import",
                "views": 0,
                "likes": 0,
                "comments": 0,
            }
        )
    return articles


def _build_insert_sql(table: str, available_cols: set[str], values: dict) -> tuple[str, dict]:
    cols = [k for k in values if k in available_cols]
    placeholders = [f":{k}" for k in cols]
    sql = f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join(placeholders)})"
    return sql, {k: values[k] for k in cols}


def main():
    blog_dir = _backend / "blog"
    if not blog_dir.exists():
        print(f"未找到目录: {blog_dir}")
        return

    articles = _load_md_articles(blog_dir)
    if not articles:
        print("blog 目录下未找到 .md 文件")
        return

    print(f"扫描到 {len(articles)} 篇 markdown 文章")

    engine = create_engine(settings.sqlalchemy_database_uri, pool_pre_ping=True)
    inspector = inspect(engine)
    table_names = set(inspector.get_table_names())

    if "community_posts" not in table_names or "knowledge_articles" not in table_names:
        print("检测到表不存在，请先启动后端（AUTO_CREATE_TABLES=1）创建表后再运行。")
        return

    comm_cols = {c["name"] for c in inspector.get_columns("community_posts")}
    know_cols = {c["name"] for c in inspector.get_columns("knowledge_articles")}

    community_new = 0
    knowledge_new = 0
    skipped = 0

    with engine.begin() as conn:
        for idx, item in enumerate(articles):
            title = item["title"][:200]
            content = item["content"]
            summary = item["summary"]
            category = item["category"]
            author = item["author"]
            target = item["target"]
            created_at = (datetime.now(UTC) - timedelta(days=idx)).replace(tzinfo=None)

            if not title or not content:
                skipped += 1
                continue

            if target == "community":
                exists = conn.execute(
                    text("SELECT id FROM community_posts WHERE title = :t LIMIT 1"),
                    {"t": title},
                ).scalar()
                if exists:
                    skipped += 1
                    continue
                values = {
                    "title": title,
                    "author": author,
                    "content": content,
                    "summary": summary[:500],
                    "category": category,
                    "avatar": "/src/assets/images/user.png",
                    "tags": category,
                    "views": item["views"],
                    "likes": item["likes"],
                    "created_at": created_at,
                }
                sql, params = _build_insert_sql("community_posts", comm_cols, values)
                conn.execute(text(sql), params)
                community_new += 1
                print(f"  [社区/{category}] {title[:50]}")

            else:  # knowledge
                exists = conn.execute(
                    text("SELECT id FROM knowledge_articles WHERE title = :t LIMIT 1"),
                    {"t": title},
                ).scalar()
                if exists:
                    skipped += 1
                    continue
                # 粗估阅读时间（300字/分钟）
                word_count = len(re.findall(r"\S+", content))
                read_minutes = max(1, round(word_count / 300))
                values = {
                    "title": title,
                    "summary": summary[:800],
                    "content": content,
                    "author": author,
                    "category": category,
                    "tags": category,
                    "read_time": f"{read_minutes}分钟",
                    "views": item["views"],
                    "likes": item["likes"],
                    "comments": item["comments"],
                    "created_at": created_at,
                }
                sql, params = _build_insert_sql("knowledge_articles", know_cols, values)
                conn.execute(text(sql), params)
                knowledge_new += 1
                print(f"  [题库/{category}] {title[:50]}")

    print()
    print("=" * 50)
    print(f"导入完成：")
    print(f"  扫描文件：{len(articles)} 篇")
    print(f"  社区新增：{community_new} 篇")
    print(f"  题库新增：{knowledge_new} 篇")
    print(f"  跳过（已存在/空内容）：{skipped} 篇")
    print("=" * 50)


if __name__ == "__main__":
    main()
