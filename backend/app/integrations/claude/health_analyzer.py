from datetime import date, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.integrations.claude.claude_client import ClaudeClient
from app.integrations.claude.prompts import HEALTH_ANALYST_SYSTEM_PROMPT, build_analysis_prompt
from app.models.health_data_models import ActivityData, HeartRateData, SleepData, StressData
from app.models.prediction_models import HealthPrediction
from app.models.recommendation_models import Recommendation
from app.models.user_models import User
from app.config.settings import settings


class HealthAnalyzer:
    """Orchestrates: gather data -> Claude analysis -> store predictions & recommendations."""

    def __init__(self, db: AsyncSession, claude_client: ClaudeClient):
        self.db = db
        self.claude = claude_client

    async def analyze_user(self, user_id: str, days_window: int = None) -> dict:
        if days_window is None:
            days_window = settings.ANALYSIS_WINDOW_DAYS

        user_context = await self._get_user_context(user_id)
        health_data = await self._gather_health_data(user_id, days_window)
        previous = await self._get_recent_predictions(user_id)

        health_data["previous_predictions"] = previous

        system_prompt = HEALTH_ANALYST_SYSTEM_PROMPT
        user_message = build_analysis_prompt(user_context, health_data)

        result = await self.claude.analyze(system_prompt, user_message)

        prediction = await self._store_prediction(user_id, result, health_data)
        recommendations = await self._store_recommendations(user_id, prediction.id, result)

        return {
            "prediction_id": str(prediction.id),
            "risk_level": prediction.overall_risk_level,
            "risk_score": prediction.overall_risk_score,
            "recommendations_count": len(recommendations),
        }

    async def _get_user_context(self, user_id: str) -> dict:
        result = await self.db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            return {"age": "unknown", "gender": "unknown", "timezone": "UTC"}

        age = "unknown"
        if user.date_of_birth:
            age = (date.today() - user.date_of_birth).days // 365

        return {
            "age": age,
            "gender": user.gender or "unknown",
            "timezone": user.timezone or "UTC",
        }

    async def _gather_health_data(self, user_id: str, days: int) -> dict:
        end = date.today()
        start = end - timedelta(days=days)

        sleep_result = await self.db.execute(
            select(SleepData)
            .where(SleepData.user_id == user_id, SleepData.date >= start, SleepData.date <= end)
            .order_by(SleepData.date.asc())
        )
        stress_result = await self.db.execute(
            select(StressData)
            .where(StressData.user_id == user_id, StressData.date >= start, StressData.date <= end)
            .order_by(StressData.date.asc())
        )
        hr_result = await self.db.execute(
            select(HeartRateData)
            .where(HeartRateData.user_id == user_id, HeartRateData.date >= start, HeartRateData.date <= end)
            .order_by(HeartRateData.date.asc())
        )
        activity_result = await self.db.execute(
            select(ActivityData)
            .where(ActivityData.user_id == user_id, ActivityData.date >= start, ActivityData.date <= end)
            .order_by(ActivityData.date.asc())
        )

        def to_dict(record):
            return {c.name: getattr(record, c.name) for c in record.__table__.columns if c.name != "id"}

        return {
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "sleep": [to_dict(s) for s in sleep_result.scalars().all()],
            "stress": [to_dict(s) for s in stress_result.scalars().all()],
            "heart_rate": [to_dict(h) for h in hr_result.scalars().all()],
            "activity": [to_dict(a) for a in activity_result.scalars().all()],
        }

    async def _get_recent_predictions(self, user_id: str, limit: int = 3) -> list:
        result = await self.db.execute(
            select(HealthPrediction)
            .where(HealthPrediction.user_id == user_id)
            .order_by(HealthPrediction.created_at.desc())
            .limit(limit)
        )
        preds = []
        for p in result.scalars().all():
            preds.append({
                "prediction_date": p.prediction_date.isoformat() if p.prediction_date else None,
                "overall_risk_level": p.overall_risk_level,
                "overall_risk_score": p.overall_risk_score,
                "ai_summary": p.ai_summary,
            })
        return preds

    async def _store_prediction(self, user_id: str, result: dict, health_data: dict) -> HealthPrediction:
        analysis = result["analysis"]
        cat_scores = analysis.get("category_scores", {})

        prediction = HealthPrediction(
            user_id=user_id,
            prediction_date=date.today(),
            analysis_window_start=date.fromisoformat(health_data["period_start"]),
            analysis_window_end=date.fromisoformat(health_data["period_end"]),
            overall_risk_level=analysis.get("overall_risk_level", "low"),
            overall_risk_score=analysis.get("overall_risk_score", 0),
            burnout_risk_score=cat_scores.get("burnout_risk"),
            illness_risk_score=cat_scores.get("illness_risk"),
            sleep_quality_score=cat_scores.get("sleep_quality"),
            stress_management_score=cat_scores.get("stress_management"),
            physical_readiness_score=cat_scores.get("physical_readiness"),
            ai_summary=analysis.get("summary", ""),
            ai_detailed_analysis=analysis.get("detailed_analysis"),
            ai_model_used=result.get("model_used"),
            key_insights=analysis.get("key_insights"),
            detected_trends=analysis.get("detected_trends"),
        )
        self.db.add(prediction)
        await self.db.flush()
        await self.db.refresh(prediction)
        return prediction

    async def _store_recommendations(self, user_id: str, prediction_id, result: dict) -> list:
        analysis = result["analysis"]
        recs_data = analysis.get("recommendations", [])
        recommendations = []

        for rec_data in recs_data:
            rec = Recommendation(
                user_id=user_id,
                prediction_id=prediction_id,
                category=rec_data.get("category", "lifestyle"),
                title=rec_data.get("title", ""),
                description=rec_data.get("description", ""),
                priority=rec_data.get("priority", "medium"),
                action_type=rec_data.get("action_type", "habit"),
                duration_suggestion=rec_data.get("duration_suggestion"),
                difficulty_level=rec_data.get("difficulty_level"),
                status="active",
            )
            self.db.add(rec)
            recommendations.append(rec)

        await self.db.flush()
        return recommendations
