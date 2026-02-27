import asyncio
import logging

from app.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task
def send_daily_summaries():
    """Send daily health summary notifications to users who opted in."""
    asyncio.run(_send_daily_summaries())


async def _send_daily_summaries():
    from sqlalchemy import select

    from app.config.database import async_session
    from app.models.notification_models import Notification, NotificationPreferences
    from app.models.prediction_models import HealthPrediction
    from app.models.user_models import User

    async with async_session() as db:
        # Find users with daily summary enabled
        result = await db.execute(
            select(User, NotificationPreferences)
            .join(NotificationPreferences, NotificationPreferences.user_id == User.id)
            .where(
                User.is_active == True,
                NotificationPreferences.daily_summary_enabled == True,
            )
        )

        count = 0
        for user, prefs in result.all():
            # Get latest prediction for summary
            pred_result = await db.execute(
                select(HealthPrediction)
                .where(HealthPrediction.user_id == user.id)
                .order_by(HealthPrediction.created_at.desc())
                .limit(1)
            )
            prediction = pred_result.scalar_one_or_none()

            summary = prediction.ai_summary if prediction else "Pas encore de donnees analysees."
            risk = prediction.overall_risk_level if prediction else "unknown"

            severity = "info"
            if risk in ("high", "critical"):
                severity = "warning"

            notif = Notification(
                user_id=user.id,
                title="Daily health summary",
                message=summary,
                notification_type="daily_summary",
                severity=severity,
                related_prediction_id=prediction.id if prediction else None,
            )
            db.add(notif)
            count += 1

        await db.commit()
        logger.info(f"Sent {count} daily summary notifications")


@celery_app.task
def send_weekly_reports():
    """Send weekly health reports."""
    logger.info("Weekly reports task triggered (placeholder)")
