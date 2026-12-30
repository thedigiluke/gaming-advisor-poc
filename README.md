# Gaming Advisor — POC v0.4

AI-first PlayStation catalog and PSN context data provider for ChatGPT and Claude.

## Core architectural rule

**Gaming Advisor supplies data. ChatGPT or Claude supplies all reasoning and recommendations.**

Gaming Advisor does not select, score, rank, or recommend games. Host assistants interpret catalog data, conversation history and user preferences, and decide what to suggest and how to explain it.

## Demo surfaces

### Free — public catalog
- No PSN login and no Gaming Advisor account required.
- Browse a synthetic PlayStation catalog.
- Search by title, description, developer or publisher.
- Filter by PS4/PS5, genre and release year.
- View game metadata: release date, developer, publisher, PEGI, genres and features.
- Synthetic example prices are present only to test the UI; they are not current PlayStation Store prices.
- Open at `/demo`.

### Premium — PSN context preview
- Separate simulated player profile, library, wishlist and trophies.
- Playtime explicitly reports as not integrated.
- No live PSN connection and no real personal data.
- Open at `/demo/premium`.

## Local setup

Python 3.11+:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -e ".[dev]"
uvicorn gaming_catalog.api:app --host 127.0.0.1 --port 8000
```

Open:
- Free demo: http://127.0.0.1:8000/demo
- Premium context preview: http://127.0.0.1:8000/demo/premium
- Health: http://127.0.0.1:8000/health
- REST catalog: http://127.0.0.1:8000/v1/catalog/games
- REST PSN preview: http://127.0.0.1:8000/v1/psn/

## REST API

Free catalog:
- `GET /v1/catalog/games` — list/search/filter the public catalog; optional `q`, `platform`, `genre`, `year`, `limit`.
- `GET /v1/catalog/games/{game_id}` — return one game's metadata and labelled synthetic price example.

Premium preview:
- `GET /v1/psn/context` — consolidated profile and source-coverage metadata.
- `GET /v1/psn/library` — library records, optionally filtered by play state.
- `GET /v1/psn/wishlist` — wishlist records.
- `GET /v1/psn/trophies` — account totals and per-game progress; optional `game_id`.
- `GET /v1/psn/playtime` — currently not integrated.

## MCP tools

The same read-only data operations are exposed at `/mcp`:
- Free: `search_catalog_games`, `get_catalog_game_details`.
- Premium preview: `get_psn_context`, `get_psn_library`, `get_psn_wishlist`, `get_psn_trophies`, `get_psn_playtime`.

These tools return data only. There is no recommendation or ranking tool.

The MCP SDK host allowlist protects against DNS rebinding. Locally localhost is allowed. Railway deployment derives the public hostname from `RAILWAY_PUBLIC_DOMAIN`; alternatively set `MCP_ALLOWED_HOSTS` to exact allowed hosts. Do not use wildcard hostnames.

## Test

```bash
pytest -q
```

Tests verify Free catalog search/filters, fixture transparency, API responses, Premium-preview context contracts, and MCP tool registration. They do not prove Sony API access or current PlayStation Store pricing.

## Data and authorization limits

All catalog data, player data and displayed prices are synthetic fixtures. No live PlayStation Store feed is connected. No Sony account is connected and the POC does not accept PSN passwords or NPSSO tokens.

Production PSN integration must wait for an authorized and supportable access method. Wishlist access remains a critical dependency; library, trophies and playtime must also be verified separately. Never infer missing data.

## Deployment

A Dockerfile and Railway configuration are included. No paid hosting is required to run the local demo. Cloud deployment has not yet been performed; trial eligibility and costs must be checked before activation.

## Security

Never commit PSN credentials, NPSSO, API keys or `.env` files. Production credentials must be stored as platform secrets.
