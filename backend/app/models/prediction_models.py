from sqlalchemy import Boolean, Column, Date, DateTime, Float, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSON, UUID
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class HealthPrediction(BaseModel):
    __tablename__ = "health_predictions"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)

    prediction_date = Column(Date, nullable=False, index=True)
    analysis_window_start = Column(Date, nullable=False)
    analysis_window_end = Column(Date, nullable=False)

    # Risk assessment
    overall_risk_level = Column(String(20), nullable=False)
    overall_risk_score = Column(Float, nullable=False)

    # Category scores (0-100)
    burnout_risk_score = Column(Float, nullable=True)
    illness_risk_score = Column(Float, nullable=True)
    sleep_quality_score = Column(Float, nullable=True)
    stress_management_score = Column(Float, nullable=True)
    physical_readiness_score = Column(Float, nullable=True)

    # AI analysis
    ai_summary = Column(Text, nullable=False)
    ai_detailed_analysis = Column(Text, nullable=True)
    ai_model_used = Column(String(100), nullable=True)

    # Structured insights
    key_insights = Column(JSON, nullable=True)
    detected_trends = Column(JSON, nullable=True)

    is_acknowledged = Column(Boolean, default=False)
    acknowledged_at = Column(DateTime(timezone=True), nullable=True)

    user = relationship("User", back_populates="predictions")
    recommendations = relationship("Recommendation", back_populates="prediction", lazy="selectin")
