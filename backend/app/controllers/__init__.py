from fastapi import APIRouter

from app.controllers.import auth, users, health_data, dashboard, predictions, recommendations, notifications

router = APIRouter(prefix="/api/v1")

router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
router.include_router(users.router, prefix="/users", tags=["Users"])
router.include_router(health_data.router, prefix="/health", tags=["Health Data"])
router.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
router.include_router(predictions.router, prefix="/predictions", tags=["Predictions"])
router.include_router(recommendations.router, prefix="/recommendations", tags=["Recommendations"])
router.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])
