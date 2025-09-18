# Add your API tests here
# Example:
#
# def test_create_resource(client, sample_resource_data):
#     """Test creating a new resource"""
#     response = client.post("/api/v1/resources/", json=sample_resource_data)
#     assert response.status_code == 201
#     data = response.json()
#     assert data["name"] == sample_resource_data["name"]
#     assert "id" in data
#
#
# def test_get_resources(client, sample_resource_data):
#     """Test getting all resources"""
#     # Create a resource first
#     client.post("/api/v1/resources/", json=sample_resource_data)
#
#     response = client.get("/api/v1/resources/")
#     assert response.status_code == 200
#     data = response.json()
#     assert isinstance(data, list)
#     assert len(data) >= 1
#
#
# def test_get_resource_by_id(client, sample_resource_data):
#     """Test getting a resource by ID"""
#     # Create a resource first
#     create_response = client.post("/api/v1/resources/", json=sample_resource_data)
#     resource_id = create_response.json()["id"]
#
#     response = client.get(f"/api/v1/resources/{resource_id}")
#     assert response.status_code == 200
#     data = response.json()
#     assert data["id"] == resource_id
#     assert data["name"] == sample_resource_data["name"]
#
#
# def test_get_resource_not_found(client):
#     """Test getting a non-existent resource"""
#     response = client.get("/api/v1/resources/999")
#     assert response.status_code == 404
