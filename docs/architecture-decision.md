# Gaming Advisor — architecture decision

## Decision

**The AI assistant owns all recommendation intelligence. Gaming Advisor is a user-data/context provider only.**

ChatGPT and Claude independently interpret the user's prompt, conversation history and preferences. They decide whether to recommend games, which titles to include, how to rank or compare them, and how to explain their choices.

Gaming Advisor must not:
- generate recommendations;
- calculate recommendation scores or similarity;
- rank games by user affinity;
- decide which titles are best for a user;
- encode the assistant's reasoning strategy in backend business logic.

Gaming Advisor may:
- connect an authorized PSN identity after explicit user consent;
- retrieve PSN data through an authorized and supportable access method;
- normalize and return that data to the AI assistant;
- report provenance, freshness, completeness and access limitations;
- expose neutral game identifiers/metadata where needed to interpret user data.

## Data flow

1. User asks ChatGPT or Claude for help.
2. The assistant calls the Gaming Advisor MCP tools when personal PlayStation context is relevant.
3. Gaming Advisor returns structured read-only context (library, play state, wishlist, trophies and any other verified fields).
4. ChatGPT or Claude uses that context together with the conversation to reason and formulate its own answer.

The backend is not in the recommendation decision loop.

## Product boundaries

| Concern | Owner |
|---|---|
| PSN connection and consent flow | Gaming Advisor |
| Secure storage/refresh/revocation of authorized credentials | Gaming Advisor |
| PSN data retrieval and normalization | Gaming Advisor |
| Data provenance and coverage metadata | Gaming Advisor |
| Interpretation of user preferences | ChatGPT / Claude |
| Candidate selection, ranking and recommendations | ChatGPT / Claude |
| Natural-language explanation | ChatGPT / Claude |

## Current POC implementation

The POC uses a synthetic player fixture to test contracts. It exposes:
- `get_psn_context`
- `get_psn_library`
- `get_psn_wishlist`
- `get_psn_trophies`
- `get_psn_playtime`

The first four return labelled synthetic records. Playtime explicitly reports `not_integrated`; no hours are fabricated. No real PSN account is connected.

## Sony integration gates

Do not implement production PSN access until the access method, legal basis, permitted fields and technical stability are sufficiently verified. Sony documents Authorized Apps and a user-driven data export, while public PSN OAuth documentation is restricted to approved partners according to the cited third-party integration guide. This does not confirm that the required product data scopes are available to Gaming Advisor.

Wishlist access is a critical dependency; public-profile data or third-party synchronization must not be assumed to provide it. Never request a Sony password in chat or commit an NPSSO token.

For each data domain, record:
- whether Sony/PSN exposes it through an authorized path;
- user consent and required scopes;
- refresh/revocation behavior;
- source timestamp and data freshness;
- unavailable/hidden/private states;
- regional and account restrictions.

## Non-functional principles

- Read-only access for the POC.
- Least privilege and data minimization.
- Encrypt tokens at rest and in transit in production.
- No secrets in prompts, source files, fixtures or logs.
- Every tool response must label source, freshness and completeness.
- Never turn missing data into inferred facts.
