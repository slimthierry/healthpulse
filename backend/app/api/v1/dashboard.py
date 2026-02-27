from datetime import date, timedelta

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.core.security import get_current_user
from app.models.health_data_models import ActivityData, HeartRateData, SleepData, StressData
from app.models.notification_models import Notification
from app.models.prediction_models import HealthPrediction
from app.models.recommendation_models import Recommendation
from app.models.user_models import User
from app.schemas.dashboard_schemas import DashboardSummary, HealthScore, MetricSummary
from app.schemas.prediction_schemas import PredictionResponse
from app.schemas.recommendation_schemas import RecommendationResponse
from app.services.health_data_service import HealthDataService
from app.utils.health_calculations import calculate_health_score, calculate_trend
from app.utils.response_helper import APIResponse

router = APIRouter()


@router.get("/summary")
async def get_dashboard_summary(
    period: str = Query(default="7d"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    days = {"24h": 1, "7d": 7, "14d": 14, "30d": 30, "90d": 90}.get(period, 7)
    end_date = date.today()
    start_date = end_date - timedelta(days=days)

    # Fetch data
    sleep_data = await HealthDataService.get_sleep_data(db, current_user.id, start_date, end_date)
    stress_data = await HealthDataService.get_stress_data(db, current_user.id, start_date, end_date)
    hr_data = await HealthDataService.get_heart_rate_data(db, current_user.id, start_date, end_date)
    activity_data = await HealthDataService.get_activity_data(db, current_user.id, start_date, end_date)

    # Calculate metric summaries
    metrics = []

    if sleep_data:
        sleep_scores = [s.sleep_score for s in sleep_data if s.sleep_score is not None]
        if sleep_scores:
            trend_dir, change_pct = calculate_trend(sleep_scores)
            metrics.append(MetricSummary(
                metric_type="sleep",
                current_value=sleep_scores[-1] if sleep_scores else 0,
                average_value=sum(sleep_scores) / len(sleep_scores),
                min_value=min(sleep_scores),
                max_value=max(sleep_scores),
                unit="score",
                trend=trend_dir,
                change_percent=change_pct,
                data_points=len(sleep_scores),
            ))

    if stress_data:
        stress_scores = [s.stress_score for s in stress_data if s.stress_score is not None]
        if stress_scores:
            trend_dir, change_pct = calculate_trend(stress_scores)
            metrics.append(MetricSummary(
                metric_type="stress",
                current_value=stress_scores[-1] if stress_scores else 0,
                average_value=sum(stress_scores) / len(stress_scores),
                min_value=min(stress_scores),
                max_value=max(stress_scores),
                unit="score",
                trend=trend_dir,
                change_percent=change_pct,
                data_points=len(stress_scores),
            ))

    if hr_data:
        hr_values = [h.resting_hr_bpm for h in hr_data if h.resting_hr_bpm is not None]
        if hr_values:
            trend_dir, change_pct = calculate_trend(hr_values)
            metrics.append(MetricSummary(
                metric_type="heart_rate",
                current_value=hr_values[-1] if hr_values else 0,
                average_value=sum(hr_values) / len(hr_values),
                min_value=min(hr_values),
                max_value=max(hr_values),
                unit="bpm",
                trend=trend_dir,
                change_percent=change_pct,
                data_points=len(hr_values),
            ))

    if activity_data:
        step_values = [a.steps for a in activity_data if a.steps is not None]
        if step_values:
            trend_dir, change_pct = calculate_trend([float(s) for s in step_values])
            metrics.append(MetricSummary(
                metric_type="activity",
                current_value=step_values[-1] if step_values else 0,
                average_value=sum(step_values) / len(step_values),
                min_value=min(step_values),
                max_value=max(step_values),
                unit="steps",
                trend=trend_dir,
                change_percent=change_pct,
                data_points=len(step_values),
            ))

    # Calculate health score
    sleep_avg = None
    stress_avg = None
    hr_score = None
    activity_score_val = None

    if sleep_data:
        scores = [s.sleep_score for s in sleep_data if s.sleep_score is not None]
        if scores:
            sleep_avg = sum(scores) / len(scores)
    if stress_data:
        scores = [s.stress_score for s in stress_data if s.stress_score is not None]
        if scores:
            stress_avg = sum(scores) / len(scores)
    if hr_data:
        resting = [h.resting_hr_bpm for h in hr_data if h.resting_hr_bpm is not None]
        if resting:
            avg_resting = sum(resting) / len(resting)
            hr_score = max(0, min(100, 100 - abs(avg_resting - 65) * 2))
    if activity_data:
        steps = [a.steps for a in activity_data if a.steps is not None]
        if steps:
            avg_steps = sum(steps) / len(steps)
            activity_score_val = min(100, (avg_steps / 10000) * 100)

    overall = calculate_health_score(sleep_avg, stress_avg, hr_score, activity_score_val)

    health_score = HealthScore(
        overall=overall,
        sleep=sleep_avg or 0,
        stress=stress_avg or 0,
        heart=hr_score or 0,
        activity=activity_score_val or 0,
        trend="stable",
        previous_score=overall,
        change_percent=0,
    )

    # Recent predictions
    pred_result = await db.execute(
        select(HealthPrediction)
        .where(HealthPrediction.user_id == current_user.id, HealthPrediction.is_deleted == False)
        .order_by(HealthPrediction.created_at.desc())
        .limit(3)
    )
    recent_predictions = [
        PredictionResponse.model_validate(p).model_dump() for p in pred_result.scalars().all()
    ]

    # Active recommendations
    rec_result = await db.execute(
        select(Recommendation)
        .where(
            Recommendation.user_id == current_user.id,
            Recommendation.status == "active",
            Recommendation.is_deleted == False,
        )
        .order_by(Recommendation.created_at.desc())
        .limit(5)
    )
    active_recommendations = [
        RecommendationResponse.model_validate(r).model_dump() for r in rec_result.scalars().all()
    ]

    # Unread alerts
    unread_result = await db.execute(
        select(func.count())
        .select_from(Notification)
        .where(
            Notification.user_id == current_user.id,
            Notification.is_read == False,
            Notification.is_deleted == False,
        )
    )
    unread_count = unread_result.scalar() or 0

    summary = DashboardSummary(
        health_score=health_score,
        metrics=[m.model_dump() for m in metrics],
        recent_predictions=recent_predictions,
        active_recommendations=active_recommendations,
        unread_alerts_count=unread_count,
        streak_days=0,
    )

    return APIResponse.success(data=summary.model_dump())
