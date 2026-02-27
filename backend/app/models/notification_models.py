from sqlalchemy import Boolean, Column, DateTime, ForeignKey, String, Text, Time
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Notification(BaseModel):
    __tablename__ = "notifications"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)

    title = Column(String(300), nullable=False)
    message = Column(Text, nullable=False)
    notification_type = Column(String(50), nullable=False)
    severity = Column(String(20), default="info")

    related_prediction_id = Column(UUID(as_uuid=True), ForeignKey("health_predictions.id"), nullable=True)
    related_recommendation_id = Column(UUID(as_uuid=True), ForeignKey("recommendations.id"), nullable=True)

    is_read = Column(Boolean, default=False)
    read_at = Column(DateTime(timezone=True), nullable=True)
    is_push_sent = Column(Boolean, default=False)
    push_sent_at = Column(DateTime(timezone=True), nullable=True)

    scheduled_for = Column(DateTime(timezone=True), nullable=True)

    user = relationship("User", back_populates="notifications")


class NotificationPreferences(BaseModel):
    __tablename__ = "notification_preferences"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, unique=True)

    push_enabled = Column(Boolean, default=True)
    email_enabled = Column(Boolean, default=False)

    health_alerts_enabled = Column(Boolean, default=True)
    daily_summary_enabled = Column(Boolean, default=True)
    recommendation_reminders_enabled = Column(Boolean, default=True)
    weekly_report_enabled = Column(Boolean, default=True)

    quiet_hours_start = Column(Time, nullable=True)
    quiet_hours_end = Column(Time, nullable=True)
    preferred_summary_time = Column(Time, nullable=True)

    user = relationship("User", back_populates="notification_preferences")
