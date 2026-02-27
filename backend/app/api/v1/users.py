from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.config.database import get_db
from app.core.security import get_current_user
from app.models.user_models import User
from app.schemas.user_schemas import OnboardingRequest, UserProfileUpdate, UserResponse
from app.services.user_service import UserService
from app.utils.response_helper import APIResponse

router = APIRouter()


@router.get("/profile")
async def get_profile(current_user: User = Depends(get_current_user)):
    return APIResponse.success(
        data=UserResponse.model_validate(current_user).model_dump()
    )


@router.put("/profile")
async def update_profile(
    data: UserProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    user = await UserService.update_profile(db, current_user, data)
    return APIResponse.success(
        data=UserResponse.model_validate(user).model_dump(),
        message="Profile updated successfully",
    )


@router.post("/onboarding")
async def complete_onboarding(
    data: OnboardingRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    user = await UserService.complete_onboarding(db, current_user, data)
    return APIResponse.success(
        data=UserResponse.model_validate(user).model_dump(),
        message="Onboarding completed",
    )
