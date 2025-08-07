from fastapi import APIRouter

from src.api.v1.endpoints.organizations import router as organization_router


router = APIRouter(prefix='/v1')

router.include_router(organization_router)
