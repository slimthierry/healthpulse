from datetime import date, datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class RecommendationResponse(BaseModel):
    id: UUID
    category: str
    title: str
    description: str
    priority: str
    action_type: str
    duration_suggestion: Optional[str] = None
    difficulty_level: Optional[str] = None
    status: str
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    effectiveness_rating: Optional[int] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class RecommendationStatusUpdate(BaseModel):
    status: str  # active, completed, skipped


class TrackingEntry(BaseModel):
    tracked_date: date
    is_completed: bool
    notes: Optional[str] = None
    mood_before: Optional[int] = None
    mood_after: Optional[int] = None


class FeedbackUpdate(BaseModel):
    effectiveness_rating: int  # 1-5
    user_feedback: Optional[str] = None
