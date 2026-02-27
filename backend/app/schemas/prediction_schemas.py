from datetime import date, datetime
from typing import Any, Optional
from uuid import UUID

from pydantic import BaseModel


class PredictionResponse(BaseModel):
    id: UUID
    prediction_date: date
    analysis_window_start: date
    analysis_window_end: date
    overall_risk_level: str
    overall_risk_score: float
    burnout_risk_score: Optional[float] = None
    illness_risk_score: Optional[float] = None
    sleep_quality_score: Optional[float] = None
    stress_management_score: Optional[float] = None
    physical_readiness_score: Optional[float] = None
    ai_summary: str
    ai_detailed_analysis: Optional[str] = None
    key_insights: Optional[list[Any]] = None
    detected_trends: Optional[list[Any]] = None
    is_acknowledged: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class PredictionListResponse(BaseModel):
    items: list[PredictionResponse]
    total: int
