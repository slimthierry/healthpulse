from typing import Any, Optional


class APIResponse:
    @staticmethod
    def success(data: Any = None, message: str = "Success") -> dict:
        response = {"success": True, "message": message}
        if data is not None:
            response["data"] = data
        return response

    @staticmethod
    def error(message: str = "Error", details: Optional[Any] = None) -> dict:
        response = {"success": False, "error": message}
        if details is not None:
            response["details"] = details
        return response

    @staticmethod
    def paginated(items: list, total: int, skip: int = 0, limit: int = 20) -> dict:
        return {
            "success": True,
            "data": {
                "items": items,
                "total": total,
                "skip": skip,
                "limit": limit,
            },
        }
