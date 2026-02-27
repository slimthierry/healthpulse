from datetime import datetime, time
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class NotificationResponse(BaseModel):
    id: UUID
    title: str
    message: str
    notification_type: str
    severity: str
    is_read: bool
    related_prediction_id: Optional[UUID] = None
    related_recommendation_id: Optional[UUID] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class NotificationPreferencesResponse(BaseModel):
    push_enabled: bool
    email_enabled: bool
    health_alerts_enabled: bool
    daily_summary_enabled: bool
    recommendation_reminders_enabled: bool
    weekly_report_enabled: bool
    quiet_hours_start: Optional[time] = None
    quiet_hours_end: Optional[time] = None
    preferred_summary_time: Optional[time] = None

    model_config = {"from_attributes": True}


class NotificationPreferencesUpdate(BaseModel):
    push_enabled: Optional[bool] = None
    email_enabled: Optional[bool] = None
    health_alerts_enabled: Optional[bool] = None
    daily_summary_enabled: Optional[bool] = None
    recommendation_reminders_enabled: Optional[bool] = None
    weekly_report_enabled: Optional[bool] = None
    quiet_hours_start: Optional[time] = None
    quiet_hours_end: Optional[time] = None
    preferred_summary_time: Optional[time] = None
