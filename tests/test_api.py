from fastapi.testclient import TestClient
from gaming_catalog.api import app

client=TestClient(app)

def test_health_declares_no_recommendation_engine():
    response=client.get("/health")
    assert response.status_code==200
    assert response.json()["recommendation_engine"] is False
    assert response.json()["free_catalog"]=="synthetic_fixture"

def test_free_demo_is_the_default_demo():
    response=client.get("/demo")
    assert response.status_code==200
    assert "Catalogo giochi" in response.text
    assert "Non è richiesto un account PSN" in response.text
    assert "nessuna raccomandazione automatica" in response.text

def test_premium_context_demo_is_separate():
    response=client.get("/demo/premium")
    assert response.status_code==200
    assert "nessun account PSN reale" in response.text
    assert "ChatGPT o Claude" in response.text

def test_free_catalog_search_endpoint():
    response=client.get("/v1/catalog/games?q=Horizon&platform=PS5")
    assert response.status_code==200
    assert response.json()["total"]==1
    assert response.json()["items"][0]["game_id"]=="cat_001"

def test_free_catalog_detail_endpoint():
    response=client.get("/v1/catalog/games/cat_002")
    assert response.status_code==200
    assert response.json()["title"]=="God of War Ragnarök"
    assert response.json()["price_example"]["is_synthetic"] is True

def test_catalog_invalid_platform_is_rejected():
    response=client.get("/v1/catalog/games?platform=PS3")
    assert response.status_code==400

def test_removed_recommendation_endpoint_is_not_present():
    response=client.post("/v1/recommendations",json={})
    assert response.status_code==404

def test_psn_context_still_returns_simulated_records():
    response=client.get("/v1/psn/context")
    assert response.status_code==200
    data=response.json()
    assert data["account"]["connection_status"]=="simulated"
    assert data["account"]["is_live_connection"] is False
