from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.core.models.base import BaseModel
from src.core.models.association_tables import activities__organizations

class ActivityModel(BaseModel):
    """Модель видов деятельности"""

    __tablename__ = "activities"

    title: Mapped[str] = mapped_column(String, nullable=False)

    parent_id: Mapped[int | None] = mapped_column(ForeignKey("activities.id"), nullable=True)
    parent: Mapped["ActivityModel"] = relationship(
        back_populates="children",
        remote_side="ActivityModel.id",
        lazy='selectin'
    )
    children: Mapped[list["ActivityModel"]] = relationship(
        back_populates="parent",
    )
    organizations: Mapped[list["OrganizationModel"]] = relationship(  # type: ignore # noqa: F821
        "OrganizationModel",
        secondary=activities__organizations,
        back_populates="activities",
    )