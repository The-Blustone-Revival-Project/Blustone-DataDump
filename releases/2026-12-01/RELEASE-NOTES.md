# Blustone DataDump 2026-12-01

Stats and evidence snapshot as of 2026-12-01 (Asia/Jerusalem).

## Included

- **BLUSTONE-Stats.md:** repeat expedition payouts, observed combat timing, historical Hunter values, curated screenshot/equipment tables, original IDs and explicit unknowns.
- **BLUSTONE-Evidence.md:** source classes, coverage, conflicts, source hashes and reproduction instructions.
- **BLUSTONE-Stats.json:** all 12 normalized datasets, derived estimate tables (113 hero at-draw rows, 100 accessory rows, 22 monster rows, 565 skill rows), curated source tables and machine-readable changes from the previous release.
- **RELEASE-MANIFEST.json** and **SHA256SUMS.txt:** reproducibility and integrity.

## Gameplay coverage

- The first seven observed Snowfields victories pay 378 Rupees in total. Full battle HP readings now extend to starter level 26. The level-one Hunter table now includes the April 2019 Hermes screenshot alongside three dated video panels.
- The market ledger records 58 priced offers across 11 dated screens, including ordinary Market lots and separate purchase screens.
- The dataset contains 22 observations on Hunter progression, repeat expeditions, combat and Market stock. Midgard Snowfields Area 4 paid 54 Rupees on first clear and 1,098 across 20 guided dispatches. The starting Captain reached Strength 586 at one star, level 30 and 799 after advancement to two stars, level 1. Episode 13 and 15 replays show the combat clock pausing during skill animations.
- The 62 Japanese archive tuples preserve displayed values with unknown level and gear. Their interpretation as at-draw stats is an uncalibrated estimate.

## Changes

Compared with 2026-11-23.2.

| Dataset | Added | Changed | Removed |
|---|---|---|---|
| balance_followup | 0 | 0 | 0 |
| snowfields_gameplay | 4 | 0 | 0 |
| hunter_level_one_panels | 1 | 0 | 0 |
| historical_market_quotes | 0 | 0 | 0 |
| hunter_identities | 0 | 0 | 0 |
| hunter_stat_observations | 0 | 0 | 0 |
| hunter_skill_reference | 0 | 0 | 0 |
| monster_identities | 0 | 0 | 0 |
| campaign_identifiers | 0 | 0 | 0 |
| episode_story_graph | 0 | 0 | 0 |
| episode_rewards | 0 | 0 | 0 |
| hunter_gear_identities | 0 | 0 | 0 |
| hero_at_draw_estimates | 0 | 0 | 0 |
| accessory_stat_estimates | 0 | 0 | 0 |
| monster_stat_estimates | 0 | 0 | 0 |
| skill_magnitude_estimates | 0 | 0 | 0 |
| curated_source_tables | 0 | 0 | 0 |


## Coverage and limits

121 catalogue rows /113 playable identities;22 monster identities;806 numeric historical claims;50 campaign IDs;147 Episode nodes;1070 symbolic skill records. Derived estimates carry per-row class and historical confidence; fixture rows are excluded from the payload. Conflicting jewel values and incomplete monster/base-stat evidence remain visible.
