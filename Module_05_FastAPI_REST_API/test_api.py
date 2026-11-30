from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
AUTH=("admin","change-me")

def test_root():
    assert client.get("/").status_code==200

def test_create_and_get():
    r=client.post("/items",auth=AUTH,json={"name":"Test item","description":"test","price":10})
    assert r.status_code==201
    item_id=r.json()["id"]
    assert client.get(f"/items/{item_id}",auth=AUTH).status_code==200

def test_auth_required():
    assert client.get("/items").status_code==401
