# Add your service layer classes here
# Example:
#
# from typing import List, Optional
# import logging
#
# from {{cookiecutter.app_name}}.models import YourResource, YourResourceCreate, YourResourceUpdate
# from {{cookiecutter.app_name}}.repositories.your_repository import YourRepository
#
# logger = logging.getLogger(__name__)
#
#
# class YourService:
#     """Your service layer - contains business logic"""
#
#     def __init__(self, your_repository: YourRepository):
#         self.your_repository = your_repository
#
#     async def create_resource(self, resource_data: YourResourceCreate) -> YourResource:
#         """Create a new resource with business logic validation"""
#         logger.info(f"Creating resource: {resource_data.name}")
#
#         # Add your business logic here
#         # e.g., validation, transformation, etc.
#
#         resource = await self.your_repository.create(resource_data)
#         logger.info(f"Resource created successfully with ID: {resource.id}")
#         return resource
#
#     async def get_resources(self, skip: int = 0, limit: int = 100) -> List[YourResource]:
#         """Get resources with pagination"""
#         logger.info(f"Fetching resources with skip={skip}, limit={limit}")
#         return await self.your_repository.get_all(skip=skip, limit=limit)
#
#     async def get_resource_by_id(self, resource_id: int) -> Optional[YourResource]:
#         """Get resource by ID"""
#         logger.info(f"Fetching resource with ID: {resource_id}")
#         return await self.your_repository.get_by_id(resource_id)
#
#     async def update_resource(self, resource_id: int, resource_data: YourResourceUpdate) -> Optional[YourResource]:
#         """Update resource with business logic validation"""
#         logger.info(f"Updating resource with ID: {resource_id}")
#
#         # Add your business logic here
#
#         resource = await self.your_repository.update(resource_id, resource_data)
#         logger.info(f"Resource updated successfully with ID: {resource_id}")
#         return resource
#
#     async def delete_resource(self, resource_id: int) -> bool:
#         """Delete resource"""
#         logger.info(f"Deleting resource with ID: {resource_id}")
#
#         # Add your business logic here
#
#         result = await self.your_repository.delete(resource_id)
#         logger.info(f"Resource deleted successfully with ID: {resource_id}")
#         return result
