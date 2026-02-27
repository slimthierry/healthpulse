from celery import Celery
from celery.schedules import crontab

from app.config.settings import settings

celery_app = Celery(
    "healthpulse",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
    worker_prefetch_multiplier=1,
)

celery_app.conf.beat_schedule = {
    "periodic-health-analysis": {
        "task": "app.tasks.periodic_analysis.run_periodic_analysis",
        "schedule": crontab(minute=0, hour="*/6"),
    },
    "daily-summary-notifications": {
        "task": "app.tasks.notification_tasks.send_daily_summaries",
        "schedule": crontab(minute=0, hour=8),
    },
    "weekly-report": {
        "task": "app.tasks.notification_tasks.send_weekly_reports",
        "schedule": crontab(minute=0, hour=9, day_of_week=1),
    },
}

celery_app.autodiscover_tasks(["app.tasks"])
