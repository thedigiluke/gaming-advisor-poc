from gaming_catalog.models import SearchRequest, RecommendationRequest
from gaming_catalog import services
from gaming_catalog.fixtures import GAMES

def test_search_by_title():
    result=services.search_games(SearchRequest(query="horizon",platforms=["PS5"]))
    assert result["items"][0]["game_id"]=="gc_001"

def test_search_requires_query_or_filter():
    try:
        services.search_games(SearchRequest())
        assert False
    except ValueError:
        pass

def test_details_found_and_missing():
    assert services.get_game_details("gc_001")["title"]=="Horizon Forbidden West"
    assert services.get_game_details("missing") is None

def test_prices_are_fixture():
    result=services.get_game_prices("gc_001")
    assert result["offers"][0]["is_fixture"] is True
    assert result["data_status"]=="fixture"

def test_recommendations_respect_platform_and_exclusions():
    req=RecommendationRequest(platforms=["PS5"],genres=["RPG"],perspective="THIRD_PERSON",
      difficulty="MEDIUM",narrative_importance="HIGH",exclude_game_ids=["gc_002"],limit=5)
    result=services.recommend_games(req)
    ids={x["game_id"] for x in result["items"]}
    assert "gc_002" not in ids
    assert all("PS5" in next(g for g in GAMES if g["game_id"]==gid)["platforms"] for gid in ids)
