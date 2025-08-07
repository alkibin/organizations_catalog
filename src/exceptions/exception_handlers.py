from fastapi import HTTPException, Request
from src.app.services.exceptions.base import BaseServiceException
from starlette.responses import JSONResponse



class CommonHTTPException(HTTPException):
    def __init__(
        self,
        detail: str = "Internal server error",
        status_code: int = 500,
        headers: dict | None = None,
        error_code: str | None = None,
        **extra
    ):
        super().__init__(
            status_code=status_code,
            detail=detail,
            headers=headers
        )
        self.error_code = error_code
        self.extra = extra

async def common_exception_handler(request: Request, exc: CommonHTTPException):
    content = {
        "error": {
            "message": exc.detail,
            "code": exc.error_code or "internal_error",
            "details": exc.extra
        }
    }
    return JSONResponse(
        status_code=exc.status_code,
        content=content,
        headers=exc.headers
    )
