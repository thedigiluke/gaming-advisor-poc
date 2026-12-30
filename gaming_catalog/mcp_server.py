from mcp.server import MCPServer
from . import services, catalog

mcp = MCPServer(
    "Gaming Advisor",
    instructions=(
        "Gaming Advisor supplies catalog and personal gaming context data. "
        "It does not recommend, score, or rank games. The host AI assistant "
        "(ChatGPT or Claude) owns all reasoning and recommendations. "
        "The Free catalog and Premium PSN preview in this POC use synthetic fixtures. "
        "No real PSN account is connected; playtime is not integrated."
    ),
)

@mcp.tool()
def search_catalog_games(query: str | None = None, platform: str | None = None,
                         genre: str | None = None, release_year: int | None = None,
                         limit: int = 50) -> dict:
    """Search and filter the public catalog. Returns metadata only; it does not rank or recommend games."""
    if platform is not None and platform.upper() not in {"PS4", "PS5"}:
        return {"error": {"code": "INVALID_PLATFORM", "message": "Use PS4 or PS5."}}
    if limit < 1 or limit > 100:
        return {"error": {"code": "INVALID_LIMIT", "message": "Limit must be between 1 and 100."}}
    if release_year is not None and (release_year < 1970 or release_year > 2100):
        return {"error": {"code": "INVALID_YEAR", "message": "Year must be between 1970 and 2100."}}
    return catalog.search_catalog_games(query=query, platform=platform, genre=genre,
                                        release_year=release_year, limit=limit)

@mcp.tool()
def get_catalog_game_details(game_id: str) -> dict:
    """Return descriptive metadata for a catalog game, including clearly marked synthetic price examples."""
    return catalog.get_catalog_game_details(game_id) or {
        "error": {"code": "GAME_NOT_FOUND", "message": "Catalog game not found."}
    }

@mcp.tool()
def get_psn_context() -> dict:
    """Return a consolidated PSN account context and data-coverage status; current data are simulated."""
    return services.get_psn_context()

@mcp.tool()
def get_psn_library(play_status: str | None = None, limit: int = 100) -> dict:
    """Return the user's simulated game library and play states; this tool does not recommend games."""
    allowed = {"completed", "in_progress", "not_started"}
    if play_status is not None and play_status not in allowed:
        return {"error": {"code": "INVALID_PLAY_STATUS", "message": "Use completed, in_progress, or not_started."}}
    if limit < 1 or limit > 500:
        return {"error": {"code": "INVALID_LIMIT", "message": "Limit must be between 1 and 500."}}
    return services.get_psn_library(play_status=play_status, limit=limit)

@mcp.tool()
def get_psn_wishlist(limit: int = 100) -> dict:
    """Return the simulated PSN wishlist; this tool does not rank or recommend wishlist items."""
    if limit < 1 or limit > 500:
        return {"error": {"code": "INVALID_LIMIT", "message": "Limit must be between 1 and 500."}}
    return services.get_psn_wishlist(limit=limit)

@mcp.tool()
def get_psn_trophies(game_id: str | None = None) -> dict:
    """Return simulated account trophy totals or trophy progress for one game."""
    return services.get_psn_trophies(game_id=game_id)

@mcp.tool()
def get_psn_playtime(game_id: str | None = None) -> dict:
    """Report playtime data availability. Real PSN playtime access is not integrated or verified."""
    return services.get_psn_playtime(game_id=game_id)

if __name__ == "__main__":
    mcp.run()
