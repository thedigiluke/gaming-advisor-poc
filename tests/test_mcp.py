"""MCP tool contract: Gaming Advisor exposes user data only, not recommendations."""
import asyncio
import pytest

def test_mcp_server_registers_context_tools_only():
    from gaming_catalog.api import MCP_AVAILABLE
    if not MCP_AVAILABLE:
        pytest.skip("MCP SDK not installed in this local environment")
    from gaming_catalog.mcp_server import mcp
    tools=asyncio.run(mcp.list_tools())
    names={tool.name for tool in tools}
    assert names == {
        "get_psn_context",
        "get_psn_library",
        "get_psn_wishlist",
        "get_psn_trophies",
        "get_psn_playtime",
    }
    assert not any("recommend" in name for name in names)
