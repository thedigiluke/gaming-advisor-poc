from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from contextlib import asynccontextmanager
import os
from .models import SearchRequest, RecommendationRequest
from . import services

# MCP is a required deployment dependency. The guarded import keeps the REST/demo
# surface runnable in restricted development environments where PyPI is unreachable.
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


app=FastAPI(title="Gaming Advisor API",version="0.3.0",
 description="POC API using synthetic fixture data only. No live PlayStation provider is connected.",
 lifespan=lifespan)

@app.get("/demo", include_in_schema=False)
def demo():
    return FileResponse(Path(__file__).parent / "static" / "demo.html")

@app.get("/health")
def health():
    return {"status":"ok","environment":"poc","data_source":"synthetic_fixture","mcp":"available" if MCP_AVAILABLE else "sdk_not_installed"}

@app.post("/v1/games/search")
def search(req: SearchRequest):
    try: return services.search_games(req)
    except ValueError as exc:
        raise HTTPException(status_code=400,detail={"code":"INVALID_ARGUMENT","message":str(exc)})

@app.get("/v1/games/{game_id}")
def details(game_id: str,region: str="IT",locale: str="it-IT"):
    result=services.get_game_details(game_id,region,locale)
    if result is None: raise HTTPException(status_code=404,detail={"code":"GAME_NOT_FOUND","message":"Game not found"})
    return result

@app.get("/v1/games/{game_id}/prices")
def prices(game_id: str,region: str="IT"):
    result=services.get_game_prices(game_id,region)
    if result is None: raise HTTPException(status_code=404,detail={"code":"GAME_NOT_FOUND","message":"Game not found"})
    return result

@app.post("/v1/recommendations")
def recommendations(req: RecommendationRequest):
    return services.recommend_games(req)

# Mount MCP after the REST routes: the root mount matches every remaining path.
if MCP_AVAILABLE:
    mcp_http_app = mcp.streamable_http_app(
        transport_security=TransportSecuritySettings(allowed_hosts=_mcp_allowed_hosts())
    )
    app.mount("/", mcp_http_app)
