from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.core.models.base import BaseModel


class BuildingModel(BaseModel):
    """Модель здания"""

    __tablename__ = "buildings"

    country: Mapped[str] = mapped_column(String, nullable=False)
    city: Mapped[str] = mapped_column(String, nullable=False)
    street: Mapped[str] = mapped_column(String, nullable=False)
    house: Mapped[str] = mapped_column(String, nullable=False)
    lat: Mapped[float] = mapped_column(nullable=False)
    lon: Mapped[float] = mapped_column(nullable=False)

    organizations: Mapped[list["OrganizationModel"]] = relationship(  # type: ignore # noqa: F821
        "OrganizationModel",
        back_populates="building",
        lazy="selectin",
    )