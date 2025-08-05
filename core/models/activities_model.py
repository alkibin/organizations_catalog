from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from core.models.base import BaseModel


class ActivityModel(BaseModel):
    """Модель клиента"""

    __tablename__ = "activities"

    title: Mapped[str] = mapped_column(String, nullable=False)
    activity: Mapped[str] = mapped_column(String, nullable=False)  # type: ignore # noqa: F821

    parent_id: Mapped[int | None] = mapped_column(ForeignKey("activities.id"), nullable=True)

    parent: Mapped["ActivityModel"] = relationship("ActivityModel", remote_side=[id], backref="children")