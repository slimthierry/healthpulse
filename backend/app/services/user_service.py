from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user_models import User
from app.schemas.user_schemas import OnboardingRequest, UserProfileUpdate


class UserService:
    @staticmethod
    async def update_profile(db: AsyncSession, user: User, data: UserProfileUpdate) -> User:
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(user, key, value)
        await db.flush()
        await db.refresh(user)
        return user

    @staticmethod
    async def complete_onboarding(db: AsyncSession, user: User, data: OnboardingRequest) -> User:
        user.date_of_birth = data.date_of_birth
        user.gender = data.gender
        user.timezone = data.timezone
        user.is_onboarded = True
        await db.flush()
        await db.refresh(user)
        return user
