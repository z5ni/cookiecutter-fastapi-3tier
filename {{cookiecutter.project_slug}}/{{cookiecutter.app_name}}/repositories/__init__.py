# Add your repository layer classes here
# Example:
#
# from typing import List, Optional
# import logging
#
# from {{cookiecutter.app_name}}.models import YourResource, YourResourceCreate, YourResourceUpdate
# from {{cookiecutter.app_name}}.repositories.base_repository import BaseRepository
#
# logger = logging.getLogger(__name__)
#
#
# class YourRepository(BaseRepository[YourResource]):
#     """Your repository layer - handles data access operations"""
#
#     def __init__(self):
#         # Initialize your database connection here
#         # This is a simple in-memory storage for demonstration
#         # In a real application, this would be replaced with actual database operations
#         self._resources: List[YourResource] = []
#         self._next_id = 1
#
#     async def create(self, resource_data: YourResourceCreate) -> YourResource:
#         """Create a new resource"""
#         logger.info(f"Creating resource in repository: {resource_data.name}")
#
#         resource = YourResource(
#             id=self._next_id,
#             name=resource_data.name
#         )
#         self._resources.append(resource)
#         self._next_id += 1
#
#         logger.info(f"Resource created in repository with ID: {resource.id}")
#         return resource
#
#     async def get_by_id(self, resource_id: int) -> Optional[YourResource]:
#         """Get resource by ID"""
#         logger.info(f"Fetching resource by ID from repository: {resource_id}")
#
#         for resource in self._resources:
#             if resource.id == resource_id:
#                 return resource
#         return None
#
#     async def get_all(self, skip: int = 0, limit: int = 100) -> List[YourResource]:
#         """Get all resources with pagination"""
#         logger.info(f"Fetching resources from repository with skip={skip}, limit={limit}")
#
#         start = skip
#         end = skip + limit
#         return self._resources[start:end]
#
#     async def update(self, resource_id: int, resource_data: YourResourceUpdate) -> Optional[YourResource]:
#         """Update resource by ID"""
#         logger.info(f"Updating resource in repository: {resource_id}")
#
#         for i, resource in enumerate(self._resources):
#             if resource.id == resource_id:
#                 # Update only provided fields
#                 if resource_data.name is not None:
#                     resource.name = resource_data.name
#
#                 self._resources[i] = resource
#                 logger.info(f"Resource updated in repository: {resource_id}")
#                 return resource
#
#         return None
#
#     async def delete(self, resource_id: int) -> bool:
#         """Delete resource by ID"""
#         logger.info(f"Deleting resource from repository: {resource_id}")
#
#         for i, resource in enumerate(self._resources):
#             if resource.id == resource_id:
#                 del self._resources[i]
#                 logger.info(f"Resource deleted from repository: {resource_id}")
#                 return True
#
#         return False
