import pytest
from httpx import AsyncClient


class TestDashboardSummary:
    async def test_get_dashboard_summary(self, client: AsyncClient, auth_headers: dict):
        response = await client.get("/api/v1/dashboard/summary", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        summary = data["data"]
        assert "health_score" in summary
        assert "metrics" in summary
        assert "recent_predictions" in summary
        assert "active_recommendations" in summary
        assert "unread_alerts_count" in summary
        assert "streak_days" in summary

    async def test_get_dashboard_summary_with_period(self, client: AsyncClient, auth_headers: dict):
        response = await client.get(
            "/api/v1/dashboard/summary",
            params={"period": "30d"},
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    async def test_get_dashboard_summary_24h(self, client: AsyncClient, auth_headers: dict):
        response = await client.get(
            "/api/v1/dashboard/summary",
            params={"period": "24h"},
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    async def test_get_dashboard_health_score_structure(self, client: AsyncClient, auth_headers: dict):
        response = await client.get("/api/v1/dashboard/summary", headers=auth_headers)
        assert response.status_code == 200
        health_score = response.json()["data"]["health_score"]
        assert "overall" in health_score
        assert "sleep" in health_score
        assert "stress" in health_score
        assert "heart" in health_score
        assert "activity" in health_score
        assert "trend" in health_score

    async def test_get_dashboard_unauthorized(self, client: AsyncClient):
        response = await client.get("/api/v1/dashboard/summary")
        assert response.status_code in (401, 403)

    async def test_get_dashboard_invalid_token(self, client: AsyncClient):
        response = await client.get(
            "/api/v1/dashboard/summary",
            headers={"Authorization": "Bearer bad-token"},
        )
        assert response.status_code == 401
