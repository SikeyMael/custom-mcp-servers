# Custom FastMCP Servers

A collection of custom Model Context Protocol (MCP) servers built with Python (`FastMCP`) to integrate various self-hosted media and personal services with AI agents.

## Included Servers & Functionality

Each server implements a robust set of tools matching their respective APIs (Radarr/Sonarr/Prowlarr v3, qBittorrent WebAPI v2, etc.).

### 1. Radarr (`radarr_mcp.py`)
- **Movies**: List, add, update, delete, get details, get files.
- **Search**: TMDB/IMDB lookup, title parsing.
- **Queue/Command**: Get queue, remove from queue, run system commands (backfill, rescan).
- **Config**: Quality profiles, indexers, root folders, tags, languages.

### 2. Sonarr (`sonarr_mcp.py`)
- **Series**: List, add, get details.
- **Episodes**: Get episodes per series, get calendar (start/end date).
- **Queue/Command**: Get queue, list/run commands.
- **Config**: Root folders, quality profiles.

### 3. Prowlarr (`prowlarr_mcp.py`)
- **Indexers**: Full listing, searching, testing, configuration.
- **Applications**: List connected apps (Sonarr/Radarr/etc).
- **History/Command**: List history, run system commands.

### 4. Seerr / Overseerr (`seerr_mcp.py`)
- **Discovery**: Trending movies/TV, upcoming releases.
- **Management**: List/add/update requests, watchlist, blocklist, issues.
- **Metadata**: Details for people, movies, TV shows, genres, networks.

### 5. Jellyfin (`jellyfin_mcp.py`)
- **Search/Browse**: Recursive library search, get latest items, get item metadata.
- **System**: Server info (with public fallback), list users.

### 6. qBittorrent (`qbittorrent_mcp.py`)
- **Transfer**: Global transfer stats.
- **Torrents**: List, pause, resume, delete, add (via URL/Magnet).
- **Auth**: Automatic session management.

### 7. Gramps Web (`gramps_mcp_server.py`)
- **Records**: Search people, get person details, list/get families, search places.
- **Bookmarks**: Manage and search bookmarks.

## Configuration
Each server is configured in `~/.hermes/config.yaml` using environment variables (URLs and API Keys).
