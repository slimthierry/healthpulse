from dataclasses import dataclass, field
from datetime import date
from typing import Optional, Protocol


@dataclass
class TerraSleepPayload:
    start_time: str
    end_time: str
    total_sleep_duration: int
    deep_sleep_duration: Optional[int] = None
    light_sleep_duration: Optional[int] = None
    rem_sleep_duration: Optional[int] = None
    awake_duration: Optional[int] = None
    time_to_fall_asleep: Optional[int] = None
    sleep_score: Optional[float] = None
    sleep_efficiency: Optional[float] = None
    heart_rate_data: dict = field(default_factory=dict)
    hrv_data: dict = field(default_factory=dict)
    respiration_data: dict = field(default_factory=dict)
    hr_samples: list = field(default_factory=list)
    hrv_samples: list = field(default_factory=list)
    spo2_samples: list = field(default_factory=list)
    terra_summary_id: Optional[str] = None


@dataclass
class TerraStressPayload:
    date: str
    stress_score: Optional[float] = None
    max_stress_level: Optional[float] = None
    avg_stress_level: Optional[float] = None
    rest_stress_duration: Optional[int] = None
    activity_stress_duration: Optional[int] = None
    low_stress_duration: Optional[int] = None
    medium_stress_duration: Optional[int] = None
    high_stress_duration: Optional[int] = None
    total_stress_duration: Optional[int] = None
    stress_samples: list = field(default_factory=list)


@dataclass
class TerraHeartRatePayload:
    date: str
    avg_hr_bpm: Optional[float] = None
    max_hr_bpm: Optional[float] = None
    min_hr_bpm: Optional[float] = None
    resting_hr_bpm: Optional[float] = None
    avg_hrv_rmssd: Optional[float] = None
    avg_hrv_sdnn: Optional[float] = None
    hr_samples: list = field(default_factory=list)
    hrv_samples: list = field(default_factory=list)


@dataclass
class TerraActivityPayload:
    date: str
    activity_type: Optional[str] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    duration_seconds: Optional[int] = None
    total_burned_calories: Optional[float] = None
    net_activity_calories: Optional[float] = None
    distance_meters: Optional[float] = None
    steps: Optional[int] = None
    avg_hr_bpm: Optional[float] = None
    max_hr_bpm: Optional[float] = None
    strain_level: Optional[float] = None
    activity_score: Optional[float] = None
    readiness_score: Optional[float] = None
    recovery_score: Optional[float] = None
    terra_summary_id: Optional[str] = None


class HealthDataProvider(Protocol):
    async def get_sleep_data(
        self, user_id: str, start_date: date, end_date: date
    ) -> list[TerraSleepPayload]: ...

    async def get_stress_data(
        self, user_id: str, start_date: date, end_date: date
    ) -> list[TerraStressPayload]: ...

    async def get_heart_rate_data(
        self, user_id: str, start_date: date, end_date: date
    ) -> list[TerraHeartRatePayload]: ...

    async def get_activity_data(
        self, user_id: str, start_date: date, end_date: date
    ) -> list[TerraActivityPayload]: ...
