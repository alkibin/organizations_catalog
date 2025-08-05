from contextlib import asynccontextmanager

import uvicorn

from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import ORJSONResponse

import middlewares

from api.routes import router
from core.config import settings
from app.services.exceptions.base import BaseServiceException


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield


app = FastAPI(
    lifespan=lifespan,
    title=settings.project_name,
    default_response_class=ORJSONResponse,
)

app.include_router(router)


if __name__ == "__main__":
    uvicorn.run(
        'main:app',
        host=settings.app_host,
        port=settings.app_port
    )
