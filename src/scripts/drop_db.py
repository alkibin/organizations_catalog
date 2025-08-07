import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import asyncio

from sqlalchemy import text

from src.core.database import Base
from src.core.database import engine
from core.models import *  # noqa


async def drop_db():
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
        print("База данных успешно очищена через drop_all()")
    except Exception as e:
        print(e)
        print(f"Ошибка при drop_all: {e}")

        async with engine.connect() as conn:
            await conn.execute(text("DELETE SCHEMA IF EXISTS public CASCADE"))
        print("Схема public удалена")



if __name__ == "__main__":
    asyncio.run(drop_db())
