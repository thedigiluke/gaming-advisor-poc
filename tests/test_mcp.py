"""MCP tool contract: Gaming Advisor exposes public catalog and PSN context data only."""
import asyncio
import pytest

def test_mcp_server_registers_data_provider_tools_only():
    from gaming_catalog.api import MCP_AVAILABLE
    if not MCP_AVAILABLE:
        pytest.skip("MCP SDK not installed in this local environment")
    from gaming_catalog.mcp_server import mcp
    tools=asyncio.run(mcp.list_tools())
    names={tool.name for tool in tools}
    assert names == {
        "search_catalog_games",
        "get_catalog_game_details",
        "get_psn_context",
        "get_psn_library",
        "get_psn_wishlist",
        "get_psn_trophies",
        "get_psn_playtime",
    }
    assert not any("recommend" in name for name in names)
