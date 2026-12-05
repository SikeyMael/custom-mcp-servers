#!/usr/bin/env python3
"""Sonarr MCP Server — full v3 API coverage for series, episode, and download management."""
import os
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("SonarrMCP")

SONARR_URL = os.environ.get("SONARR_URL", "http://localhost:8989")
SONARR_KEY = os.environ.get("SONARR_API_KEY", "")


def get_headers():
    return {"X-Api-Key": SONARR_KEY}


def api_get(path: str, params: dict | None = None) -> dict | list:
    """GET request to Sonarr API."""
    res = httpx.get(f"{SONARR_URL}{path}", headers=get_headers(), params=params, timeout=30)
    res.raise_for_status()
    return res.json()


def api_post(path: str, data: dict | None = None) -> dict | list:
    """POST request to Sonarr API."""
    res = httpx.post(f"{SONARR_URL}{path}", json=data, headers=get_headers(), timeout=30)
    res.raise_for_status()
    return res.json()


# ─── Series Management ──────────────────────────────────────────────

@mcp.tool()
def sonarr_list_series() -> list:
    """List all TV series managed in Sonarr."""
    return api_get("/api/v3/series")


@mcp.tool()
def sonarr_get_series_by_id(series_id: int) -> dict:
    """Get detailed information for a specific Sonarr series ID."""
    return api_get(f"/api/v3/series/{series_id}")


@mcp.tool()
def sonarr_search_series(term: str) -> list:
    """Search for a new TV series to add in Sonarr."""
    return api_get("/api/v3/series/lookup", {"term": term})


@mcp.tool()
def sonarr_add_series(
    tvdb_id: int,
    title: str,
    root_folder_path: str,
    monitored: bool = True,
    monitor_new_items: str = "all",
    quality_profile_id: int = 1,
    season_folder: bool = True,
    series_type: str = "standard",
) -> dict:
    """Add a new TV series to Sonarr."""
    payload = {
        "tvdbId": tvdb_id,
        "title": title,
        "rootFolderPath": root_folder_path,
        "monitored": monitored,
        "monitorNewItems": monitor_new_items,
        "qualityProfileId": quality_profile_id,
        "seasonFolder": season_folder,
        "seriesType": series_type,
    }
    return api_post("/api/v3/series", data=payload)


# ─── Episode & Calendar ──────────────────────────────────────────────

@mcp.tool()
def sonarr_get_calendar(start_date: str | None = None, end_date: str | None = None) -> list:
    """Get upcoming TV episodes calendar from Sonarr (YYYY-MM-DD format)."""
    params = {}
    if start_date:
        params["start"] = start_date
    if end_date:
        params["end"] = end_date
    return api_get("/api/v3/calendar", params=params)


@mcp.tool()
def sonarr_get_episodes(series_id: int) -> list:
    """Get all episodes for a specific series."""
    return api_get("/api/v3/episode", {"seriesId": series_id})


# ─── Queue & Command ────────────────────────────────────────────────

@mcp.tool()
def sonarr_get_queue() -> list:
    """Get current download queue in Sonarr."""
    return api_get("/api/v3/queue")


@mcp.tool()
def sonarr_list_commands() -> list:
    """List running or completed commands in Sonarr."""
    return api_get("/api/v3/command")


@mcp.tool()
def sonarr_run_command(name: str, **kwargs) -> dict:
    """Run a Sonarr system command."""
    data = {"name": name}
    data.update(kwargs)
    return api_post("/api/v3/command", data=data)


# ─── Configuration ──────────────────────────────────────────────────

@mcp.tool()
def sonarr_list_root_folders() -> list:
    """List available root folders in Sonarr."""
    return api_get("/api/v3/rootfolder")


@mcp.tool()
def sonarr_list_quality_profiles() -> list:
    """List available quality profiles in Sonarr."""
    return api_get("/api/v3/qualityprofile")


if __name__ == "__main__":
    mcp.run()
