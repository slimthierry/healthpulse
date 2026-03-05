from datetime import datetime, timezone

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.auth.exceptions import NotFoundException
from app.auth.security import get_current_user
from app.models.notification_models import Notification, NotificationPreferences
from app.models.user_models import User
from app.schemas.notification_schemas import (
    NotificationPreferencesResponse,
    NotificationPreferencesUpdate,
    NotificationResponse,
)
from app.utils.response_helper import APIResponse

router = APIRouter()


@router.get("")
async def list_notifications(
    unread_only: bool = Query(default=False),
    limit: int = Query(default=20, le=50),
    offset: int = Query(default=0),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    query = select(Notification).where(
        Notification.user_id == current_user.id,
        Notification.is_deleted == False,
    )
    if unread_only:
        query = query.where(Notification.is_read == False)
    query = query.order_by(Notification.created_at.desc()).offset(offset).limit(limit)

    result = await db.execute(query)
    notifications = [
        NotificationResponse.model_validate(n).model_dump() for n in result.scalars().all()
    ]
    return APIResponse.paginated(notifications, total=len(notifications), skip=offset, limit=limit)


@router.get("/unread-count")
async def get_unread_count(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(func.count())
        .select_from(Notification)
        .where(
            Notification.user_id == current_user.id,
            Notification.is_read == False,
            Notification.is_deleted == False,
        )
    )
    count = result.scalar() or 0
    return APIResponse.success(data={"unread_count": count})


@router.put("/{notif_id}/read")
async def mark_as_read(
    notif_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Notification).where(
            Notification.id == notif_id,
            Notification.user_id == current_user.id,
        )
    )
    notif = result.scalar_one_or_none()
    if not notif:
        raise NotFoundException("Notification not found")

    notif.is_read = True
    notif.read_at = datetime.now(timezone.utc)
    await db.flush()
    return APIResponse.success(message="Marked as read")


@router.put("/read-all")
async def mark_all_as_read(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await db.execute(
        update(Notification)
        .where(
            Notification.user_id == current_user.id,
            Notification.is_read == False,
        )
        .values(is_read=True, read_at=datetime.now(timezone.utc))
    )
    await db.flush()
    return APIResponse.success(message="All notifications marked as read")


@router.get("/preferences")
async def get_preferences(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(NotificationPreferences).where(
            NotificationPreferences.user_id == current_user.id
        )
    )
    prefs = result.scalar_one_or_none()
    if not prefs:
        # Create default preferences
        prefs = NotificationPreferences(user_id=current_user.id)
        db.add(prefs)
        await db.flush()
        await db.refresh(prefs)

    return APIResponse.success(
        data=NotificationPreferencesResponse.model_validate(prefs).model_dump()
    )


@router.put("/preferences")
async def update_preferences(
    data: NotificationPreferencesUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(NotificationPreferences).where(
            NotificationPreferences.user_id == current_user.id
        )
    )
    prefs = result.scalar_one_or_none()
    if not prefs:
        prefs = NotificationPreferences(user_id=current_user.id)
        db.add(prefs)

    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(prefs, key, value)

    await db.flush()
    return APIResponse.success(message="Preferences updated")
