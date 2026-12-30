"""MCP SDK integration checks. The SDK is installed in CI and deployments."""
import asyncio
import pytest


def test_mcp_server_registers_expected_tools():
    from gaming_catalog.api import MCP_AVAILABLE
    if not MCP_AVAILABLE:
        pytest.skip("MCP SDK not installed in this local environment")

    from gaming_catalog.mcp_server import mcp
    tools = asyncio.run(mcp.list_tools())
    names = {tool.name for tool in tools}
    assert names == {
        "search_games",
        "get_game_details",
        "get_game_prices",
        "recommend_games",
    }
