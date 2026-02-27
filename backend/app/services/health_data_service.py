from datetime import date
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.health_data_models import ActivityData, HeartRateData, SleepData, StressData


class HealthDataService:
    @staticmethod
    async def get_sleep_data(
        db: AsyncSession, user_id: UUID, start_date: date, end_date: date
    ) -> list[SleepData]:
        result = await db.execute(
            select(SleepData)
            .where(
                SleepData.user_id == user_id,
                SleepData.date >= start_date,
                SleepData.date <= end_date,
                SleepData.is_deleted == False,
            )
            .order_by(SleepData.date.asc())
        )
        return list(result.scalars().all())

    @staticmethod
    async def get_stress_data(
        db: AsyncSession, user_id: UUID, start_date: date, end_date: date
    ) -> list[StressData]:
        result = await db.execute(
            select(StressData)
            .where(
                StressData.user_id == user_id,
                StressData.date >= start_date,
                StressData.date <= end_date,
                StressData.is_deleted == False,
            )
            .order_by(StressData.date.asc())
        )
        return list(result.scalars().all())

    @staticmethod
    async def get_heart_rate_data(
        db: AsyncSession, user_id: UUID, start_date: date, end_date: date
    ) -> list[HeartRateData]:
        result = await db.execute(
            select(HeartRateData)
            .where(
                HeartRateData.user_id == user_id,
                HeartRateData.date >= start_date,
                HeartRateData.date <= end_date,
                HeartRateData.is_deleted == False,
            )
            .order_by(HeartRateData.date.asc())
        )
        return list(result.scalars().all())

    @staticmethod
    async def get_activity_data(
        db: AsyncSession, user_id: UUID, start_date: date, end_date: date
    ) -> list[ActivityData]:
        result = await db.execute(
            select(ActivityData)
            .where(
                ActivityData.user_id == user_id,
                ActivityData.date >= start_date,
                ActivityData.date <= end_date,
                ActivityData.is_deleted == False,
            )
            .order_by(ActivityData.date.asc())
        )
        return list(result.scalars().all())

    @staticmethod
    async def upsert_sleep_data(db: AsyncSession, data: dict) -> SleepData:
        result = await db.execute(
            select(SleepData).where(
                SleepData.user_id == data["user_id"],
                SleepData.date == data["date"],
            )
        )
        existing = result.scalar_one_or_none()

        if existing:
            for key, value in data.items():
                if key != "user_id" and key != "date":
                    setattr(existing, key, value)
            await db.flush()
            return existing

        record = SleepData(**data)
        db.add(record)
        await db.flush()
        return record

    @staticmethod
    async def upsert_stress_data(db: AsyncSession, data: dict) -> StressData:
        result = await db.execute(
            select(StressData).where(
                StressData.user_id == data["user_id"],
                StressData.date == data["date"],
            )
        )
        existing = result.scalar_one_or_none()

        if existing:
            for key, value in data.items():
                if key != "user_id" and key != "date":
                    setattr(existing, key, value)
            await db.flush()
            return existing

        record = StressData(**data)
        db.add(record)
        await db.flush()
        return record

    @staticmethod
    async def upsert_heart_rate_data(db: AsyncSession, data: dict) -> HeartRateData:
        result = await db.execute(
            select(HeartRateData).where(
                HeartRateData.user_id == data["user_id"],
                HeartRateData.date == data["date"],
            )
        )
        existing = result.scalar_one_or_none()

        if existing:
            for key, value in data.items():
                if key != "user_id" and key != "date":
                    setattr(existing, key, value)
            await db.flush()
            return existing

        record = HeartRateData(**data)
        db.add(record)
        await db.flush()
        return record

    @staticmethod
    async def upsert_activity_data(db: AsyncSession, data: dict) -> ActivityData:
        result = await db.execute(
            select(ActivityData).where(
                ActivityData.user_id == data["user_id"],
                ActivityData.date == data["date"],
            )
        )
        existing = result.scalar_one_or_none()

        if existing:
            for key, value in data.items():
                if key != "user_id" and key != "date":
                    setattr(existing, key, value)
            await db.flush()
            return existing

        record = ActivityData(**data)
        db.add(record)
        await db.flush()
        return record
