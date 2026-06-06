from __future__ import annotations

import json
from datetime import timezone

from flask import Blueprint, jsonify, request
from sqlalchemy import desc

from ...core.auth import get_current_user_id, require_auth
from ...db.models import CommunityPost, KnowledgeArticle, UserAccount, UserFavorite
from ...db.session import get_db

bp = Blueprint("content", __name__)


def _utc_iso_z(dt):
    if dt is None:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    else:
        dt = dt.astimezone(timezone.utc)
    return dt.isoformat().replace("+00:00", "Z")


def _parse_user_career_directions(raw: str | None) -> list[str]:
    if not raw:
        return []
    try:
        data = json.loads(raw)
    except Exception:
        return []
    if not isinstance(data, list):
        return []
    out: list[str] = []
    for item in data:
        text = str(item or "").strip()
        if text and text not in out:
            out.append(text)
    return out


def _post_to_card(post: CommunityPost) -> dict:
    return {
        "id": post.id,
        "title": post.title,
        "author": post.author,
        "time": int(post.created_at.timestamp() * 1000) if post.created_at else 0,
        "summary": post.summary or "",
        "views": int(post.views or 0),
        "likes": int(post.likes or 0),
        "replies": len(post.replies or []),
        "category": post.category or "技术问答",
        "avatar": post.avatar or "/src/assets/images/user.png",
    }


def _article_to_card(article: KnowledgeArticle) -> dict:
    tags = [t.strip() for t in (article.tags or "").split(",") if t.strip()]
    created_str = article.created_at.strftime("%Y-%m-%d") if article.created_at else ""
    return {
        "id": article.id,
        "title": article.title,
        "summary": article.summary or "",
        "author": article.author,
        "views": int(article.views or 0),
        "likes": int(article.likes or 0),
        "comments": int(article.comments or 0),
        "date": created_str,
        "tags": tags,
        "category": article.category or "八股文",
        "readTime": article.read_time or "5分钟",
    }


def _normalize_direction(value: str) -> str:
    return (value or "").strip().lower()


def _article_match_score(article: KnowledgeArticle, directions: list[str]) -> int:
    haystack = " ".join(
        [
            article.category or "",
            article.tags or "",
            article.title or "",
            article.summary or "",
        ]
    ).lower()
    score = 0
    for direction in directions:
        if direction and direction in haystack:
            score += 1
    return score


@bp.get("/content/community/posts")
def list_community_posts():
    db = get_db()
    category = (request.args.get("category") or "").strip()
    keyword = (request.args.get("keyword") or "").strip().lower()
    page = max(int(request.args.get("page") or 1), 1)
    page_size = min(max(int(request.args.get("page_size") or 20), 1), 100)

    q = db.query(CommunityPost).order_by(desc(CommunityPost.created_at), desc(CommunityPost.id))
    if category and category != "全部":
        q = q.filter(CommunityPost.category == category)

    rows = q.all()
    if keyword:
        rows = [
            p for p in rows
            if keyword in (p.title or "").lower()
            or keyword in (p.author or "").lower()
            or keyword in (p.summary or "").lower()
            or keyword in (p.content or "").lower()
        ]

    total = len(rows)
    start = (page - 1) * page_size
    end = start + page_size
    items = [_post_to_card(p) for p in rows[start:end]]
    return jsonify({"items": items, "total": total, "page": page, "page_size": page_size})


@bp.get("/content/community/posts/<int:post_id>")
def get_community_post(post_id: int):
    db = get_db()
    p = db.query(CommunityPost).filter(CommunityPost.id == post_id).one_or_none()
    if p is None:
        return jsonify({"error": "post not found"}), 404

    p.views = int(p.views or 0) + 1
    db.commit()

    replies = [
        {
            "id": r.id,
            "author": r.author,
            "content": r.content,
            "avatar": r.avatar or "/src/assets/images/user.png",
            "time": int(r.created_at.timestamp() * 1000) if r.created_at else 0,
        }
        for r in sorted(p.replies or [], key=lambda x: x.id)
    ]

    return jsonify(
        {
            "id": p.id,
            "title": p.title,
            "author": p.author,
            "time": int(p.created_at.timestamp() * 1000) if p.created_at else 0,
            "summary": p.summary or "",
            "content": p.content or "",
            "views": int(p.views or 0),
            "likes": int(p.likes or 0),
            "replies": replies,
            "category": p.category or "技术问答",
            "avatar": p.avatar or "/src/assets/images/user.png",
            "source_url": p.source_url,
            "created_at": _utc_iso_z(p.created_at),
        }
    )


