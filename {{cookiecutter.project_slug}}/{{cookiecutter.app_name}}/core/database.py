"""
Database connection and session management
"""

# Example for SQLAlchemy (PostgreSQL/MySQL)
# Uncomment and install: uv add sqlalchemy asyncpg alembic
#
# from collections.abc import AsyncGenerator
# from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import sessionmaker
# from {{cookiecutter.app_name}}.core.config import settings
#
# engine = create_async_engine(settings.DATABASE_URL, echo=settings.DEBUG)
# AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
# Base = declarative_base()
#
#
# async def get_db() -> AsyncGenerator[AsyncSession, None]:
#     """Get database session"""
#     async with AsyncSessionLocal() as session:
#         try:
#             yield session
#             await session.commit()
#         except Exception:
#             await session.rollback()
#             raise
#         finally:
#             await session.close()


# Example for MongoDB
# Uncomment and install: uv add motor
#
# from motor.motor_asyncio import AsyncIOMotorClient
#
# client: AsyncIOMotorClient = None
# database = None
#
#
# async def connect_to_mongo():
#     """Create database connection"""
#     global client, database
#     client = AsyncIOMotorClient(settings.DATABASE_URL)
#     database = client[settings.DATABASE_NAME]
#
#
# async def close_mongo_connection():
#     """Close database connection"""
#     global client
#     if client:
#         client.close()
#
#
# def get_database():
#     """Get database instance"""
#     return database


# Example for SQLite (sync)
# Uncomment and install: uv add sqlalchemy
#
# from sqlalchemy import create_engine
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import sessionmaker
#
# engine = create_engine(settings.DATABASE_URL, echo=settings.DEBUG)
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()
#
#
# def get_db():
#     """Get database session"""
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
