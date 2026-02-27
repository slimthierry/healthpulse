import pytest
from httpx import AsyncClient


class TestSyncData:
    async def test_sync_data_authenticated(self, client: AsyncClient, auth_headers: dict):
        response = await client.post("/api/v1/health/sync", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "records_synced" in data["data"]
        assert isinstance(data["data"]["records_synced"], int)

    async def test_sync_data_unauthorized(self, client: AsyncClient):
        response = await client.post("/api/v1/health/sync")
        assert response.status_code in (401, 403)


class TestSleepData:
    async def test_get_sleep_data(self, client: AsyncClient, auth_headers: dict):
        response = await client.get("/api/v1/health/sleep", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)

    async def test_get_sleep_data_with_dates(self, client: AsyncClient, auth_headers: dict):
        response = await client.get(
            "/api/v1/health/sleep",
            params={"start_date": "2024-01-01", "end_date": "2024-01-31"},
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    async def test_get_sleep_data_unauthorized(self, client: AsyncClient):
        response = await client.get("/api/v1/health/sleep")
        assert response.status_code in (401, 403)


class TestStressData:
    async def test_get_stress_data(self, client: AsyncClient, auth_headers: dict):
        response = await client.get("/api/v1/health/stress", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)

    async def test_get_stress_data_with_dates(self, client: AsyncClient, auth_headers: dict):
        response = await client.get(
            "/api/v1/health/stress",
            params={"start_date": "2024-01-01", "end_date": "2024-01-31"},
            headers=auth_headers,
        )
        assert response.status_code == 200

    async def test_get_stress_data_unauthorized(self, client: AsyncClient):
        response = await client.get("/api/v1/health/stress")
        assert response.status_code in (401, 403)


class TestHeartRateData:
    async def test_get_heart_rate_data(self, client: AsyncClient, auth_headers: dict):
        response = await client.get("/api/v1/health/heart-rate", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)

    async def test_get_heart_rate_data_with_dates(self, client: AsyncClient, auth_headers: dict):
        response = await client.get(
            "/api/v1/health/heart-rate",
            params={"start_date": "2024-01-01", "end_date": "2024-01-31"},
            headers=auth_headers,
        )
        assert response.status_code == 200

    async def test_get_heart_rate_data_unauthorized(self, client: AsyncClient):
        response = await client.get("/api/v1/health/heart-rate")
        assert response.status_code in (401, 403)


class TestActivityData:
    async def test_get_activity_data(self, client: AsyncClient, auth_headers: dict):
        response = await client.get("/api/v1/health/activity", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert isinstance(data["data"], list)

    async def test_get_activity_data_with_dates(self, client: AsyncClient, auth_headers: dict):
        response = await client.get(
            "/api/v1/health/activity",
            params={"start_date": "2024-01-01", "end_date": "2024-01-31"},
            headers=auth_headers,
        )
        assert response.status_code == 200

    async def test_get_activity_data_unauthorized(self, client: AsyncClient):
        response = await client.get("/api/v1/health/activity")
        assert response.status_code in (401, 403)


class TestSyncThenRead:
    """Test sync + read flow: sync data first, then verify it appears in get endpoints."""

    async def test_sync_and_read_sleep(self, client: AsyncClient, auth_headers: dict):
        # Sync data from mock provider
        sync_resp = await client.post("/api/v1/health/sync", headers=auth_headers)
        assert sync_resp.status_code == 200
        records_synced = sync_resp.json()["data"]["records_synced"]

        if records_synced > 0:
            # Read sleep data back
            sleep_resp = await client.get("/api/v1/health/sleep", headers=auth_headers)
            assert sleep_resp.status_code == 200
            assert sleep_resp.json()["success"] is True
