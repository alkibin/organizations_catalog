import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import asyncio

from sqlalchemy import text

from src.core.database import Base
from src.core.database import engine
from core.models import *  # noqa


async def create_db():
    async with engine.begin() as conn:
        await conn.execute(text('CREATE SCHEMA IF NOT EXISTS public'))
        await conn.run_sync(Base.metadata.create_all)




if __name__ == "__main__":
    asyncio.run(create_db())