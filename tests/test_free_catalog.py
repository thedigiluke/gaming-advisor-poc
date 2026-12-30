from gaming_catalog import catalog

def test_free_catalog_returns_synthetic_records():
    result=catalog.search_catalog_games(limit=100)
    assert result["total"]==20
    assert all(item["data_status"]=="synthetic_fixture" for item in result["items"])

def test_catalog_search_filters_title_and_platform():
    result=catalog.search_catalog_games(query="Horizon", platform="PS5")
    assert result["total"]==1
    assert result["items"][0]["game_id"]=="cat_001"

def test_catalog_genre_filter():
    result=catalog.search_catalog_games(genre="RPG")
    assert result["total"]>0
    assert all("RPG" in x["genres"] for x in result["items"])

def test_catalog_year_filter():
    result=catalog.search_catalog_games(release_year=2024)
    assert result["total"]==2
    assert all(x["release_date"].startswith("2024") for x in result["items"])

def test_catalog_details_are_data_not_recommendations():
    game=catalog.get_catalog_game_details("cat_002")
    assert game["title"]=="God of War Ragnarök"
    assert "match_score" not in game
    assert "recommendation" not in game

def test_all_demo_prices_are_explicitly_synthetic():
    result=catalog.search_catalog_games(limit=100)
    assert all(x["price_example"]["is_synthetic"] is True for x in result["items"])
    assert all("non verificato" in x["price_example"]["label"] for x in result["items"])

def test_unknown_catalog_game_returns_none():
    assert catalog.get_catalog_game_details("unknown") is None
