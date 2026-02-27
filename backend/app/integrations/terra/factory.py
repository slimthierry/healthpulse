from app.config.settings import settings
from app.integrations.terra.mock_provider import MockHealthDataProvider


def get_health_data_provider():
    """Factory: returns mock or real provider based on configuration."""
    if settings.TERRA_USE_MOCK:
        return MockHealthDataProvider(
            scenario=settings.TERRA_MOCK_SCENARIO,
            seed=settings.TERRA_MOCK_SEED,
        )
    # Future: return TerraAPIClient(api_key=settings.TERRA_API_KEY, dev_id=settings.TERRA_DEV_ID)
    raise NotImplementedError("Real Terra API client not yet implemented. Set TERRA_USE_MOCK=true.")
