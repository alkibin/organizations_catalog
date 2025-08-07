from typing import Annotated

from fastapi import Depends

from src.app.services import OrganizationService

AnnOrganizationService = Annotated[OrganizationService, Depends(OrganizationService)]
