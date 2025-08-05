from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from core.models.base import BaseModel


class OrganizationModel(BaseModel):
    """Модель клиента"""

    __tablename__ = "organizations"

    title: Mapped[str] = mapped_column(String, nullable=False)


    activity: Mapped[list["ActivityModel"]] = relationship(  # type: ignore # noqa: F821
        "ActivityModel",
        back_populates="organizations",
        foreign_keys="ActivityModel.organization_id"
    )
    phones: Mapped[list["PhoneNumberModel"]] = relationship(  # type: ignore # noqa: F821
        "PhoneNumberModel",
        back_populates="phones",
        foreign_keys="PhoneNumberModel.organization_id"
    )
    building: Mapped["BuildingModel"] = relationship(  # type: ignore # noqa: F821
        "BuildingModel",
        back_populates="organizations",
        foreign_keys="BuildingModel.organization_id"
    )
