from datetime import date, datetime
from typing import Any, Optional
from uuid import UUID

from pydantic import BaseModel


class SleepDataResponse(BaseModel):
    id: UUID
    date: date
    start_time: datetime
    end_time: datetime
    total_sleep_duration: Optional[int] = None
    deep_sleep_duration: Optional[int] = None
    light_sleep_duration: Optional[int] = None
    rem_sleep_duration: Optional[int] = None
    awake_duration: Optional[int] = None
    sleep_score: Optional[float] = None
    sleep_efficiency: Optional[float] = None
    avg_hr_bpm: Optional[float] = None
    resting_hr_bpm: Optional[float] = None
    avg_hrv_rmssd: Optional[float] = None
    hr_samples: Optional[list[Any]] = None

    model_config = {"from_attributes": True}


class StressDataResponse(BaseModel):
    id: UUID
    date: date
    stress_score: Optional[float] = None
    max_stress_level: Optional[float] = None
    avg_stress_level: Optional[float] = None
    low_stress_duration: Optional[int] = None
    medium_stress_duration: Optional[int] = None
    high_stress_duration: Optional[int] = None
    total_stress_duration: Optional[int] = None
    stress_samples: Optional[list[Any]] = None

    model_config = {"from_attributes": True}


class HeartRateDataResponse(BaseModel):
    id: UUID
    date: date
    avg_hr_bpm: Optional[float] = None
    max_hr_bpm: Optional[float] = None
    min_hr_bpm: Optional[float] = None
    resting_hr_bpm: Optional[float] = None
    avg_hrv_rmssd: Optional[float] = None
    avg_hrv_sdnn: Optional[float] = None
    hr_samples: Optional[list[Any]] = None
    hrv_samples: Optional[list[Any]] = None

    model_config = {"from_attributes": True}


class ActivityDataResponse(BaseModel):
    id: UUID
    date: date
    activity_type: Optional[str] = None
    duration_seconds: Optional[int] = None
    total_burned_calories: Optional[float] = None
    distance_meters: Optional[float] = None
    steps: Optional[int] = None
    avg_hr_bpm: Optional[float] = None
    activity_score: Optional[float] = None
    recovery_score: Optional[float] = None

    model_config = {"from_attributes": True}


class DateRangeQuery(BaseModel):
    start_date: date
    end_date: date
