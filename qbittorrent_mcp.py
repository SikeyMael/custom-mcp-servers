#!/usr/bin/env python3
"""qBittorrent MCP Server — full WebAPI v2 coverage for torrent and transfer management."""
import os
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("QbittorrentMCP")

QBIT_URL = os.environ.get("QBIT_URL", "http://localhost:8080")
QBIT_USER = os.environ.get("QBIT_USER", "admin")
QBIT_PASS = os.environ.get("QBIT_PASS", "adminpassword")

_client = httpx.Client(base_url=QBIT_URL, timeout=15)
_authenticated = False


def _ensure_auth():
    global _authenticated
    if _authenticated:
        return
    try:
        res = _client.post("/api/v2/auth/login", data={"username": QBIT_USER, "password": QBIT_PASS})
        if res.status_code == 200 and "Ok." in res.text:
            _authenticated = True
    except Exception:
        pass


def api_get(path: str, params: dict | None = None) -> dict | list:
    _ensure_auth()
    res = _client.get(path, params=params)
    res.raise_for_status()
    return res.json()


def api_post(path: str, data: dict | None = None) -> dict | str:
    _ensure_auth()
    res = _client.post(path, data=data)
    if res.status_code == 200 and res.text:
        try:
            return res.json()
        except Exception:
            return {"status": res.text}
    return {"status": "success" if res.status_code in (200, 204) else res.text}


@mcp.tool()
def qbit_list_torrents(filter_status: str | None = None, category: str | None = None) -> list:
    """List all torrents in qBittorrent with optional status filter or category."""
    params = {}
    if filter_status:
        params["filter"] = filter_status
    if category:
        params["category"] = category
    return api_get("/api/v2/torrents/info", params=params)


@mcp.tool()
def qbit_transfer_info() -> dict:
    """Get global transfer info (speeds, D/L totals, limits)."""
    return api_get("/api/v2/transfer/info")


@mcp.tool()
def qbit_pause_torrent(torrent_hash: str) -> dict:
    """Pause a torrent by its hash."""
    return api_post("/api/v2/torrents/pause", data={"hashes": torrent_hash})


@mcp.tool()
def qbit_resume_torrent(torrent_hash: str) -> dict:
    """Resume (unpause) a torrent by its hash."""
    return api_post("/api/v2/torrents/resume", data={"hashes": torrent_hash})


@mcp.tool()
def qbit_delete_torrent(torrent_hash: str, delete_files: bool = False) -> dict:
    """Delete a torrent by hash. Set delete_files=True to also delete files from disk."""
    return api_post("/api/v2/torrents/delete", data={"hashes": torrent_hash, "deleteFiles": str(delete_files).lower()})


@mcp.tool()
def qbit_add_torrent(urls: str, savepath: str | None = None, category: str | None = None) -> dict:
    """Add new torrents via magnet links or URLs."""
    data = {"urls": urls}
    if savepath:
        data["savepath"] = savepath
    if category:
        data["category"] = category
    return api_post("/api/v2/torrents/add", data=data)


@mcp.tool()
def qbit_get_categories() -> dict:
    """Get all categories configured in qBittorrent."""
    return api_get("/api/v2/torrents/categories")


if __name__ == "__main__":
    mcp.run()