@bp.get("/content/knowledge/articles")
def list_knowledge_articles():
    db = get_db()
    category = (request.args.get("category") or "").strip()
    keyword = (request.args.get("keyword") or "").strip().lower()
    page = max(int(request.args.get("page") or 1), 1)
    page_size = min(max(int(request.args.get("page_size") or 20), 1), 100)

    q = db.query(KnowledgeArticle).order_by(desc(KnowledgeArticle.created_at), desc(KnowledgeArticle.id))
    if category and category != "全部":
        q = q.filter(KnowledgeArticle.category == category)

    rows = q.all()
    if keyword:
        rows = [
            a for a in rows
            if keyword in (a.title or "").lower()
            or keyword in (a.summary or "").lower()
            or keyword in (a.tags or "").lower()
        ]

    total = len(rows)
    start = (page - 1) * page_size
    end = start + page_size
    items = [_article_to_card(a) for a in rows[start:end]]
    return jsonify({"items": items, "total": total, "page": page, "page_size": page_size})


@bp.get("/content/knowledge/articles/<int:article_id>")
def get_knowledge_article(article_id: int):
    db = get_db()
    a = db.query(KnowledgeArticle).filter(KnowledgeArticle.id == article_id).one_or_none()
    if a is None:
        return jsonify({"error": "article not found"}), 404

    a.views = int(a.views or 0) + 1
    db.commit()

    tags = [t.strip() for t in (a.tags or "").split(",") if t.strip()]
    return jsonify(
        {
            "id": a.id,
            "title": a.title,
            "summary": a.summary or "",
            "content": a.content or "",
            "author": a.author,
            "views": int(a.views or 0),
            "likes": int(a.likes or 0),
            "comments": int(a.comments or 0),
            "date": a.created_at.strftime("%Y-%m-%d") if a.created_at else "",
            "tags": tags,
            "category": a.category or "八股文",
            "readTime": a.read_time or "5分钟",
            "source_url": a.source_url,
            "created_at": _utc_iso_z(a.created_at),
        }
    )


@bp.get("/content/knowledge/articles/recommend")
@require_auth
def recommend_knowledge_articles():
    db = get_db()
    uid = int(get_current_user_id())
    user = db.query(UserAccount).filter(UserAccount.id == uid).one_or_none()
    if user is None:
        return jsonify({"error": "user not found"}), 404

    page = max(int(request.args.get("page") or 1), 1)
    page_size = min(max(int(request.args.get("page_size") or 10), 1), 50)
    directions = [
        _normalize_direction(item)
        for item in _parse_user_career_directions(getattr(user, "career_directions", "[]"))
    ]

    rows = db.query(KnowledgeArticle).all()
    if directions:
        scored = [
            (article, _article_match_score(article, directions))
            for article in rows
        ]
        matched = [item for item in scored if item[1] > 0]
        matched.sort(
            key=lambda item: (
                item[1],
                int(item[0].views or 0),
                int(item[0].likes or 0),
                item[0].created_at,
                item[0].id,
            ),
            reverse=True,
        )
        ranked_rows = [item[0] for item in matched]
    else:
        ranked_rows = sorted(
            rows,
            key=lambda article: (
                int(article.views or 0),
                int(article.likes or 0),
                article.created_at,
                article.id,
            ),
            reverse=True,
        )

    total = len(ranked_rows)
    start = (page - 1) * page_size
    end = start + page_size
    return jsonify(
        {
            "items": [_article_to_card(article) for article in ranked_rows[start:end]],
            "total": total,
            "page": page,
            "page_size": page_size,
            "career_directions": _parse_user_career_directions(getattr(user, "career_directions", "[]")),
        }
    )


@bp.get("/content/hot")
def get_hot():
    db = get_db()
    comm = (
        db.query(CommunityPost)
        .order_by(desc(CommunityPost.views), desc(CommunityPost.likes), desc(CommunityPost.id))
        .limit(6)
        .all()
    )
    know = (
        db.query(KnowledgeArticle)
        .order_by(desc(KnowledgeArticle.views), desc(KnowledgeArticle.likes), desc(KnowledgeArticle.id))
        .limit(6)
        .all()
    )
    return jsonify(
        {
            "community": [
                {
                    "id": p.id,
                    "title": p.title,
                    "views": int(p.views or 0),
                    "replies": len(p.replies or []),
                }
                for p in comm
            ],
            "knowledge": [
                {
                    "id": a.id,
                    "title": a.title,
                    "views": int(a.views or 0),
                    "likes": int(a.likes or 0),
                }
                for a in know
            ],
        }
    )


