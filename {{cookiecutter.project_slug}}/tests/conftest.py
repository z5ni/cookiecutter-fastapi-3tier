import pytest
from fastapi.testclient import TestClient

from {{cookiecutter.app_name}}.main import app


@pytest.fixture
def client():
    """Test client fixture"""
    return TestClient(app)


# Add your fixtures here
# Example:
#
# @pytest.fixture
# def your_repository():
#     """Your repository fixture"""
#     return YourRepository()
#
#
# @pytest.fixture
# def your_service(your_repository):
#     """Your service fixture"""
#     return YourService(your_repository)
#
#
# @pytest.fixture
# def sample_resource_data():
#     """Sample resource data for testing"""
#     return {
#         "name": "Test Resource"
#     }
#
#
# @pytest.fixture
# def sample_resource_update_data():
#     """Sample resource update data for testing"""
#     return {
#         "name": "Updated Resource"
#     }
