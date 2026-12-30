from datetime import datetime, timezone
from .fixtures import GAMES, PRICES
from .models import SearchRequest, RecommendationRequest

def search_games(req: SearchRequest):
    if not (req.query or req.platforms or req.genres or req.release_year_from or req.release_year_to):
        raise ValueError("At least one search term or filter is required.")
    query=(req.query or "").casefold()
    rows=[]
    for game in GAMES:
        if query and query not in game["title"].casefold() and query not in game["short_description"].casefold():
            continue
        if req.platforms and not set(req.platforms).intersection(game["platforms"]):
            continue
        if req.genres and not set(x.upper() for x in req.genres).intersection(game["genres"]):
            continue
        year=int(game["release_date"][:4])
        if req.release_year_from and year < req.release_year_from: continue
        if req.release_year_to and year > req.release_year_to: continue
        rows.append({k:game[k] for k in ("game_id","title","platforms","genres","release_date","short_description")} | {"data_quality":"fixture"})
    return {"items":rows[:req.limit],"next_cursor":None,"request_id":"local-poc"}

def get_game_details(game_id: str, region: str="IT", locale: str="it-IT"):
    game=next((x for x in GAMES if x["game_id"]==game_id),None)
    if game is None: return None
    return {
      "game_id":game["game_id"],"title":game["title"],"description":game["short_description"],
      "platforms":game["platforms"],"genres":game["genres"],"publisher":"Synthetic fixture",
      "developer":"Synthetic fixture","release_date":game["release_date"],"age_rating":None,
      "source":{"provider":"synthetic-fixture","attribution_required":False,
                "observed_at":datetime.now(timezone.utc).isoformat(),"data_quality":"fixture"}
    }

def get_game_prices(game_id: str, region: str="IT"):
    if not any(x["game_id"]==game_id for x in GAMES): return None
    price=PRICES.get(game_id)
    offers=[]
    if price:
        offers=[{**price,"observed_at":datetime.now(timezone.utc).isoformat(),"is_fixture":True,"purchase_url":None}]
    return {"game_id":game_id,"region":region,"currency":"EUR","offers":offers,
            "data_status":"fixture" if offers else "fixture_no_offer"}

def recommend_games(req: RecommendationRequest):
    excluded=set(req.exclude_game_ids)
    candidates=[]
    reference_titles=[x["title"] for x in GAMES if x["game_id"] in req.reference_games]
    for game in GAMES:
        if game["game_id"] in excluded or game["game_id"] in req.reference_games: continue
        if req.platforms and not set(req.platforms).intersection(game["platforms"]): continue
        score=0.0; reasons=[]; caveats=[]
        if req.genres:
            overlap=set(x.upper() for x in req.genres).intersection(game["genres"])
            if not overlap: continue
            score+=0.30; reasons.append("Matches requested genre: "+", ".join(sorted(overlap)))
        if req.perspective != "ANY":
            if game["perspective"] != req.perspective: continue
            score+=0.20; reasons.append("Matches requested camera perspective")
        if req.difficulty != "ANY":
            if game["difficulty"] == req.difficulty:
                score+=0.20; reasons.append("Matches requested difficulty")
            elif req.difficulty in ("EASY","HARD"):
                continue
            else:
                caveats.append("Difficulty differs from requested preference")
        if req.narrative_importance != "ANY":
            if game["narrative"] == req.narrative_importance:
                score+=0.20; reasons.append("Matches requested narrative emphasis")
            elif req.narrative_importance=="HIGH" and game["narrative"]=="MEDIUM":
                score+=0.08; caveats.append("Narrative emphasis is medium, not high")
        if req.combat_style:
            overlap=set(req.combat_style).intersection(game["combat"])
            if not overlap: continue
            score+=0.10; reasons.append("Matches requested combat style")
        if req.reference_games:
            score+=0.10; reasons.append("Compared with reference game(s): "+", ".join(reference_titles))
        if not reasons: reasons.append("Matches the available platform and catalog filters")
        candidates.append({"game_id":game["game_id"],"title":game["title"],"match_score":round(min(score,1.0),2),
                            "match_reasons":reasons,"caveats":caveats})
    candidates.sort(key=lambda x:(x["match_score"],x["title"]),reverse=True)
    return {"items":candidates[:req.limit],"profile_basis":"conversation_preferences","request_id":"local-poc"}
