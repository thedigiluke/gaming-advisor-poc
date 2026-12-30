# PSN data capability and verification matrix

This is a product/technical verification plan, not a claim that the fields are currently available from Sony.

## What public Sony documentation confirms

- Sony provides an account-level Data Access Request flow. The user requests the data inside Account Management; Sony sends a link when ready, says to allow up to seven days, and the download is an Excel file. The link is available for seven days. This is a user-initiated export, not a documented live integration API: https://www.playstation.com/en-gb/support/account/data-request/
- Sony documents Authorized Apps. A user can approve a third-party app to share some account data, with examples including online status and gameplay information, and can later unlink the app: https://www.playstation.com/en-gb/support/account/manage-authorized-apps/
- Sony's PlayStation Network OAuth documentation is described by the FusionAuth integration guide as available only to approved partners. Sony issues the client ID/secret and assigns each client its scopes. That establishes an approval route for PSN OAuth, but does **not** establish that the scopes include wishlist, purchase/library, detailed trophies or playtime: https://fusionauth.io/docs/authentication/identity-providers/gaming/sony

The existence of collected data or an Authorized Apps consent screen must not be interpreted as proof that Gaming Advisor can retrieve every desired field. The exact data contract and permission must be confirmed with Sony.

## Data domain status

| Data domain | User value | POC fixture | Real PSN access status |
|---|---|---|---|
| Account identity / online ID | Associate context with the correct player | Simulated | An approved-partner OAuth path is documented by a third-party integration guide; Gaming Advisor has no confirmed client credentials/scopes yet |
| Game library / purchased games | Know owned/available titles | Simulated | Must verify scope, completeness, regional behavior and production permission with Sony |
| Played / in-progress / completed state | Avoid suggesting titles already played and understand progress | Simulated | Must verify whether authoritative state exists and can be retrieved; may require combining several data points |
| Wishlist | Highest-priority signal for titles the user is considering | Simulated | Critical dependency; no approved source or confirmed Sony scope yet |
| Trophies | Understand achievements and completion per game | Simulated | Must verify authorized access to account totals and per-title details |
| Playtime | Understand time invested in each game | Explicitly not integrated | Not verified; never fabricate or infer |
| Game metadata | Resolve title/platform/edition information for returned IDs | Static mock labels | Separate source/licensing decision if live catalog data is required |

## Fallback: user-driven data export

Sony's documented Data Access Request can provide an Excel export after the user requests it; Sony asks the user to allow up to seven days. The file download is available for seven days after the notification. This may help inspect which data Sony includes and support a manual import experiment, but it does not meet the intended seamless, automatically refreshed PSN connection.

## Community libraries are not an authorization substitute

Community packages document techniques that use an NPSSO token and internal PSN endpoints for several user-data calls. These can be useful for technical feasibility experiments but are not proof of a supported public API, a stable contractual entitlement, or permission for a commercial service. Do not design production account linking around asking users to paste NPSSO into chat.

## Rules for AI consumers

- Treat `data_status` and `data_coverage` as authoritative.
- Do not assume an empty wishlist means the player has no wishlist if the source is unavailable or access was denied.
- Do not infer completion from trophies alone.
- Do not infer playtime from trophy progress or last-played timestamps.
- Distinguish owned library, played history, and wishlist; do not merge them into one list.
- Ask the user only when the data source does not provide a required fact and the answer materially depends on it.
