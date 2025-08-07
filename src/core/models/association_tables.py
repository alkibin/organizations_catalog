from sqlalchemy import Column
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import Table

from src.core.models.base import BaseModel


# Связующая таблица между организациями и активностями
activities__organizations = Table(
    'activities__organizations',
    BaseModel.metadata,
    Column('organization_id', Integer, ForeignKey('organizations.id'), primary_key=True),
    Column('activity_id', Integer, ForeignKey('activities.id'), primary_key=True),
)
