from __future__ import annotations

from sqlalchemy.orm import Session

from ..db.models import InterviewSession, SessionOwnership


def get_owned_session(db: Session, *, user_id: int, session_id: str) -> InterviewSession | None:
    session = db.query(InterviewSession).filter(InterviewSession.session_id == session_id).one_or_none()
    if session is None:
        return None
    ownership = (
        db.query(SessionOwnership)
        .filter(SessionOwnership.user_id_fk == user_id, SessionOwnership.session_id_fk == session.id)
        .one_or_none()
    )
    if ownership is None:
        return None
    return session


def get_or_create_owned_session(
    db: Session,
    *,
    user_id: int,
    session_id: str,
    job: str | None,
) -> InterviewSession | None:
    existing = db.query(InterviewSession).filter(InterviewSession.session_id == session_id).one_or_none()
    if existing is None:
        existing = InterviewSession(session_id=session_id, job=job)
        db.add(existing)
        db.flush()
        db.add(SessionOwnership(user_id_fk=user_id, session_id_fk=existing.id))
        return existing

    ownership = (
        db.query(SessionOwnership)
        .filter(SessionOwnership.user_id_fk == user_id, SessionOwnership.session_id_fk == existing.id)
        .one_or_none()
    )
    if ownership is None:
        return None
    if job and not existing.job:
        existing.job = job
    return existing
