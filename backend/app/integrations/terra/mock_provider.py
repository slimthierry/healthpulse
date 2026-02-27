import random
from datetime import date, datetime, timedelta
from typing import Optional

from app.integrations.terra.base_provider import (
    TerraActivityPayload,
    TerraHeartRatePayload,
    TerraSleepPayload,
    TerraStressPayload,
)


class MockScenario:
    HEALTHY = "healthy"
    DECLINING_SLEEP = "declining_sleep"
    HIGH_STRESS = "high_stress"
    PRE_BURNOUT = "pre_burnout"
    RECOVERING = "recovering"


class MockHealthDataProvider:
    """Generates realistic mock health data with configurable health scenarios."""

    def __init__(self, scenario: str = MockScenario.HEALTHY, seed: Optional[int] = None):
        self.scenario = scenario
        self._rng = random.Random(seed)
        self._baselines = {
            "resting_hr": 62,
            "avg_hrv_rmssd": 45,
            "deep_sleep_pct": 0.20,
            "rem_sleep_pct": 0.22,
            "light_sleep_pct": 0.48,
            "total_sleep_hours": 7.5,
            "stress_score_base": 30,
            "daily_steps": 8000,
            "sleep_score_base": 82,
        }

    def _degradation(self, day_index: int) -> float:
        if self.scenario == MockScenario.HEALTHY:
            return 1.0 + self._rng.gauss(0, 0.02)
        elif self.scenario == MockScenario.DECLINING_SLEEP:
            return max(0.6, 1.0 - (day_index * 0.02))
        elif self.scenario == MockScenario.HIGH_STRESS:
            return max(0.7, 1.0 - (day_index * 0.015))
        elif self.scenario == MockScenario.PRE_BURNOUT:
            return max(0.5, 1.0 - (day_index * 0.03))
        elif self.scenario == MockScenario.RECOVERING:
            return min(1.0, 0.6 + (day_index * 0.02))
        return 1.0

    async def get_sleep_data(
        self, user_id: str, start_date: date, end_date: date
    ) -> list[TerraSleepPayload]:
        results = []
        current = start_date
        day_index = 0

        while current <= end_date:
            d = self._degradation(day_index)
            total_sec = int(
                max(3600, (self._baselines["total_sleep_hours"] * d + self._rng.gauss(0, 0.3)) * 3600)
            )

            bedtime_hour = 22
            bedtime_min = 30 + self._rng.randint(-30, 30)
            wake_offset_min = self._rng.randint(-30, 60)

            sleep_start = datetime(current.year, current.month, current.day, bedtime_hour, 0) + timedelta(minutes=bedtime_min)
            sleep_end = sleep_start + timedelta(seconds=total_sec + self._rng.randint(600, 1800))

            resting_hr = self._baselines["resting_hr"] / d + self._rng.gauss(0, 1)

            results.append(TerraSleepPayload(
                start_time=sleep_start.isoformat(),
                end_time=sleep_end.isoformat(),
                total_sleep_duration=total_sec,
                deep_sleep_duration=int(total_sec * self._baselines["deep_sleep_pct"] * d),
                light_sleep_duration=int(total_sec * self._baselines["light_sleep_pct"]),
                rem_sleep_duration=int(total_sec * self._baselines["rem_sleep_pct"] * d),
                awake_duration=int(max(0, self._rng.gauss(1800, 600) / d)),
                time_to_fall_asleep=int(max(60, self._rng.gauss(600, 180) / d)),
                sleep_score=max(0, min(100, self._baselines["sleep_score_base"] * d + self._rng.gauss(0, 3))),
                sleep_efficiency=max(60, min(99, 90 * d + self._rng.gauss(0, 2))),
                heart_rate_data={
                    "avg_hr_bpm": round(resting_hr + 3, 1),
                    "min_hr_bpm": round(resting_hr - 8, 1),
                    "max_hr_bpm": round(resting_hr + 15, 1),
                    "resting_hr_bpm": round(resting_hr, 1),
                },
                hrv_data={
                    "avg_hrv_rmssd": round(self._baselines["avg_hrv_rmssd"] * d + self._rng.gauss(0, 2), 1),
                    "avg_hrv_sdnn": round(self._baselines["avg_hrv_rmssd"] * 1.2 * d + self._rng.gauss(0, 2), 1),
                },
                respiration_data={
                    "avg_breaths_per_min": round(14 + self._rng.gauss(0, 1), 1),
                    "avg_spo2": round(96.5 + self._rng.gauss(0, 0.5), 1),
                },
                hr_samples=[],
                hrv_samples=[],
                spo2_samples=[],
                terra_summary_id=f"mock_sleep_{user_id}_{current.isoformat()}",
            ))
            current += timedelta(days=1)
            day_index += 1

        return results

    async def get_stress_data(
        self, user_id: str, start_date: date, end_date: date
    ) -> list[TerraStressPayload]:
        results = []
        current = start_date
        day_index = 0

        while current <= end_date:
            d = self._degradation(day_index)
            base_stress = self._baselines["stress_score_base"]
            # Higher stress when degraded (invert degradation)
            stress = max(0, min(100, base_stress / d + self._rng.gauss(0, 5)))
            total_dur = 16 * 3600  # 16 waking hours

            high_pct = max(0, min(0.4, (1 - d) * 0.5))
            med_pct = max(0.1, 0.3 - high_pct * 0.5)
            low_pct = max(0, 1 - high_pct - med_pct - 0.2)

            results.append(TerraStressPayload(
                date=current.isoformat(),
                stress_score=round(stress, 1),
                max_stress_level=round(min(100, stress + self._rng.gauss(15, 5)), 1),
                avg_stress_level=round(stress, 1),
                rest_stress_duration=int(total_dur * 0.2),
                activity_stress_duration=int(total_dur * 0.1),
                low_stress_duration=int(total_dur * low_pct),
                medium_stress_duration=int(total_dur * med_pct),
                high_stress_duration=int(total_dur * high_pct),
                total_stress_duration=total_dur,
                stress_samples=[],
            ))
            current += timedelta(days=1)
            day_index += 1

        return results

    async def get_heart_rate_data(
        self, user_id: str, start_date: date, end_date: date
    ) -> list[TerraHeartRatePayload]:
        results = []
        current = start_date
        day_index = 0

        while current <= end_date:
            d = self._degradation(day_index)
            resting = self._baselines["resting_hr"] / d + self._rng.gauss(0, 1)

            results.append(TerraHeartRatePayload(
                date=current.isoformat(),
                avg_hr_bpm=round(resting + 10 + self._rng.gauss(0, 3), 1),
                max_hr_bpm=round(resting + 60 + self._rng.gauss(0, 10), 1),
                min_hr_bpm=round(max(40, resting - 10 + self._rng.gauss(0, 2)), 1),
                resting_hr_bpm=round(resting, 1),
                avg_hrv_rmssd=round(self._baselines["avg_hrv_rmssd"] * d + self._rng.gauss(0, 3), 1),
                avg_hrv_sdnn=round(self._baselines["avg_hrv_rmssd"] * 1.2 * d + self._rng.gauss(0, 3), 1),
                hr_samples=[],
                hrv_samples=[],
            ))
            current += timedelta(days=1)
            day_index += 1

        return results

    async def get_activity_data(
        self, user_id: str, start_date: date, end_date: date
    ) -> list[TerraActivityPayload]:
        results = []
        current = start_date
        day_index = 0

        while current <= end_date:
            d = self._degradation(day_index)
            steps = int(max(1000, self._baselines["daily_steps"] * d + self._rng.gauss(0, 1000)))
            calories = round(steps * 0.04 + self._rng.gauss(200, 50), 0)
            distance = round(steps * 0.75, 0)  # ~0.75m per step

            results.append(TerraActivityPayload(
                date=current.isoformat(),
                activity_type="daily",
                duration_seconds=int(steps / 100 * 60),  # rough estimate
                total_burned_calories=calories,
                net_activity_calories=round(calories * 0.6, 0),
                distance_meters=distance,
                steps=steps,
                avg_hr_bpm=round(self._baselines["resting_hr"] / d + 20 + self._rng.gauss(0, 5), 1),
                max_hr_bpm=round(self._baselines["resting_hr"] / d + 70 + self._rng.gauss(0, 10), 1),
                strain_level=round(max(0, min(21, 10 / d + self._rng.gauss(0, 2))), 1),
                activity_score=round(max(0, min(100, 75 * d + self._rng.gauss(0, 5))), 1),
                readiness_score=round(max(0, min(100, 80 * d + self._rng.gauss(0, 5))), 1),
                recovery_score=round(max(0, min(100, 70 * d + self._rng.gauss(0, 5))), 1),
                terra_summary_id=f"mock_activity_{user_id}_{current.isoformat()}",
            ))
            current += timedelta(days=1)
            day_index += 1

        return results
