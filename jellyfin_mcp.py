#!/usr/bin/env python3
"""Jellyfin MCP Server — media management, search, and system info."""
import os
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("JellyfinMCP")

JELLYFIN_URL = os.environ.get("JELLYFIN_URL", "http://localhost:8096")
JELLYFIN_KEY = os.environ.get("JELLYFIN_API_KEY", "")


def get_headers():
    return {
        "Authorization": f'MediaBrowser Client="JellyfinMCP", Device="Hermes", DeviceId="hermes-agent", Version="1.0.0", Token="{JELLYFIN_KEY}"',
        "X-Emby-Token": JELLYFIN_KEY,
    }


def api_get(path: str, params: dict | None = None) -> dict | list:
    res = httpx.get(f"{JELLYFIN_URL}{path}", headers=get_headers(), params=params, timeout=15)
    res.raise_for_status()
    return res.json()


@mcp.tool()
def jellyfin_search(term: str) -> list:
    """Search items in Jellyfin library."""
    try:
        data = api_get("/Items", params={"searchTerm": term, "limit": 20, "recursive": True})
        return data.get("Items", []) if isinstance(data, dict) else []
    except Exception as e:
        return [{"error": str(e)}]


@mcp.tool()
def jellyfin_library_latest() -> list:
    """Get latest added media items in Jellyfin."""
    try:
        return api_get("/Items/Latest")
    except Exception as e:
        return [{"error": str(e)}]


@mcp.tool()
def jellyfin_get_items(parent_id: str = "", include_item_types: str = "") -> list:
    """Get items from Jellyfin with optional parent ID and item types (e.g. Movie, Series)."""
    try:
        params = {"recursive": True}
        if parent_id:
            params["parentId"] = parent_id
        if include_item_types:
            params["includeItemTypes"] = include_item_types
        data = api_get("/Items", params=params)
        return data.get("Items", []) if isinstance(data, dict) else []
    except Exception as e:
        return [{"error": str(e)}]


@mcp.tool()
def jellyfin_get_item_details(item_id: str) -> dict:
    """Get detailed metadata for a specific Jellyfin item ID."""
    try:
        return api_get(f"/Items/{item_id}")
    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
def jellyfin_get_users() -> list:
    """List all Jellyfin users."""
    try:
        return api_get("/Users")
    except Exception as e:
        return [{"error": str(e)}]


@mcp.tool()
def jellyfin_system_info() -> dict:
    """Get Jellyfin server system information."""
    try:
        return api_get("/System/Info")
    except Exception as e:
        # Fallback to public system info if auth fails or is unconfigured
        try:
            res = httpx.get(f"{JELLYFIN_URL}/System/Info/Public", timeout=10)
            return res.json()
        except Exception:
            return {"error": str(e)}


if __name__ == "__main__":
    mcp.run()
