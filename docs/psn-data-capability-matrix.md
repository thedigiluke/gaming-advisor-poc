# PSN data capability and verification matrix

This is a product/technical verification plan, not a claim that the fields are currently available from Sony.

| Data domain | User value | POC fixture | Real PSN access status |
|---|---|---|---|
| Account identity / online ID | Associate context with the correct player | Simulated | Authorization flow not implemented |
| Game library | Know titles owned/available to the player | Simulated | Must verify authorized access method and completeness |
| Played / in-progress / completed state | Avoid suggesting titles already played and understand progress | Simulated | Must verify semantics and availability; may not be explicitly exposed |
| Wishlist | Highest-priority signal for titles the user is considering | Simulated | Critical dependency; no approved source confirmed |
| Trophies | Understand achievements and completion per game | Simulated | Must verify authorized access and privacy settings |
| Playtime | Understand time invested in each game | Explicitly not integrated | Not verified; never fabricate or infer |
| Game metadata | Resolve title/platform/edition information for returned IDs | Static mock labels | Separate source/licensing decision if live catalog data is required |

## Rules for AI consumers

- Treat `data_status` and `data_coverage` as authoritative.
- Do not assume an empty wishlist means the player has no wishlist if the source is unavailable or access was denied.
- Do not infer completion from trophies alone.
- Do not infer playtime from trophy progress or last-played timestamps.
- Distinguish owned library, played history, and wishlist; do not merge them into one list.
- Ask the user only when the data source does not provide a required fact and the answer materially depends on it.
