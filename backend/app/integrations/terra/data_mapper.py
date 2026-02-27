from datetime import date, datetime
from uuid import UUID

from app.integrations.terra.base_provider import (
    TerraActivityPayload,
    TerraHeartRatePayload,
    TerraSleepPayload,
    TerraStressPayload,
)


class TerraDataMapper:
    """Maps Terra payloads to dicts suitable for SQLAlchemy model creation."""

    @staticmethod
    def map_sleep_payload(payload: TerraSleepPayload, user_id: UUID, device_id: UUID = None) -> dict:
        start_dt = datetime.fromisoformat(payload.start_time)
        return {
            "user_id": user_id,
            "source_device_id": device_id,
            "date": start_dt.date(),
            "start_time": start_dt,
            "end_time": datetime.fromisoformat(payload.end_time),
            "total_sleep_duration": payload.total_sleep_duration,
            "deep_sleep_duration": payload.deep_sleep_duration,
            "light_sleep_duration": payload.light_sleep_duration,
            "rem_sleep_duration": payload.rem_sleep_duration,
            "awake_duration": payload.awake_duration,
            "time_to_fall_asleep": payload.time_to_fall_asleep,
            "sleep_score": payload.sleep_score,
            "sleep_efficiency": payload.sleep_efficiency,
            "avg_hr_bpm": payload.heart_rate_data.get("avg_hr_bpm"),
            "min_hr_bpm": payload.heart_rate_data.get("min_hr_bpm"),
            "max_hr_bpm": payload.heart_rate_data.get("max_hr_bpm"),
            "resting_hr_bpm": payload.heart_rate_data.get("resting_hr_bpm"),
            "avg_hrv_rmssd": payload.hrv_data.get("avg_hrv_rmssd"),
            "avg_hrv_sdnn": payload.hrv_data.get("avg_hrv_sdnn"),
            "avg_breaths_per_min": payload.respiration_data.get("avg_breaths_per_min"),
            "avg_spo2_percentage": payload.respiration_data.get("avg_spo2"),
            "hr_samples": payload.hr_samples,
            "hrv_samples": payload.hrv_samples,
            "spo2_samples": payload.spo2_samples,
            "terra_summary_id": payload.terra_summary_id,
        }

    @staticmethod
    def map_stress_payload(payload: TerraStressPayload, user_id: UUID, device_id: UUID = None) -> dict:
        return {
            "user_id": user_id,
            "source_device_id": device_id,
            "date": date.fromisoformat(payload.date),
            "stress_score": payload.stress_score,
            "max_stress_level": payload.max_stress_level,
            "avg_stress_level": payload.avg_stress_level,
            "rest_stress_duration": payload.rest_stress_duration,
            "activity_stress_duration": payload.activity_stress_duration,
            "low_stress_duration": payload.low_stress_duration,
            "medium_stress_duration": payload.medium_stress_duration,
            "high_stress_duration": payload.high_stress_duration,
            "total_stress_duration": payload.total_stress_duration,
            "stress_samples": payload.stress_samples,
        }

    @staticmethod
    def map_heart_rate_payload(
        payload: TerraHeartRatePayload, user_id: UUID, device_id: UUID = None
    ) -> dict:
        return {
            "user_id": user_id,
            "source_device_id": device_id,
            "date": date.fromisoformat(payload.date),
            "avg_hr_bpm": payload.avg_hr_bpm,
            "max_hr_bpm": payload.max_hr_bpm,
            "min_hr_bpm": payload.min_hr_bpm,
            "resting_hr_bpm": payload.resting_hr_bpm,
            "avg_hrv_rmssd": payload.avg_hrv_rmssd,
            "avg_hrv_sdnn": payload.avg_hrv_sdnn,
            "hr_samples": payload.hr_samples,
            "hrv_samples": payload.hrv_samples,
        }

    @staticmethod
    def map_activity_payload(
        payload: TerraActivityPayload, user_id: UUID, device_id: UUID = None
    ) -> dict:
        return {
            "user_id": user_id,
            "source_device_id": device_id,
            "date": date.fromisoformat(payload.date),
            "activity_type": payload.activity_type,
            "start_time": datetime.fromisoformat(payload.start_time) if payload.start_time else None,
            "end_time": datetime.fromisoformat(payload.end_time) if payload.end_time else None,
            "duration_seconds": payload.duration_seconds,
            "total_burned_calories": payload.total_burned_calories,
            "net_activity_calories": payload.net_activity_calories,
            "distance_meters": payload.distance_meters,
            "steps": payload.steps,
            "avg_hr_bpm": payload.avg_hr_bpm,
            "max_hr_bpm": payload.max_hr_bpm,
            "strain_level": payload.strain_level,
            "activity_score": payload.activity_score,
            "readiness_score": payload.readiness_score,
            "recovery_score": payload.recovery_score,
            "terra_summary_id": payload.terra_summary_id,
        }
