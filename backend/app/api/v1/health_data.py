from datetime import date, timedelta

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.core.security import get_current_user
from app.models.user_models import User
from app.schemas.health_data_schemas import (
    ActivityDataResponse,
    HeartRateDataResponse,
    SleepDataResponse,
    StressDataResponse,
)
from app.services.health_data_service import HealthDataService
from app.utils.response_helper import APIResponse

router = APIRouter()


@router.get("/sleep")
async def get_sleep_data(
    start_date: date = Query(default=None),
    end_date: date = Query(default=None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if not start_date:
        start_date = date.today() - timedelta(days=7)
    if not end_date:
        end_date = date.today()

    data = await HealthDataService.get_sleep_data(db, current_user.id, start_date, end_date)
    return APIResponse.success(
        data=[SleepDataResponse.model_validate(d).model_dump() for d in data]
    )


@router.get("/sleep/{target_date}")
async def get_sleep_data_by_date(
    target_date: date,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    data = await HealthDataService.get_sleep_data(db, current_user.id, target_date, target_date)
    if not data:
        return APIResponse.success(data=None)
    return APIResponse.success(
        data=SleepDataResponse.model_validate(data[0]).model_dump()
    )


@router.get("/stress")
async def get_stress_data(
    start_date: date = Query(default=None),
    end_date: date = Query(default=None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if not start_date:
        start_date = date.today() - timedelta(days=7)
    if not end_date:
        end_date = date.today()

    data = await HealthDataService.get_stress_data(db, current_user.id, start_date, end_date)
    return APIResponse.success(
        data=[StressDataResponse.model_validate(d).model_dump() for d in data]
    )


@router.get("/stress/{target_date}")
async def get_stress_data_by_date(
    target_date: date,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    data = await HealthDataService.get_stress_data(db, current_user.id, target_date, target_date)
    if not data:
        return APIResponse.success(data=None)
    return APIResponse.success(
        data=StressDataResponse.model_validate(data[0]).model_dump()
    )


@router.get("/heart-rate")
async def get_heart_rate_data(
    start_date: date = Query(default=None),
    end_date: date = Query(default=None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if not start_date:
        start_date = date.today() - timedelta(days=7)
    if not end_date:
        end_date = date.today()

    data = await HealthDataService.get_heart_rate_data(db, current_user.id, start_date, end_date)
    return APIResponse.success(
        data=[HeartRateDataResponse.model_validate(d).model_dump() for d in data]
    )


@router.get("/heart-rate/{target_date}")
async def get_heart_rate_data_by_date(
    target_date: date,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    data = await HealthDataService.get_heart_rate_data(db, current_user.id, target_date, target_date)
    if not data:
        return APIResponse.success(data=None)
    return APIResponse.success(
        data=HeartRateDataResponse.model_validate(data[0]).model_dump()
    )


@router.get("/activity")
async def get_activity_data(
    start_date: date = Query(default=None),
    end_date: date = Query(default=None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if not start_date:
        start_date = date.today() - timedelta(days=7)
    if not end_date:
        end_date = date.today()

    data = await HealthDataService.get_activity_data(db, current_user.id, start_date, end_date)
    return APIResponse.success(
        data=[ActivityDataResponse.model_validate(d).model_dump() for d in data]
    )


@router.get("/activity/{target_date}")
async def get_activity_data_by_date(
    target_date: date,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    data = await HealthDataService.get_activity_data(db, current_user.id, target_date, target_date)
    if not data:
        return APIResponse.success(data=None)
    return APIResponse.success(
        data=ActivityDataResponse.model_validate(data[0]).model_dump()
    )


@router.post("/sync")
async def sync_health_data(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Trigger manual data sync from connected device (or mock provider)."""
    from app.integrations.terra.factory import get_health_data_provider
    from app.integrations.terra.data_mapper import TerraDataMapper

    provider = get_health_data_provider()
    end_date = date.today()
    start_date = end_date - timedelta(days=14)

    user_id_str = str(current_user.id)
    records_synced = 0

    # Sync sleep data
    sleep_payloads = await provider.get_sleep_data(user_id_str, start_date, end_date)
    for payload in sleep_payloads:
        mapped = TerraDataMapper.map_sleep_payload(payload, current_user.id)
        await HealthDataService.upsert_sleep_data(db, mapped)
        records_synced += 1

    # Sync stress data
    stress_payloads = await provider.get_stress_data(user_id_str, start_date, end_date)
    for payload in stress_payloads:
        mapped = TerraDataMapper.map_stress_payload(payload, current_user.id)
        await HealthDataService.upsert_stress_data(db, mapped)
        records_synced += 1

    # Sync heart rate data
    hr_payloads = await provider.get_heart_rate_data(user_id_str, start_date, end_date)
    for payload in hr_payloads:
        mapped = TerraDataMapper.map_heart_rate_payload(payload, current_user.id)
        await HealthDataService.upsert_heart_rate_data(db, mapped)
        records_synced += 1

    # Sync activity data
    activity_payloads = await provider.get_activity_data(user_id_str, start_date, end_date)
    for payload in activity_payloads:
        mapped = TerraDataMapper.map_activity_payload(payload, current_user.id)
        await HealthDataService.upsert_activity_data(db, mapped)
        records_synced += 1

    return APIResponse.success(
        data={"records_synced": records_synced},
        message=f"Synced {records_synced} health records",
    )
