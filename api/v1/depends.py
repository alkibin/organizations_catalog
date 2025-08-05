from typing import Annotated

from fastapi import Depends

from app.services import OrganizationService

AnnOrganizationService = Annotated[OrganizationService, Depends(OrganizationService)]
