
from pymongo import AsyncMongoClient

from app.core.config import settings


class Database:

    client: AsyncMongoClient | None = None
    db = None

    @classmethod
    async def connect(cls):
        cls.client = AsyncMongoClient(
            settings.MONGODB_URI,
            serverSelectionTimeoutMS=5000
        )

        await cls.client.admin.command("ping")

        cls.db = cls.client[settings.MONGODB_DATABASE]

        print("MongoDB connected successfully!")

    @classmethod
    async def close(cls):
        if cls.client:
            await cls.client.close()
            cls.client = None
            cls.db = None

            print("MongoDB connection closed!")
