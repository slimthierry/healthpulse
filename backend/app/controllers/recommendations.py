from datetime import datetime, timezone

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.auth.exceptions import NotFoundException
from app.auth.security import get_current_user
from app.models.recommendation_models import Recommendation, RecommendationTracking
from app.models.user_models import User
from app.schemas.recommendation_schemas import (
    FeedbackUpdate,
    RecommendationResponse,
    RecommendationStatusUpdate,
    TrackingEntry,
)
from app.utils.response_helper import APIResponse

router = APIRouter()


@router.get("")
async def list_recommendations(
    status: str = Query(default="active"),
    limit: int = Query(default=20, le=50),
    offset: int = Query(default=0),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    query = (
        select(Recommendation)
        .where(Recommendation.user_id == current_user.id, Recommendation.is_deleted == False)
    )
    if status != "all":
        query = query.where(Recommendation.status == status)
    query = query.order_by(Recommendation.created_at.desc()).offset(offset).limit(limit)

    result = await db.execute(query)
    recs = [RecommendationResponse.model_validate(r).model_dump() for r in result.scalars().all()]
    return APIResponse.paginated(recs, total=len(recs), skip=offset, limit=limit)


@router.get("/history")
async def get_history(
    limit: int = Query(default=20, le=50),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Recommendation)
        .where(
            Recommendation.user_id == current_user.id,
            Recommendation.status.in_(["completed", "skipped"]),
            Recommendation.is_deleted == False,
        )
        .order_by(Recommendation.completed_at.desc())
        .limit(limit)
    )
    recs = [RecommendationResponse.model_validate(r).model_dump() for r in result.scalars().all()]
    return APIResponse.success(data=recs)


@router.get("/{rec_id}")
async def get_recommendation(
    rec_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Recommendation).where(
            Recommendation.id == rec_id,
            Recommendation.user_id == current_user.id,
            Recommendation.is_deleted == False,
        )
    )
    rec = result.scalar_one_or_none()
    if not rec:
        raise NotFoundException("Recommendation not found")
    return APIResponse.success(data=RecommendationResponse.model_validate(rec).model_dump())


@router.put("/{rec_id}/status")
async def update_status(
    rec_id: str,
    data: RecommendationStatusUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Recommendation).where(
            Recommendation.id == rec_id,
            Recommendation.user_id == current_user.id,
        )
    )
    rec = result.scalar_one_or_none()
    if not rec:
        raise NotFoundException("Recommendation not found")

    rec.status = data.status
    if data.status == "active" and not rec.started_at:
        rec.started_at = datetime.now(timezone.utc)
    elif data.status in ("completed", "skipped"):
        rec.completed_at = datetime.now(timezone.utc)
    await db.flush()
    return APIResponse.success(message="Status updated")


@router.post("/{rec_id}/track")
async def track_adherence(
    rec_id: str,
    data: TrackingEntry,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    # Verify recommendation exists and belongs to user
    result = await db.execute(
        select(Recommendation).where(
            Recommendation.id == rec_id,
            Recommendation.user_id == current_user.id,
        )
    )
    if not result.scalar_one_or_none():
        raise NotFoundException("Recommendation not found")

    # Check for existing entry
    existing = await db.execute(
        select(RecommendationTracking).where(
            RecommendationTracking.recommendation_id == rec_id,
            RecommendationTracking.tracked_date == data.tracked_date,
        )
    )
    entry = existing.scalar_one_or_none()

    if entry:
        entry.is_completed = data.is_completed
        entry.notes = data.notes
        entry.mood_before = data.mood_before
        entry.mood_after = data.mood_after
    else:
        entry = RecommendationTracking(
            recommendation_id=rec_id,
            tracked_date=data.tracked_date,
            is_completed=data.is_completed,
            notes=data.notes,
            mood_before=data.mood_before,
            mood_after=data.mood_after,
        )
        db.add(entry)

    await db.flush()
    return APIResponse.success(message="Tracking entry logged")


@router.put("/{rec_id}/feedback")
async def submit_feedback(
    rec_id: str,
    data: FeedbackUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Recommendation).where(
            Recommendation.id == rec_id,
            Recommendation.user_id == current_user.id,
        )
    )
    rec = result.scalar_one_or_none()
    if not rec:
        raise NotFoundException("Recommendation not found")

    rec.effectiveness_rating = data.effectiveness_rating
    rec.user_feedback = data.user_feedback
    await db.flush()
    return APIResponse.success(message="Feedback submitted")
