from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from src.core.models.base import BaseModel


class PhoneNumberModel(BaseModel):
    """Модель номера телефона"""

    __tablename__ = "phone_numbers"

    phone: Mapped[str] = mapped_column(String, nullable=False)
    organization_id: Mapped[int | None] = mapped_column(
        ForeignKey("organizations.id"), nullable=True
    )
    organization: Mapped["OrganizationModel"] = relationship(  # type: ignore # noqa: F821
        "OrganizationModel",
        back_populates="phones",
    )