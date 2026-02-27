from sqlalchemy import Boolean, Column, Date, String
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class User(BaseModel):
    __tablename__ = "users"

    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(200), nullable=True)
    date_of_birth = Column(Date, nullable=True)
    gender = Column(String(20), nullable=True)
    timezone = Column(String(50), default="UTC")
    is_active = Column(Boolean, default=True)
    is_onboarded = Column(Boolean, default=False)

    connected_devices = relationship("ConnectedDevice", back_populates="user", lazy="selectin")
    sleep_data = relationship("SleepData", back_populates="user", lazy="selectin")
    stress_data = relationship("StressData", back_populates="user", lazy="selectin")
    heart_rate_data = relationship("HeartRateData", back_populates="user", lazy="selectin")
    activity_data = relationship("ActivityData", back_populates="user", lazy="selectin")
    predictions = relationship("HealthPrediction", back_populates="user", lazy="selectin")
    recommendations = relationship("Recommendation", back_populates="user", lazy="selectin")
    notifications = relationship("Notification", back_populates="user", lazy="selectin")
    notification_preferences = relationship(
        "NotificationPreferences", back_populates="user", uselist=False, lazy="selectin"
    )
