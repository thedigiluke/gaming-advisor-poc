"""Gaming Advisor data-provider services.

This module returns normalized user-context data. It deliberately contains no
recommendation, ranking, matching, or game-scoring logic.
"""
from copy import deepcopy
from .context_fixtures import (
    DEMO_PROFILE, LIBRARY, WISHLIST, TROPHY_TOTALS, TROPHIES_BY_GAME,
    get_fixture_timestamp,
)

def get_psn_context() -> dict:
    library = LIBRARY
    wishlist = WISHLIST
    return {
        "schema_version": "1.0",
        "source": {"provider": "playstation_network", "data_status": "simulated_fixture",
                   "retrieved_at": get_fixture_timestamp()},
        "account": deepcopy(DEMO_PROFILE),
        "summary": {
            "library_items": len(library),
            "completed_games": sum(x["play_status"] == "completed" for x in library),
            "in_progress_games": sum(x["play_status"] == "in_progress" for x in library),
            "not_started_games": sum(x["play_status"] == "not_started" for x in library),
            "wishlist_items": len(wishlist),
            "trophies": deepcopy(TROPHY_TOTALS),
        },
        "data_coverage": {
            "library": "simulated_fixture",
            "wishlist": "simulated_fixture",
            "trophies": "simulated_fixture",
            "playtime": "not_integrated",
        },
        "important_note": "Synthetic demo data only. No real PSN account is connected.",
    }

def get_psn_library(play_status: str | None = None, limit: int = 100) -> dict:
    rows = LIBRARY
    if play_status:
        rows = [x for x in rows if x["play_status"] == play_status]
    return {
        "items": deepcopy(rows[:limit]),
        "total": len(rows),
        "data_status": "simulated_fixture",
        "retrieved_at": get_fixture_timestamp(),
    }

def get_psn_wishlist(limit: int = 100) -> dict:
    return {
        "items": deepcopy(WISHLIST[:limit]),
        "total": len(WISHLIST),
        "data_status": "simulated_fixture",
        "retrieved_at": get_fixture_timestamp(),
    }

def get_psn_trophies(game_id: str | None = None) -> dict:
    if game_id:
        game = TROPHIES_BY_GAME.get(game_id)
        if game is None:
            return {"error": {"code": "TROPHY_DATA_NOT_FOUND", "message": "No trophy fixture exists for this game."},
                    "data_status": "simulated_fixture"}
        return {"item": deepcopy(game), "data_status": "simulated_fixture",
                "retrieved_at": get_fixture_timestamp()}
    return {
        "account_totals": deepcopy(TROPHY_TOTALS),
        "games": deepcopy(list(TROPHIES_BY_GAME.values())),
        "data_status": "simulated_fixture",
        "retrieved_at": get_fixture_timestamp(),
    }

def get_psn_playtime(game_id: str | None = None) -> dict:
    # Do not fabricate playtime. Availability through an authorized Sony source
    # has not yet been established and must be validated separately.
    return {
        "availability": "not_integrated",
        "game_id": game_id,
        "items": [],
        "data_status": "not_available_in_poc",
        "message": "Playtime retrieval has not been implemented or verified against an authorized Sony data source.",
    }
