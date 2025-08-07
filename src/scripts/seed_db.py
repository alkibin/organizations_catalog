import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import asyncio
import random

from faker import Faker
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.future import select

from src.core.config import settings
from src.core.models import *

faker = Faker("ru_RU")

DATABASE_URL = settings.DATABASE_URL

engine = create_async_engine(DATABASE_URL, echo=False)
async_session = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def seed_db():
    async with async_session() as session:
        # Создаем здания

        buildings = [
            BuildingModel(
                country="Россия",
                city=city,
                street=street,
                house=house,
                lat=lat,
                lon=lon
            ) for city, street, house, lat, lon in (
                ("Москва", "Большая Якиманка", "18", 55.739037119463866, 37.614825473267196),
                ("Москва", "Малая Полянка", "3", 55.73610553661599, 37.617619302175186),
                ("Москва", "Пятницкая", "61", 55.73269080742456, 37.62832756648475),
                ("Москва", "Шаболовка", "13c1", 55.72409342125292, 37.61343594203409),
                ("Москва", "Мытная", "54", 55.71641801209788, 37.61935400744488)
            )
        ]
        session.add_all(buildings)
        await session.flush()

        # Создаем организации
        organizations = []
        for building in buildings:
            for _ in range(10):
                org = OrganizationModel(
                    title=faker.company(),
                    building_id=building.id
                )
                session.add(org)
                organizations.append(org)

        await session.flush()

        # Добавляем телефоны
        for org in organizations:
            for _ in range(random.randint(1, 2)):
                phone = PhoneNumberModel(
                    phone=faker.phone_number(),
                    organization_id=org.id
                )
                session.add(phone)

        await session.flush()

        # Создаем активности с вложенностью
        root_activities = []
        for activity in ['Еда', 'Автомобили', 'Спорт']:
            root = ActivityModel(title=activity)
            session.add(root)
            root_activities.append(root)

        await session.flush()

        # Добавляем дочерние активности
        child_activities = [
            ("Мясная продукция", "Молочная продукция", "Котлеты", "Йогурты"),
            ("Грузовые автомобили", "Легковые автомобили", "Шины", "Диски"),
            ("Спортивнаые школы", "Спортивные клубы", "Футбол", "Баскетбол"),
        ]
        for root, child in zip(root_activities, child_activities):
            child1 = ActivityModel(title=child[0], parent_id=root.id)
            session.add(child1)
            await session.flush()
            child_1_1 = ActivityModel(title=child[2], parent_id=child1.id)
            session.add(child_1_1)

            child2 = ActivityModel(title=child[1], parent_id=root.id)
            session.add(child2)
            await session.flush()
            child_2_1 = ActivityModel(title=child[3], parent_id=child2.id)
            session.add(child_2_1)

        await session.flush()

        # Получаем все активности
        stmt = select(ActivityModel)
        result = await session.execute(stmt)
        all_activities = result.scalars().all()

        # Связываем организации со случайными активностями
        for org in organizations:
            # Выбираем случайные активности
            chosen_activities = random.sample(all_activities, k=random.randint(1, 3))

            # Обновляем организацию с новыми активностями
            stmt = select(OrganizationModel).where(OrganizationModel.id == org.id)
            result = await session.execute(stmt)
            org = result.scalar_one()

            # Добавляем активности через отношение
            org.activities.extend(chosen_activities)

        await session.commit()
        print("✅ База успешно заполнена тестовыми данными.")


if __name__ == "__main__":
    asyncio.run(seed_db())
