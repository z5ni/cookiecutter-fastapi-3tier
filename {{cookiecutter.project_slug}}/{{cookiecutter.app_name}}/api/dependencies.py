# Global dependency injection functions for all API versions
# Example:
#
# from fastapi import Depends
# from {{cookiecutter.app_name}}.core.database import get_db
# from {{cookiecutter.app_name}}.services.user_service import UserService
# from {{cookiecutter.app_name}}.repositories.user_repository import UserRepository
#
#
# def get_user_repository(db=Depends(get_db)) -> UserRepository:
#     """Dependency to get user repository instance"""
#     return UserRepository(db)
#
#
# def get_user_service(
#     user_repository: UserRepository = Depends(get_user_repository)
# ) -> UserService:
#     """Dependency to get user service instance"""
#     return UserService(user_repository)
#
#
# def get_current_user():
#     """Get current authenticated user"""
#     # Add authentication logic here
#     pass
