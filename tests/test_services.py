from gaming_catalog import services

def test_context_counts_match_underlying_fixture_data():
    context=services.get_psn_context()
    library=services.get_psn_library()
    wishlist=services.get_psn_wishlist()
    assert context["summary"]["library_items"]==library["total"]
    assert context["summary"]["wishlist_items"]==wishlist["total"]

def test_library_filter_is_data_filter_only():
    all_items=services.get_psn_library()
    completed=services.get_psn_library(play_status="completed")
    assert completed["total"]==context_completed_count(all_items["items"])
    assert all(item["play_status"]=="completed" for item in completed["items"])

def context_completed_count(items):
    return sum(item["play_status"]=="completed" for item in items)

def test_wishlist_contains_original_records_without_scores():
    result=services.get_psn_wishlist()
    assert result["total"]==4
    assert all("match_score" not in item and "recommendation_score" not in item for item in result["items"])

def test_trophy_details_can_be_read_per_game():
    result=services.get_psn_trophies("psn_001")
    assert result["item"]["completion_percent"]==100

def test_trophy_unknown_game_is_explicit():
    result=services.get_psn_trophies("missing")
    assert result["error"]["code"]=="TROPHY_DATA_NOT_FOUND"

def test_playtime_is_not_fabricated():
    result=services.get_psn_playtime()
    assert result["availability"]=="not_integrated"
    assert result["items"]==[]
