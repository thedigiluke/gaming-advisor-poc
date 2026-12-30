from fastapi.testclient import TestClient
from gaming_catalog.api import app

client=TestClient(app)

def test_health():
    response=client.get("/health")
    assert response.status_code==200
    assert response.json()["status"]=="ok"

def test_search_endpoint():
    response=client.post("/v1/games/search",json={"query":"horizon","platforms":["PS5"]})
    assert response.status_code==200
    assert response.json()["items"][0]["game_id"]=="gc_001"

def test_prices_are_marked_fixture():
    response=client.get("/v1/games/gc_001/prices?region=IT")
    assert response.status_code==200
    assert response.json()["offers"][0]["is_fixture"] is True

def test_demo_page_is_served():
    response=client.get('/demo')
    assert response.status_code==200
    assert 'Gaming Advisor' in response.text
    assert 'Ambiente POC' in response.text
