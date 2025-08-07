from contextlib import asynccontextmanager
from src.exceptions.exception_handlers import common_exception_handler, CommonHTTPException
from src.app.services.exceptions.base import BaseServiceException
from fastapi import Request

import uvicorn
from src.api.routes import router
from fastapi import FastAPI
from fastapi.responses import ORJSONResponse

from src.core.config import settings


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield


app = FastAPI(
    lifespan=lifespan,
    title=settings.project_name,
    default_response_class=ORJSONResponse,
    docs_url='/docs',
    openapi_url='/openapi.json'
)


app.include_router(router)


@app.exception_handler(BaseServiceException)
async def base_service_exception_handler(request: Request, exc: BaseServiceException):
    return ORJSONResponse(
        status_code=500,
        content={"detail": str(exc)},
    )


if __name__ == "__main__":
    uvicorn.run(
        'main:app',
        host=settings.app_host,
        port=settings.app_port
    )
