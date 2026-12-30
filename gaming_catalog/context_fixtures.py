"""Synthetic PSN profile fixtures used only by the POC demo and automated tests.

These are not live Sony records and do not represent a linked PSN account.
"""
from datetime import datetime, timezone

def _now():
    return datetime.now(timezone.utc).isoformat()

DEMO_PROFILE = {
    "provider": "playstation_network",
    "connection_status": "simulated",
    "is_live_connection": False,
    "online_id": "demo_player",
    "region": "IT",
    "linked_at": None,
}

LIBRARY = [
    {"game_id":"psn_001","title":"Horizon Forbidden West","platforms":["PS5"],"play_status":"completed","last_played_at":"2026-10-12T19:30:00Z","added_at":"2024-03-10T12:00:00Z","playtime_minutes":None,"trophy_progress_percent":100},
    {"game_id":"psn_002","title":"God of War Ragnarök","platforms":["PS5"],"play_status":"completed","last_played_at":"2026-08-03T20:10:00Z","added_at":"2023-01-15T12:00:00Z","playtime_minutes":None,"trophy_progress_percent":82},
    {"game_id":"psn_003","title":"Final Fantasy VII Rebirth","platforms":["PS5"],"play_status":"in_progress","last_played_at":"2026-12-20T21:15:00Z","added_at":"2025-02-01T12:00:00Z","playtime_minutes":None,"trophy_progress_percent":46},
    {"game_id":"psn_004","title":"The Last of Us Part II Remastered","platforms":["PS5"],"play_status":"completed","last_played_at":"2026-05-22T18:20:00Z","added_at":"2024-08-16T12:00:00Z","playtime_minutes":None,"trophy_progress_percent":91},
    {"game_id":"psn_005","title":"Kena: Bridge of Spirits","platforms":["PS5"],"play_status":"completed","last_played_at":"2025-11-18T17:00:00Z","added_at":"2022-05-03T12:00:00Z","playtime_minutes":None,"trophy_progress_percent":76},
    {"game_id":"psn_006","title":"Marvel's Spider-Man 2","platforms":["PS5"],"play_status":"not_started","last_played_at":None,"added_at":"2026-09-11T12:00:00Z","playtime_minutes":None,"trophy_progress_percent":0}
]

WISHLIST = [
    {"game_id":"psn_101","title":"Ghost of Yōtei","platforms":["PS5"],"added_at":"2026-09-20T10:00:00Z","region":"IT"},
    {"game_id":"psn_102","title":"Pragmata","platforms":["PS5"],"added_at":"2026-08-02T10:00:00Z","region":"IT"},
    {"game_id":"psn_103","title":"Tomb Raider: Legacy of Atlantis","platforms":["PS5"],"added_at":"2026-11-12T10:00:00Z","region":"IT"},
    {"game_id":"psn_104","title":"Beast of Reincarnation","platforms":["PS5"],"added_at":"2026-07-04T10:00:00Z","region":"IT"}
]

TROPHY_TOTALS = {
    "level": 312,
    "progress_percent": 68,
    "earned": {"platinum": 14, "gold": 96, "silver": 284, "bronze": 812},
    "total_earned": 1206,
}

TROPHIES_BY_GAME = {
    "psn_001": {"game_id":"psn_001","title":"Horizon Forbidden West","earned":{"platinum":1,"gold":3,"silver":8,"bronze":37},"total":{"platinum":1,"gold":3,"silver":8,"bronze":37},"completion_percent":100},
    "psn_002": {"game_id":"psn_002","title":"God of War Ragnarök","earned":{"platinum":0,"gold":4,"silver":8,"bronze":42},"total":{"platinum":1,"gold":4,"silver":15,"bronze":44},"completion_percent":82},
    "psn_003": {"game_id":"psn_003","title":"Final Fantasy VII Rebirth","earned":{"platinum":0,"gold":1,"silver":5,"bronze":21},"total":{"platinum":1,"gold":2,"silver":7,"bronze":36},"completion_percent":46},
    "psn_004": {"game_id":"psn_004","title":"The Last of Us Part II Remastered","earned":{"platinum":0,"gold":3,"silver":10,"bronze":32},"total":{"platinum":1,"gold":3,"silver":13,"bronze":35},"completion_percent":91},
    "psn_005": {"game_id":"psn_005","title":"Kena: Bridge of Spirits","earned":{"platinum":0,"gold":2,"silver":6,"bronze":28},"total":{"platinum":1,"gold":2,"silver":8,"bronze":34},"completion_percent":76},
    "psn_006": {"game_id":"psn_006","title":"Marvel's Spider-Man 2","earned":{"platinum":0,"gold":0,"silver":0,"bronze":0},"total":{"platinum":1,"gold":2,"silver":17,"bronze":36},"completion_percent":0}
}

def get_fixture_timestamp():
    return _now()
