# Gaming Advisor — POC v0.4

AI-first PSN user-context provider for ChatGPT and Claude.

## Architectural responsibility

**Gaming Advisor supplies data. The host AI assistant supplies all reasoning and recommendations.**

Gaming Advisor does not decide which games fit a user, generate suggestions, score similarity, rank candidates, or implement a recommendation algorithm. ChatGPT or Claude retrieves the user's normalized PSN context through MCP and decides how to interpret it using the conversation and the user's stated preferences.

## Current POC scope

- Consolidated PSN context snapshot.
- User library and per-game play state.
- PSN wishlist.
- Account trophy totals and per-game trophy progress.
- Explicit playtime availability response (not integrated/verified).
- Five read-only MCP tools: `get_psn_context`, `get_psn_library`, `get_psn_wishlist`, `get_psn_trophies`, `get_psn_playtime`.
- REST endpoints and a web demo for manual verification.

## Data and authorization status

All data currently returned are **synthetic fixtures** used to validate contracts and AI-tool interaction. No Sony account is connected. The POC does not accept PSN passwords or NPSSO tokens.

A production PSN adapter must only be implemented after an authorized and supportable access method is established. The exact availability of library, wishlist, trophy details and playtime must be verified independently. In particular, playtime is deliberately reported as not integrated rather than fabricated.

## Run locally

Python 3.11+:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux; Windows: .venv\\Scripts\\activate
pip install -e ".[dev]"
uvicorn gaming_catalog.api:app --host 127.0.0.1 --port 8000
```

Open the Free catalog demo at http://127.0.0.1:8000/demo, the Premium PSN-context preview at http://127.0.0.1:8000/demo/premium, health at http://127.0.0.1:8000/health, and Free catalog endpoints under http://127.0.0.1:8000/v1/catalog/ and Premium-preview context endpoints under http://127.0.0.1:8000/v1/psn/.

See [architecture decision](docs/architecture-decision.md) and [PSN data capability matrix](docs/psn-data-capability-matrix.md) for the approved responsibility split and outstanding integration checks.\n\n## REST endpoints

- `GET /v1/psn/context` — consolidated profile and source-coverage metadata.
- `GET /v1/psn/library` — library records, optionally filtered by play state.
- `GET /v1/psn/wishlist` — wishlist records.
- `GET /v1/psn/trophies` — account trophy totals and per-game progress; optional `game_id`.
- `GET /v1/psn/playtime` — explicit availability response; currently not integrated.

## MCP tools

The same five read-only operations are exposed over MCP Streamable HTTP at `/mcp`. They return data; they do not recommend or rank games.

The SDK's host allowlist protects against DNS rebinding. Locally localhost is allowed. Railway deployment derives the public hostname from `RAILWAY_PUBLIC_DOMAIN`; alternatively set `MCP_ALLOWED_HOSTS` to exact allowed hosts. Do not use wildcard hostnames.

## Tests

```bash
pytest -q
```

The tests verify public-catalog search and filters, synthetic-price labelling, PSN-context data contracts, and the MCP tool registry. They do not prove Sony API access or current PlayStation Store pricing.

## Deploy to Railway

Dockerfile and `railway.json` are included. Deployment has not yet been performed. Costs and trial eligibility must be checked in the Railway workspace first.

## Security

Never commit PSN credentials, NPSSO, API keys, or `.env` files. Production credentials must be stored as platform secrets. Current fixtures contain no real personal data.
