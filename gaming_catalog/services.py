from datetime import date
from .fixtures import GAMES
from .models import SearchRequest, RecommendationRequest

def _year(value: str) -> int:
    return date.fromisoformat(value).year

def search_games(req: SearchRequest) -> dict:
    if not any([req.query, req.platforms, req.genres, req.release_year_from, req.release_year_to]):
        raise ValueError("Provide at least one search term or filter.")
    rows = GAMES
    if req.query:
        q = req.query.casefold()
        rows = [g for g in rows if q in g["title"].casefold() or q in g["short_description"].casefold()]
    if req.platforms:
        rows = [g for g in rows if set(req.platforms).intersection(g["platforms"])]
    if req.genres:
        rows = [g for g in rows if set(req.genres).intersection(g["genres"])]
    if req.release_year_from:
        rows = [g for g in rows if _year(g["release_date"]) >= req.release_year_from]
    if req.release_year_to:
        rows = [g for g in rows if _year(g["release_date"]) <= req.release_year_to]
    return {"items": rows[:req.limit], "total": len(rows), "region": req.region, "locale": req.locale, "data_status": "fixture"}

def get_game_details(game_id: str, region: str = "IT", locale: str = "it-IT") -> dict | None:
    game = next((g for g in GAMES if g["game_id"] == game_id), None)
    if not game:
        return None
    return {**game, "region": region, "locale": locale, "data_status": "fixture"}

def get_game_prices(game_id: str, region: str = "IT") -> dict | None:
    game = next((g for g in GAMES if g["game_id"] == game_id), None)
    if not game:
        return None
    # Fictional values are intentionally marked as fixture data in every offer.
    return {"game_id": game_id, "region": region, "data_status": "fixture", "offers": [
        {"store": "PlayStation Store (example)", "edition": "Standard", "price": 49.99, "currency": "EUR", "is_fixture": True},
        {"store": "Retailer (example)", "edition": "Standard", "price": 39.99, "currency": "EUR", "is_fixture": True},
    ]}

def recommend_games(req: RecommendationRequest) -> dict:
    rows = [g for g in GAMES if not req.platforms or set(req.platforms).intersection(g["platforms"])]
    if req.genres:
        rows = [g for g in rows if set(req.genres).intersection(g["genres"])]
    if req.perspective != "ANY":
        rows = [g for g in rows if g["perspective"] == req.perspective]
    if req.difficulty != "ANY":
        rows = [g for g in rows if g["difficulty"] == req.difficulty]
    if req.narrative_importance != "ANY":
        rows = [g for g in rows if g["narrative"] == req.narrative_importance]
    if req.combat_style:
        rows = [g for g in rows if set(req.combat_style).intersection(g["combat"])]
    if req.exclude_game_ids:
        rows = [g for g in rows if g["game_id"] not in req.exclude_game_ids]
    reference = [g for g in GAMES if g["game_id"] in req.reference_games]
    scored = []
    for game in rows:
        score = 0.0
        reasons = []
        if req.reference_games and reference:
            shared = set(game["genres"]).intersection(*(set(r["genres"]) for r in reference))
            if shared:
                score += 0.35
                reasons.append("Shares genre with a reference game")
            if game["perspective"] == reference[0]["perspective"]:
                score += 0.2
                reasons.append("Similar perspective")
            if game["narrative"] == reference[0]["narrative"]:
                score += 0.15
                reasons.append("Similar narrative emphasis")
        if req.genres and set(game["genres"]).intersection(req.genres):
            score += 0.2
            reasons.append("Matches selected genre")
        if req.perspective != "ANY":
            score += 0.15
            reasons.append("Matches selected perspective")
        if req.difficulty != "ANY":
            score += 0.1
            reasons.append("Matches selected difficulty")
        if req.narrative_importance != "ANY":
            score += 0.1
            reasons.append("Matches narrative preference")
        if not reasons:
            reasons.append("Matches platform availability")
        scored.append({**game, "match_score": min(score, 1.0), "match_reasons": reasons})
    scored.sort(key=lambda x: (-x["match_score"], x["title"]))
    return {"items": scored[:req.limit], "total": len(scored), "region": req.region, "locale": req.locale, "data_status": "fixture"}

