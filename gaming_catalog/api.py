from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from contextlib import asynccontextmanager
import os
from . import services, catalog

try:
    from .mcp_server import mcp
    from mcp.server.transport_security import TransportSecuritySettings
    MCP_AVAILABLE = True
except ImportError:
    mcp = None
    TransportSecuritySettings = None
    MCP_AVAILABLE = False


def _mcp_allowed_hosts():
    configured = os.getenv("MCP_ALLOWED_HOSTS")
    if configured:
        return [host.strip() for host in configured.split(",") if host.strip()]
    railway_domain = os.getenv("RAILWAY_PUBLIC_DOMAIN")
    if railway_domain:
        return [railway_domain, f"{railway_domain}:*"]
    return ["localhost", "localhost:*", "127.0.0.1", "127.0.0.1:*"]


@asynccontextmanager
async def lifespan(app):
    if MCP_AVAILABLE:
        async with mcp.session_manager.run():
            yield
    else:
        yield


app = FastAPI(
    title="Gaming Advisor Context API",
    version="0.4.0",
    description=(
        "Read-only PSN user-context provider POC. ChatGPT/Claude own all "
        "recommendation reasoning. Current responses use synthetic fixtures only."
    ),
    lifespan=lifespan,
)

@app.get("/demo", include_in_schema=False)
def demo():
    return FileResponse(Path(__file__).parent / "static" / "free-demo.html")

@app.get("/demo/premium", include_in_schema=False)
def premium_demo():
    return FileResponse(Path(__file__).parent / "static" / "demo.html")

@app.get("/health")
def health():
    return {
        "status": "ok",
        "environment": "poc",
        "data_source": "synthetic_psn_fixture",
        "recommendation_engine": False,\n        "free_catalog": "synthetic_fixture",
        "mcp": "available" if MCP_AVAILABLE else "sdk_not_installed",
    }

@app.get("/v1/catalog/games")
def catalog_games(q: str | None = None, platform: str | None = None,
                  genre: str | None = None, year: int | None = None,
                  limit: int = 50):
    if platform is not None and platform.upper() not in {"PS4", "PS5"}:
        raise HTTPException(status_code=400, detail={"code":"INVALID_PLATFORM","message":"Use PS4 or PS5."})
    if year is not None and (year < 1970 or year > 2100):
        raise HTTPException(status_code=400, detail={"code":"INVALID_YEAR","message":"Year must be between 1970 and 2100."})
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=400, detail={"code":"INVALID_LIMIT","message":"Limit must be between 1 and 100."})
    return catalog.search_catalog_games(query=q, platform=platform, genre=genre,
                                         release_year=year, limit=limit)

@app.get("/v1/catalog/games/{game_id}")
def catalog_game_details(game_id: str):
    result = catalog.get_catalog_game_details(game_id)
    if result is None:
        raise HTTPException(status_code=404, detail={"code":"GAME_NOT_FOUND","message":"Catalog game not found."})
    return result

@app.get("/v1/psn/context")
def psn_context():
    return services.get_psn_context()

@app.get("/v1/psn/library")
def psn_library(play_status: str | None = None, limit: int = 100):
    allowed = {"completed", "in_progress", "not_started"}
    if play_status is not None and play_status not in allowed:
        raise HTTPException(status_code=400, detail={"code":"INVALID_PLAY_STATUS","message":"Use completed, in_progress, or not_started."})
    if limit < 1 or limit > 500:
        raise HTTPException(status_code=400, detail={"code":"INVALID_LIMIT","message":"Limit must be between 1 and 500."})
    return services.get_psn_library(play_status=play_status, limit=limit)

@app.get("/v1/psn/wishlist")
def psn_wishlist(limit: int = 100):
    if limit < 1 or limit > 500:
        raise HTTPException(status_code=400, detail={"code":"INVALID_LIMIT","message":"Limit must be between 1 and 500."})
    return services.get_psn_wishlist(limit=limit)

@app.get("/v1/psn/trophies")
def psn_trophies(game_id: str | None = None):
    result = services.get_psn_trophies(game_id=game_id)
    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])
    return result

@app.get("/v1/psn/playtime")
def psn_playtime(game_id: str | None = None):
    return services.get_psn_playtime(game_id=game_id)

if MCP_AVAILABLE:
    mcp_http_app = mcp.streamable_http_app(
        transport_security=TransportSecuritySettings(allowed_hosts=_mcp_allowed_hosts())
    )
    app.mount("/", mcp_http_app)
