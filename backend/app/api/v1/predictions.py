from datetime import datetime, timezone

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.core.exceptions import NotFoundException
from app.core.security import get_current_user
from app.models.prediction_models import HealthPrediction
from app.models.user_models import User
from app.schemas.prediction_schemas import PredictionResponse
from app.utils.response_helper import APIResponse

router = APIRouter()


@router.get("")
async def list_predictions(
    limit: int = Query(default=10, le=50),
    offset: int = Query(default=0),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(HealthPrediction)
        .where(HealthPrediction.user_id == current_user.id, HealthPrediction.is_deleted == False)
        .order_by(HealthPrediction.created_at.desc())
        .offset(offset)
        .limit(limit)
    )
    predictions = [
        PredictionResponse.model_validate(p).model_dump() for p in result.scalars().all()
    ]
    return APIResponse.paginated(predictions, total=len(predictions), skip=offset, limit=limit)


@router.get("/latest")
async def get_latest_prediction(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(HealthPrediction)
        .where(HealthPrediction.user_id == current_user.id, HealthPrediction.is_deleted == False)
        .order_by(HealthPrediction.created_at.desc())
        .limit(1)
    )
    prediction = result.scalar_one_or_none()
    if not prediction:
        return APIResponse.success(data=None, message="No predictions yet")
    return APIResponse.success(data=PredictionResponse.model_validate(prediction).model_dump())


@router.get("/{prediction_id}")
async def get_prediction(
    prediction_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(HealthPrediction).where(
            HealthPrediction.id == prediction_id,
            HealthPrediction.user_id == current_user.id,
            HealthPrediction.is_deleted == False,
        )
    )
    prediction = result.scalar_one_or_none()
    if not prediction:
        raise NotFoundException("Prediction not found")
    return APIResponse.success(data=PredictionResponse.model_validate(prediction).model_dump())


@router.post("/{prediction_id}/acknowledge")
async def acknowledge_prediction(
    prediction_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(HealthPrediction).where(
            HealthPrediction.id == prediction_id,
            HealthPrediction.user_id == current_user.id,
        )
    )
    prediction = result.scalar_one_or_none()
    if not prediction:
        raise NotFoundException("Prediction not found")

    prediction.is_acknowledged = True
    prediction.acknowledged_at = datetime.now(timezone.utc)
    await db.flush()
    return APIResponse.success(message="Prediction acknowledged")


@router.post("/analyze-now")
async def trigger_analysis(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Trigger an on-demand health analysis using Claude API."""
    from app.integrations.claude.health_analyzer import HealthAnalyzer
    from app.integrations.claude.claude_client import ClaudeClient

    analyzer = HealthAnalyzer(db, ClaudeClient())
    result = await analyzer.analyze_user(str(current_user.id))
    return APIResponse.success(data=result, message="Analysis completed")
