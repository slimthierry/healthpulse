from typing import Any, Optional

from pydantic import BaseModel


class HealthScore(BaseModel):
    overall: float
    sleep: float
    stress: float
    heart: float
    activity: float
    trend: str  # improving, stable, declining
    previous_score: float
    change_percent: float


class MetricSummary(BaseModel):
    metric_type: str
    current_value: float
    average_value: float
    min_value: float
    max_value: float
    unit: str
    trend: str
    change_percent: float
    data_points: int


class DashboardSummary(BaseModel):
    health_score: HealthScore
    metrics: list[MetricSummary]
    recent_predictions: list[Any]
    active_recommendations: list[Any]
    unread_alerts_count: int
    streak_days: int


class TrendData(BaseModel):
    metric: str
    period: str
    data_points: list[dict]
    trend_direction: str
    change_percent: float
