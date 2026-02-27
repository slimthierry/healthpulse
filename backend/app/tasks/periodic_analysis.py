import asyncio
import logging

from app.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, max_retries=3, default_retry_delay=300)
def analyze_user_health(self, user_id: str):
    """Analyze a single user's health data and generate predictions."""
    try:
        asyncio.run(_run_analysis(user_id))
    except Exception as exc:
        logger.error(f"Analysis failed for user {user_id}: {exc}")
        self.retry(exc=exc)


async def _run_analysis(user_id: str):
    from app.config.database import async_session
    from app.integrations.claude.claude_client import ClaudeClient
    from app.integrations.claude.health_analyzer import HealthAnalyzer

    async with async_session() as db:
        try:
            analyzer = HealthAnalyzer(db, ClaudeClient())
            result = await analyzer.analyze_user(user_id)
            await db.commit()
            logger.info(f"Analysis complete for user {user_id}: risk={result['risk_level']}")
        except Exception:
            await db.rollback()
            raise


@celery_app.task
def run_periodic_analysis():
    """Dispatch analysis tasks for all active users."""
    asyncio.run(_dispatch_all_analyses())


async def _dispatch_all_analyses():
    from sqlalchemy import select

    from app.config.database import async_session
    from app.models.user_models import User

    async with async_session() as db:
        result = await db.execute(
            select(User.id).where(User.is_active == True, User.is_deleted == False)
        )
        user_ids = [str(uid) for (uid,) in result.all()]

    for user_id in user_ids:
        analyze_user_health.delay(user_id)

    logger.info(f"Dispatched analysis for {len(user_ids)} users")