def _favorite_item_to_card(db, fav: UserFavorite) -> dict | None:
    t = (fav.target_type or "").strip()
    if t == "post":
        p = db.query(CommunityPost).filter(CommunityPost.id == fav.target_id).one_or_none()
        if p is None:
            return None
        card = _post_to_card(p)
        card["type"] = "post"
        card["favorited_at"] = int(fav.created_at.timestamp() * 1000) if fav.created_at else 0
        return card
    if t == "article":
        a = db.query(KnowledgeArticle).filter(KnowledgeArticle.id == fav.target_id).one_or_none()
        if a is None:
            return None
        card = _article_to_card(a)
        card["type"] = "article"
        card["favorited_at"] = int(fav.created_at.timestamp() * 1000) if fav.created_at else 0
        return card
    return None


@bp.get("/content/favorites")
@require_auth
def list_favorites():
    db = get_db()
    uid = int(get_current_user_id())
    target_type = (request.args.get("type") or "").strip()  # post|article|""(all)
    page = max(int(request.args.get("page") or 1), 1)
    page_size = min(max(int(request.args.get("page_size") or 20), 1), 100)

    q = db.query(UserFavorite).filter(UserFavorite.user_id_fk == uid)
    if target_type in ("post", "article"):
        q = q.filter(UserFavorite.target_type == target_type)
    q = q.order_by(desc(UserFavorite.created_at), desc(UserFavorite.id))

    total = q.count()
    rows = q.offset((page - 1) * page_size).limit(page_size).all()

    items = []
    for fav in rows:
        card = _favorite_item_to_card(db, fav)
        if card is not None:
            items.append(card)
    return jsonify({"items": items, "total": total, "page": page, "page_size": page_size})


@bp.get("/content/favorites/exists")
@require_auth
def favorite_exists():
    db = get_db()
    uid = int(get_current_user_id())
    target_type = (request.args.get("type") or "").strip()
    target_id = int(request.args.get("target_id") or 0)
    if target_type not in ("post", "article") or target_id <= 0:
        return jsonify({"error": "invalid params"}), 400
    row = (
        db.query(UserFavorite)
        .filter(UserFavorite.user_id_fk == uid, UserFavorite.target_type == target_type, UserFavorite.target_id == target_id)
        .one_or_none()
    )
    return jsonify({"favorited": bool(row)})


@bp.post("/content/favorites")
@require_auth
def add_favorite():
    db = get_db()
    uid = int(get_current_user_id())
    payload = request.get_json(silent=True) or {}
    target_type = str(payload.get("type") or "").strip()
    target_id = int(payload.get("target_id") or 0)
    if target_type not in ("post", "article") or target_id <= 0:
        return jsonify({"error": "invalid payload"}), 400

    exists = (
        db.query(UserFavorite)
        .filter(UserFavorite.user_id_fk == uid, UserFavorite.target_type == target_type, UserFavorite.target_id == target_id)
        .one_or_none()
    )
    if exists is not None:
        return jsonify({"ok": True, "created": False})

    db.add(UserFavorite(user_id_fk=uid, target_type=target_type, target_id=target_id))
    db.commit()
    return jsonify({"ok": True, "created": True})


@bp.delete("/content/favorites")
@require_auth
def remove_favorite():
    db = get_db()
    uid = int(get_current_user_id())
    target_type = (request.args.get("type") or "").strip()
    target_id = int(request.args.get("target_id") or 0)
    if target_type not in ("post", "article") or target_id <= 0:
        return jsonify({"error": "invalid params"}), 400

    row = (
        db.query(UserFavorite)
        .filter(UserFavorite.user_id_fk == uid, UserFavorite.target_type == target_type, UserFavorite.target_id == target_id)
        .one_or_none()
    )
    if row is None:
        return jsonify({"ok": True, "deleted": False})
    db.delete(row)
    db.commit()
    return jsonify({"ok": True, "deleted": True})
