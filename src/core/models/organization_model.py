from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.core.models.base import BaseModel
from src.core.models.association_tables import activities__organizations


class OrganizationModel(BaseModel):
    """Модель организации"""

    __tablename__ = "organizations"

    title: Mapped[str] = mapped_column(String, nullable=False)
    building_id: Mapped[int | None] = mapped_column(ForeignKey("buildings.id"), nullable=True)

    activities: Mapped[list["ActivityModel"]] = relationship(  # type: ignore # noqa: F821
        "ActivityModel",
        back_populates="organizations",
        secondary=activities__organizations,
        lazy="selectin"
    )
    phones: Mapped[list["PhoneNumberModel"]] = relationship(  # type: ignore # noqa: F821
        "PhoneNumberModel",
        back_populates="organization",
        lazy="selectin"
    )
    building: Mapped["BuildingModel"] = relationship(  # type: ignore # noqa: F821
        "BuildingModel",
        back_populates="organizations",
        lazy="selectin"
    )
