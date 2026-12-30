from mcp.server import MCPServer
from .models import SearchRequest, RecommendationRequest
from . import services

mcp=MCPServer(
    "Gaming Advisor",
    instructions="PlayStation discovery POC using synthetic fixtures. Prices are examples, not current store prices. No PSN personal data is available."
)

@mcp.tool()
def search_games(query: str | None=None,platforms: list[str] | None=None,genres: list[str] | None=None,
                 release_year_from: int | None=None,release_year_to: int | None=None,
                 region: str="IT",locale: str="it-IT",limit: int=10) -> dict:
    """Search the synthetic PlayStation catalog by title and filters."""
    req=SearchRequest(query=query,platforms=platforms or [],genres=genres or[],
      release_year_from=release_year_from,release_year_to=release_year_to,
      region=region,locale=locale,limit=limit)
    return services.search_games(req)

@mcp.tool()
def get_game_details(game_id: str,region: str="IT",locale: str="it-IT") -> dict:
    """Get normalized details for a game by Gaming Advisor ID."""
    return services.get_game_details(game_id,region,locale) or {"error":{"code":"GAME_NOT_FOUND","message":"Game not found"}}

@mcp.tool()
def get_game_prices(game_id: str,region: str="IT") -> dict:
    """Get fixture-only example prices; these are not live PlayStation Store prices."""
    return services.get_game_prices(game_id,region) or {"error":{"code":"GAME_NOT_FOUND","message":"Game not found"}}

@mcp.tool()
def recommend_games(platforms: list[str] | None=None,genres: list[str] | None=None,
                    perspective: str="ANY",difficulty: str="ANY",narrative_importance: str="ANY",
                    combat_style: list[str] | None=None,reference_games: list[str] | None=None,
                    exclude_game_ids: list[str] | None=None,region: str="IT",locale: str="it-IT",
                    limit: int=5) -> dict:
    """Recommend games based on explicit preferences and catalog metadata."""
    req=RecommendationRequest(platforms=platforms or [],genres=genres or[],perspective=perspective,
      difficulty=difficulty,narrative_importance=narrative_importance,combat_style=combat_style or[],
      reference_games=reference_games or[],exclude_game_ids=exclude_game_ids or[],
      region=region,locale=locale,limit=limit)
    return services.recommend_games(req)

if __name__=="__main__":
    mcp.run()
