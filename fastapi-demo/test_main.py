from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}

def test_get_all_blogs():
    response = client.get("/blog/all")
    assert response.status_code == 200
    assert "Blogs" in response.json()
    assert "Required Functionality" in response.json() 
