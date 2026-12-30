# Gaming Advisor — POC v0.3

AI-first PlayStation game discovery proof of concept. The repository contains an interactive web demo, a FastAPI REST API, and a Model Context Protocol (MCP) Streamable HTTP endpoint backed by the same application services.

## Current scope

- Synthetic PlayStation 4/5 fixture catalog (20 sample records).
- Search and filtering by title, platform, genre, and release year.
- Game details and clearly labelled example prices.
- Deterministic recommendations with explicit preference filters and match reasons.
- Four MCP tools: `search_games`, `get_game_details`, `get_game_prices`, `recommend_games`.
- Ten deterministic benchmark acceptance scenarios.

## Explicit limitations

- No live PlayStation Store feed; all fixture prices are fictional and are not current offers.
- No Sony/PSN authentication, NPSSO, wishlist, library, trophies, or personal data.
- No provider integration with PS Deals or PlatPrices pending written authorization.
- No user accounts, billing, Premium entitlement, or cross-assistant identity yet.
- The benchmark checks deterministic rules and contract behavior, not subjective recommendation quality.

## Run locally

Python 3.11+ is required.

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux; Windows: .venv\\Scripts\\activate
pip install -e ".[dev]"
uvicorn gaming_catalog.api:app --host 127.0.0.1 --port 8000
```

Open the demo at http://127.0.0.1:8000/demo, API docs at http://127.0.0.1:8000/docs, and health at http://127.0.0.1:8000/health. MCP Streamable HTTP is exposed at http://127.0.0.1:8000/mcp.

## MCP tools

The MCP server exposes `search_games`, `get_game_details`, `get_game_prices`, and `recommend_games`. The REST adapter and MCP adapter call the same service functions.

The MCP SDK uses a host allowlist to protect against DNS rebinding. Locally, localhost is allowed by default. In Railway, the service reads `RAILWAY_PUBLIC_DOMAIN`; alternatively set `MCP_ALLOWED_HOSTS` to a comma-separated list of exact hostnames (with `hostname:*` entries when ports vary). Do not use a wildcard hostname.

## Test and benchmark

```bash
pytest -q
python benchmark/run_benchmark.py
```

## Deploy to Railway

The repository includes a Dockerfile and `railway.json`. Create a Railway project, deploy this GitHub repository, and enable a public domain. The app binds to Railway's `PORT` environment variable. The `/health` endpoint is the configured health check.

Deployment is prepared but has not yet been performed. Hosting cost and trial eligibility must be checked in the Railway account before enabling paid usage.

## Data, credentials, and security

Never commit Sony passwords, NPSSO tokens, API keys, `.env` files, or other credentials. Use the platform's secret/environment-variable facility for secrets. Current fixtures are synthetic and contain no user data.
