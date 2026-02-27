from sqlalchemy import Column, Date, DateTime, Float, ForeignKey, Index, Integer, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSON, UUID
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class SleepData(BaseModel):
    __tablename__ = "sleep_data"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    source_device_id = Column(UUID(as_uuid=True), ForeignKey("connected_devices.id"), nullable=True)

    date = Column(Date, nullable=False, index=True)
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=False)

    # Durations in seconds
    total_sleep_duration = Column(Integer, nullable=True)
    deep_sleep_duration = Column(Integer, nullable=True)
    light_sleep_duration = Column(Integer, nullable=True)
    rem_sleep_duration = Column(Integer, nullable=True)
    awake_duration = Column(Integer, nullable=True)
    time_to_fall_asleep = Column(Integer, nullable=True)

    # Quality
    sleep_score = Column(Float, nullable=True)
    sleep_efficiency = Column(Float, nullable=True)

    # Heart rate during sleep
    avg_hr_bpm = Column(Float, nullable=True)
    min_hr_bpm = Column(Float, nullable=True)
    max_hr_bpm = Column(Float, nullable=True)
    resting_hr_bpm = Column(Float, nullable=True)

    # HRV
    avg_hrv_rmssd = Column(Float, nullable=True)
    avg_hrv_sdnn = Column(Float, nullable=True)

    # Respiration
    avg_breaths_per_min = Column(Float, nullable=True)
    avg_spo2_percentage = Column(Float, nullable=True)

    # Detailed samples (JSON for charts)
    hr_samples = Column(JSON, nullable=True)
    hrv_samples = Column(JSON, nullable=True)
    spo2_samples = Column(JSON, nullable=True)

    terra_summary_id = Column(String(255), nullable=True, unique=True)

    user = relationship("User", back_populates="sleep_data")

    __table_args__ = (
        UniqueConstraint("user_id", "date", name="uq_sleep_user_date"),
        Index("ix_sleep_user_date_range", "user_id", "date"),
    )


class StressData(BaseModel):
    __tablename__ = "stress_data"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    source_device_id = Column(UUID(as_uuid=True), ForeignKey("connected_devices.id"), nullable=True)

    date = Column(Date, nullable=False, index=True)

    stress_score = Column(Float, nullable=True)
    max_stress_level = Column(Float, nullable=True)
    avg_stress_level = Column(Float, nullable=True)
    rest_stress_duration = Column(Integer, nullable=True)
    activity_stress_duration = Column(Integer, nullable=True)
    low_stress_duration = Column(Integer, nullable=True)
    medium_stress_duration = Column(Integer, nullable=True)
    high_stress_duration = Column(Integer, nullable=True)
    total_stress_duration = Column(Integer, nullable=True)

    stress_samples = Column(JSON, nullable=True)

    user = relationship("User", back_populates="stress_data")

    __table_args__ = (
        UniqueConstraint("user_id", "date", name="uq_stress_user_date"),
    )


class HeartRateData(BaseModel):
    __tablename__ = "heart_rate_data"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    source_device_id = Column(UUID(as_uuid=True), ForeignKey("connected_devices.id"), nullable=True)

    date = Column(Date, nullable=False, index=True)

    avg_hr_bpm = Column(Float, nullable=True)
    max_hr_bpm = Column(Float, nullable=True)
    min_hr_bpm = Column(Float, nullable=True)
    resting_hr_bpm = Column(Float, nullable=True)

    avg_hrv_rmssd = Column(Float, nullable=True)
    avg_hrv_sdnn = Column(Float, nullable=True)

    hr_samples = Column(JSON, nullable=True)
    hrv_samples = Column(JSON, nullable=True)

    user = relationship("User", back_populates="heart_rate_data")

    __table_args__ = (
        UniqueConstraint("user_id", "date", name="uq_hr_user_date"),
    )


class ActivityData(BaseModel):
    __tablename__ = "activity_data"

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    source_device_id = Column(UUID(as_uuid=True), ForeignKey("connected_devices.id"), nullable=True)

    date = Column(Date, nullable=False, index=True)

    activity_type = Column(String(100), nullable=True)
    start_time = Column(DateTime(timezone=True), nullable=True)
    end_time = Column(DateTime(timezone=True), nullable=True)
    duration_seconds = Column(Integer, nullable=True)

    total_burned_calories = Column(Float, nullable=True)
    net_activity_calories = Column(Float, nullable=True)

    distance_meters = Column(Float, nullable=True)
    steps = Column(Integer, nullable=True)

    avg_hr_bpm = Column(Float, nullable=True)
    max_hr_bpm = Column(Float, nullable=True)
    strain_level = Column(Float, nullable=True)

    activity_score = Column(Float, nullable=True)
    readiness_score = Column(Float, nullable=True)
    recovery_score = Column(Float, nullable=True)

    terra_summary_id = Column(String(255), nullable=True, unique=True)

    user = relationship("User", back_populates="activity_data")

    __table_args__ = (
        Index("ix_activity_user_date", "user_id", "date"),
    )
