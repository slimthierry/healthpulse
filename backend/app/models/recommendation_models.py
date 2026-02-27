from sqlalchemy import Boolean, Column, Date, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Recommendation(BaseModel):
    __tablename__ = "recommendations"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    prediction_id = Column(UUID(as_uuid=True), ForeignKey("health_predictions.id"), nullable=True)

    category = Column(String(50), nullable=False)
    title = Column(String(300), nullable=False)
    description = Column(Text, nullable=False)
    priority = Column(String(20), nullable=False)

    action_type = Column(String(50), nullable=False)
    duration_suggestion = Column(String(100), nullable=True)
    difficulty_level = Column(String(20), nullable=True)

    status = Column(String(30), default="active")
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    expires_at = Column(DateTime(timezone=True), nullable=True)

    effectiveness_rating = Column(Integer, nullable=True)
    user_feedback = Column(Text, nullable=True)

    user = relationship("User", back_populates="recommendations")
    prediction = relationship("HealthPrediction", back_populates="recommendations")
    tracking_entries = relationship("RecommendationTracking", back_populates="recommendation", lazy="selectin")


class RecommendationTracking(BaseModel):
    __tablename__ = "recommendation_tracking"

    recommendation_id = Column(UUID(as_uuid=True), ForeignKey("recommendations.id"), nullable=False)

    tracked_date = Column(Date, nullable=False)
    is_completed = Column(Boolean, default=False)
    notes = Column(Text, nullable=True)
    mood_before = Column(Integer, nullable=True)
    mood_after = Column(Integer, nullable=True)

    recommendation = relationship("Recommendation", back_populates="tracking_entries")

    __table_args__ = (
        UniqueConstraint("recommendation_id", "tracked_date", name="uq_tracking_rec_date"),
    )
