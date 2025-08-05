from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from core.models.base import BaseModel


class PhoneNumberModel(BaseModel):
    """Модель клиента"""

    __tablename__ = "phone_numbers"

    phone: Mapped[str] = mapped_column(String, nullable=False)