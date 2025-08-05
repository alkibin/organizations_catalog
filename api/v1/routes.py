from fastapi import APIRouter

from api.v1.endpoints.organizations import router as organization_router


router = APIRouter(prefix='/v1', tags=['v1'])
router.include_router(organization_router)
