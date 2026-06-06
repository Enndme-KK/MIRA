# -*- coding: utf-8 -*-
"""
把前端页面里现有的社区帖子和题库文章写入 MySQL（community_posts / community_replies / knowledge_articles）。
在项目根目录下进入 backend 后执行: python -m scripts.seed_community_knowledge
"""
from __future__ import annotations

import sys
from datetime import datetime, timedelta
from pathlib import Path

# 保证 backend 为包根
_backend = Path(__file__).resolve().parent.parent
if str(_backend) not in sys.path:
    sys.path.insert(0, str(_backend))

from sqlalchemy import create_engine, text

from app.core.config import settings


def _seed_community_posts(conn):
    # 若已有数据则跳过
    r = conn.execute(text("SELECT COUNT(1) FROM community_posts")).scalar()
    if r and int(r) > 0:
        print("community_posts 已有数据，跳过")
        return
    now = datetime.utcnow()
    posts = [
        ("字节跳动前端一面面经（已拿offer）", "前端小王子",
         "刚面完字节前端岗，热乎的面经！一面主要问了：\n\n1. Vue3响应式原理\n2. 闭包应用\n3. 算法题：两数之和\n4. 项目经验\n\n面试官很nice，全程引导...",
         "刚面完字节前端岗，热乎的面经！一面主要问了：1. Vue3响应式原理 2. 闭包应用 3. 算法题...",
         1234, 89, "面经分享", "https://randomuser.me/api/portraits/men/1.jpg", now - timedelta(hours=1)),
        ("Vue3和React到底选哪个？", "代码女侠",
         "准备找工作了，不知道该主攻Vue还是React，有没有大佬给点建议？最近看招聘要求两个都要会，但是时间有限...",
         "准备找工作了，不知道该主攻Vue还是React，有没有大佬给点建议？", 856, 34, "技术问答",
         "https://randomuser.me/api/portraits/women/2.jpg", now - timedelta(days=1)),
        ("【资源分享】前端学习路线图2024", "资源君",
         "整理了最新前端学习路线，从HTML到Node.js，附免费视频教程链接：\n\n1. HTML/CSS基础\n2. JavaScript核心\n3. Vue3全家桶\n4. React入门\n5. Node.js后端\n\n需要的自取！",
         "整理了最新前端学习路线，从HTML到Node.js，附免费视频教程链接...", 2341, 156, "资源推荐",
         "https://randomuser.me/api/portraits/men/3.jpg", now - timedelta(days=2)),
        ("35岁程序员何去何从", "中年码农", "聊聊35岁程序员的职业规划和转型方向...",
         "聊聊35岁程序员的职业规划和转型方向...", 543, 67, "求职吐槽",
         "https://randomuser.me/api/portraits/men/4.jpg", now - timedelta(days=3)),
        ("TypeScript高级技巧分享", "TS大神", "分享几个TypeScript的高级用法和技巧...",
         "分享几个TypeScript的高级用法和技巧...", 432, 45, "技术问答",
         "https://randomuser.me/api/portraits/men/5.jpg", now - timedelta(days=4)),
        ("阿里P7面试题汇总", "面试达人", "收集了阿里P7级别的面试题，附答案解析...",
         "收集了阿里P7级别的面试题，附答案解析...", 321, 23, "面经分享",
         "https://randomuser.me/api/portraits/women/3.jpg", now - timedelta(days=5)),
        ("Node.js性能优化指南", "后端攻城狮", "Node.js项目性能优化的实践经验分享...",
         "Node.js项目性能优化的实践经验分享...", 298, 19, "技术问答",
         "https://randomuser.me/api/portraits/men/6.jpg", now - timedelta(days=6)),
        ("2024前端工具推荐", "工具控", "盘点2024年最好用的前端开发工具...",
         "盘点2024年最好用的前端开发工具...", 267, 31, "资源推荐",
         "https://randomuser.me/api/portraits/women/4.jpg", now - timedelta(days=7)),
        ("如何准备系统设计面试", "架构师", "系统设计面试的准备工作和高频考点...",
         "系统设计面试的准备工作和高频考点...", 456, 42, "技术问答",
         "https://randomuser.me/api/portraits/men/7.jpg", now - timedelta(days=8)),
        ("大厂福利待遇对比", "职场观察员", "对比各大互联网公司的福利待遇...",
         "对比各大互联网公司的福利待遇...", 789, 87, "求职吐槽",
         "https://randomuser.me/api/portraits/women/5.jpg", now - timedelta(days=9)),
        ("React18新特性详解", "React爱好者", "深入讲解React18的新特性和使用技巧...",
         "深入讲解React18的新特性和使用技巧...", 654, 56, "技术问答",
         "https://randomuser.me/api/portraits/men/8.jpg", now - timedelta(days=10)),
        ("前端工程化实践", "工程狮", "分享前端工程化建设的经验和工具链...",
         "分享前端工程化建设的经验和工具链...", 543, 48, "资源推荐",
         "https://randomuser.me/api/portraits/men/9.jpg", now - timedelta(days=11)),
    ]
    ins = text("""
        INSERT INTO community_posts (title, author, content, summary, views, likes, category, avatar, created_at)
        VALUES (:title, :author, :content, :summary, :views, :likes, :category, :avatar, :created_at)
    """)
    for t in posts:
        conn.execute(ins, {
            "title": t[0], "author": t[1], "content": t[2], "summary": t[3],
            "views": t[4], "likes": t[5], "category": t[6], "avatar": t[7], "created_at": t[8],
        })
    conn.commit()
    # 给第一条帖子加 2 条示例回复
    first_id = conn.execute(text("SELECT id FROM community_posts ORDER BY id LIMIT 1")).scalar()
    if first_id:
        reply_ins = text("""
            INSERT INTO community_replies (post_id_fk, author, content, avatar, created_at)
            VALUES (:post_id_fk, :author, :content, :avatar, :created_at)
        """)
        conn.execute(reply_ins, {
            "post_id_fk": first_id, "author": "路人甲", "content": "谢谢分享！",
            "avatar": "https://randomuser.me/api/portraits/men/2.jpg",
            "created_at": now - timedelta(minutes=30),
        })
        conn.execute(reply_ins, {
            "post_id_fk": first_id, "author": "面试新手", "content": "想问下面试官态度怎么样？",
            "avatar": "https://randomuser.me/api/portraits/women/3.jpg",
            "created_at": now - timedelta(minutes=20),
        })
        conn.commit()
    print("community_posts、community_replies 写入完成（共 %d 条帖子）" % len(posts))


