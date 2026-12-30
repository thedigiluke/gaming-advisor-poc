from fastapi.testclient import TestClient
from gaming_catalog.api import app

client=TestClient(app)

def test_health_declares_no_recommendation_engine():
    response=client.get("/health")
    assert response.status_code==200
    assert response.json()["recommendation_engine"] is False

def test_psn_context_is_explicitly_simulated():
    response=client.get("/v1/psn/context")
    assert response.status_code==200
    data=response.json()
    assert data["account"]["connection_status"]=="simulated"
    assert data["account"]["is_live_connection"] is False

def test_library_endpoint_returns_play_states():
    response=client.get("/v1/psn/library?play_status=in_progress")
    assert response.status_code==200
    assert response.json()["total"]==1
    assert response.json()["items"][0]["play_status"]=="in_progress"

def test_wishlist_endpoint_returns_items():
    response=client.get("/v1/psn/wishlist")
    assert response.status_code==200
    assert response.json()["total"]==4

def test_playtime_endpoint_does_not_fabricate_values():
    response=client.get("/v1/psn/playtime")
    assert response.status_code==200
    assert response.json()["availability"]=="not_integrated"
    assert response.json()["items"]==[]

def test_demo_page_is_served_and_explains_ai_ownership():
    response=client.get("/demo")
    assert response.status_code==200
    assert "nessun account PSN reale" in response.text
    assert "ChatGPT o Claude" in response.text

def test_removed_recommendation_endpoint_is_not_present():
    response=client.post("/v1/recommendations",json={})
    assert response.status_code==404
