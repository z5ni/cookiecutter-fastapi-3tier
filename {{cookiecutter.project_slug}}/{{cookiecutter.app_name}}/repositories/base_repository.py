from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

T = TypeVar('T')


class BaseRepository(ABC, Generic[T]):
    """Abstract base repository for common CRUD operations"""

    @abstractmethod
    async def create(self, data: dict[str, Any]) -> T:
        """Create a new record"""
        pass

    @abstractmethod
    async def get_by_id(self, id: int) -> T | None:
        """Get record by ID"""
        pass

    @abstractmethod
    async def get_all(self, skip: int = 0, limit: int = 100) -> list[T]:
        """Get all records with pagination"""
        pass

    @abstractmethod
    async def update(self, id: int, data: dict[str, Any]) -> T | None:
        """Update record by ID"""
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        """Delete record by ID"""
        pass