def _seed_knowledge_articles(conn):
    r = conn.execute(text("SELECT COUNT(1) FROM knowledge_articles")).scalar()
    if r and int(r) > 0:
        print("knowledge_articles 已有数据，跳过")
        return
    now = datetime.utcnow()
    articles = [
        ("字节跳动前端一面面经（已拿offer）", "刚面完字节前端岗，热乎的面经！一面主要问了：Vue3响应式原理、闭包应用、算法题两数之和、项目经验...",
         "完整文章内容...", "前端小王子", 1234, 89, 12, "面经", "面经,字节,一面", "8分钟", now - timedelta(days=1)),
        ("Vue3响应式原理详解（附源码分析）", "深入解析Vue3的响应式系统，从Proxy到Reflect，手写mini版响应式源码...",
         "完整文章内容...", "源码猎人", 856, 34, 23, "Vue", "Vue3,源码,进阶", "15分钟", now - timedelta(days=2)),
        ("前端必刷算法题：二叉树遍历", "二叉树的前序、中序、后序、层序遍历，递归与非递归实现，附LeetCode题解...",
         "完整文章内容...", "算法大师", 2341, 156, 45, "算法题", "算法,二叉树,LeetCode", "12分钟", now - timedelta(days=3)),
        ("JavaScript闭包在实际开发中的应用", "闭包不只是面试题！实际项目中的应用场景：防抖节流、模块化、循环绑定...",
         "完整文章内容...", "JS专家", 567, 23, 8, "JavaScript", "JavaScript,闭包,进阶", "6分钟", now - timedelta(days=4)),
        ("浏览器渲染原理：从输入URL到页面显示", "完整解析浏览器渲染流程：DNS解析、TCP连接、HTTP请求、构建DOM树、渲染树...",
         "完整文章内容...", "性能优化专家", 1890, 98, 34, "网络", "浏览器,渲染,性能", "10分钟", now - timedelta(days=5)),
        ("React Hooks原理与最佳实践", "useState、useEffect、useMemo等Hooks的实现原理，以及实际项目中的使用技巧...",
         "完整文章内容...", "React大神", 2345, 167, 56, "React", "React,Hooks,实战", "12分钟", now - timedelta(days=6)),
        ("阿里P7面试题汇总", "收集了阿里P7级别的面试题，附答案解析...",
         "完整文章内容...", "面试达人", 432, 45, 12, "面经", "面经,阿里,P7", "12分钟", now - timedelta(days=7)),
    ]
    ins = text("""
        INSERT INTO knowledge_articles (title, summary, content, author, views, likes, comments, category, tags, read_time, created_at)
        VALUES (:title, :summary, :content, :author, :views, :likes, :comments, :category, :tags, :read_time, :created_at)
    """)
    for a in articles:
        conn.execute(ins, {
            "title": a[0], "summary": a[1], "content": a[2], "author": a[3],
            "views": a[4], "likes": a[5], "comments": a[6], "category": a[7], "tags": a[8],
            "read_time": a[9], "created_at": a[10],
        })
    conn.commit()
    print("knowledge_articles 写入完成（共 %d 篇文章）" % len(articles))


def main():
    uri = settings.sqlalchemy_database_uri
    print("连接数据库: %s" % (uri.split("@")[-1] if "@" in uri else uri))
    engine = create_engine(uri, pool_pre_ping=True)
    with engine.connect() as conn:
        _seed_community_posts(conn)
        _seed_knowledge_articles(conn)
    print("全部完成。")


if __name__ == "__main__":
    main()
