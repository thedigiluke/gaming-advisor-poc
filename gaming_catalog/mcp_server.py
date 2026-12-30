from mcp.server import MCPServer
from . import services, catalog

mcp = MCPServer(
    "Gaming Advisor",
    instructions=(
        "Gaming Advisor is a PSN user-context data provider. It exposes normalized "
        "library, wishlist and trophy data to the host AI assistant. The host AI "
        "assistant (ChatGPT or Claude) owns all reasoning and recommendations. "
        "This POC uses synthetic fixtures; no real PSN account is connected. "
        "Playtime retrieval is not yet integrated or verified."
    ),
)

@mcp.tool()
def get_psn_context() -> dict:
    """Return a consolidated PSN account context and data-coverage status."""
    return services.get_psn_context()

@mcp.tool()
def get_psn_library(play_status: str | None = None, limit: int = 100) -> dict:
    """Return the user's game library and play states; this tool does not recommend games."""
    allowed = {"completed", "in_progress", "not_started"}
    if play_status is not None and play_status not in allowed:
        return {"error": {"code": "INVALID_PLAY_STATUS", "message": "Use completed, in_progress, or not_started."}}
    if limit < 1 or limit > 500:
        return {"error": {"code": "INVALID_LIMIT", "message": "Limit must be between 1 and 500."}}
    return services.get_psn_library(play_status=play_status, limit=limit)

@mcp.tool()
def get_psn_wishlist(limit: int = 100) -> dict:
    """Return the user's PSN wishlist; this tool does not rank or recommend wishlist items."""
    if limit < 1 or limit > 500:
        return {"error": {"code": "INVALID_LIMIT", "message": "Limit must be between 1 and 500."}}
    return services.get_psn_wishlist(limit=limit)

@mcp.tool()
def get_psn_trophies(game_id: str | None = None) -> dict:
    """Return account trophy totals or trophy progress for one game."""
    return services.get_psn_trophies(game_id=game_id)

@mcp.tool()
def get_psn_playtime(game_id: str | None = None) -> dict:
    """Report playtime data availability. Real PSN playtime access is not yet integrated or verified."""
    return services.get_psn_playtime(game_id=game_id)

if __name__ == "__main__":
    mcp.run()
