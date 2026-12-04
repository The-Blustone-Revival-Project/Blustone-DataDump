# Blustone 2 Hunter and Expedition stats

These are the installed revival balance tables. **Estimate** identifies an authored value. **Observed** identifies a dated panel or gameplay reading for a particular build, party or encounter. **Shipped** identifies an original client record. [Machine-readable Hunter curves](core-curves.json)

## What the two CSVs establish

| Input | Verified content | Use |
| --- | --- | --- |
| `episode-actor-stat.csv` | 151 indexed rows match all corresponding data columns in the original Episode STAT export. The CSV skips empty source index 80 and supplies a separate title column. It contains 117 scripted card rows and 34 monster rows from 22 monster namespaces. | Look up a scripted stat tuple by source index and actor ID within its encounter. The JSON also carries raw skill effects that the CSV omits. |
| `combat-power-reference.csv` | All 56 tuples match original `LEVELING.jet` chunk 19. The CSV renames `hyper` to `awakening`. The table indexes thresholds by rank, awakening and level. | Use as an ordinal reference for difficulty tiers. Keep it separate from the player's displayed Strength and from stage preview Strength. |

The Episode CSV has SHA-256 `d1a11149a017a3f5a9d149e31bd863a4dd19ddc38dd950a4b3b34373145742d9`. The power CSV has SHA-256 `87ef96ab47871f1059a3c4859d4e95ce6bc1b18773c7bbb58cf91a12b17814e9`. Beckhen's 3★ Lv.30 panel displays 24,068 Strength with equipment contributions separated, while the corresponding threshold is 31,200. The awakened Vincent panel displays 61,815 with unknown gear, while the highest threshold is 660,000. [Shipped actor JSON](../../sources/client-tables/reference/EPISODE_STAT_ACTORS.json) · [Chunk 19 extraction](../hunters/base-stats-visual-hunt/accessory-stat-estimates-2026-10-11/tools/leveling-jet-text.txt) · [Observed comparison](../../datasets/hunters/observed-stats/README.md#7-global-findings-that-are-not-per-entity)

VisualShower's December 3, 2018 Japanese announcement dates the sequel transition. Treat January 2018 Tyltyl and June 2018 Riko as earlier-era comparisons. The Japanese archive contains 62 complete numerical rows, with level and gear unspecified. Its field ratios help distinguish characters, with limited weight. The September 2019 opening footage and the identified Akasha and Hermes panels have the clearest early-stat context. [Publisher announcement](https://www.4gamer.net/games/442/G044285/20181203042/) · [Footage and archive audit](../balance-research-2026-11-23.md) · [Archive rows](../hunters/base-stats-visual-hunt/archived-hunter-database-2019.tsv)

## Ordinary Hunter reference

All 98 base and 15 awakened identities have assigned curves. Each base Hunter has a natural grade, role, element and resource namespace. The Server retains earlier owned ranks when loading old saves. Ordinary Hunter levels use cumulative 100 XP steps and cap at Lv.30. The original XP and Transcendence curves remain uncertain. [Hunter identities](../../datasets/hunters/identities.json) · [Native level selectors](../hunters/hunter-native-level-selectors.md)

| Rank | HP / ATK / DEF at Lv.1 before character adjustment | Basis |
| --- | --- | --- |
| 1★ | 182 / 121 / 125 | Estimated from starter HP and Akasha's proportions |
| 2★ | 314 / 209 / 215 | Estimated intermediate HP and Akasha's proportions |
| 3★ | 543 / 362 / 372 | Observed Akasha panel |
| 4★ | 869 / 579 / 595 | Estimated promotion target |
| 5★ | 1,412 / 941 / 967 | Estimated promotion target |

1. For each core stat, divide the Hunter's corresponding archive field by Akasha's, bound the ratio to 0.80–1.35, multiply by the corresponding rank target and round to the nearest integer. Use a whole numerical row with matched identity. For missing or nonnumeric rows use the role shape below. Hermes uses the measured ratios from `637/507/358` to `543/362/372` instead. These ratios are estimates away from the measured rank. The opening scenario sets the Captain and Tyltyl 1★ HP shapes to `173/182` and `156/182`, and Scar’s 2★ HP shape to `298/314`. The legacy main avatar and ordinary recruitable Captain remain separate identities. Apply opening observations only to the references actually occupying those roles.
2. Compute the positive integer increment as the rounded Lv.1 stat multiplied by 0.02, with a minimum of 1. For ranks 1–4 cap the increment at `floor((nextRankLv1 - currentRankLv1) / 29)`. Raise the next rank target if a measured lower-rank increment would exceed it. Captain and Tyltyl 1★ HP use increments of 2 and 1. Scar 2★ HP uses 2. Write the wire base as `Lv1 stat - increment`. The native base-growth term is `base + increment × level`. Scar's resulting 330 at level 17 is one below the observed 331. Captain's 221 and 223 at levels 25 and 26 are likewise one below the observed 222 and 224. Preserve those as residuals before applying any party or equipment bonuses.
3. Use the twelve panel fields independently. The main avatar uses the role fallback. The other Hunters take the eight secondary fields from a matched numerical archive observation or the fallback table. The remaining field, HP regeneration, uses `round(Lv1 HP × 0.028)` at that rank. For Akasha set speed 7, critical chance 12, critical damage 193, penetration 0, block chance 12, block damage reduction 40, enhancement 0, resistance 0 and regeneration `round(Lv1 HP × 15 / 543)`, following the trial. For Hermes set speed 8. Preserve native attack speed units and the selected encounter's interval bonus. There is no global constant attacks-per-second for speed 7 or 8. [Akasha video](https://www.youtube.com/watch?v=GxThPFqGBQk&t=63s) · [Hermes panels](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-61.tsv#L9) · [Native growth and speed](../hunters/hunter-native-stat-growth.md)

| Fallback role | HP / ATK / DEF multipliers | SPD / crit chance / crit dmg / penetration / block chance / block reduction / enhancement / resistance |
| --- | --- | --- |
| Offense | 1.04 / 1.20 / 0.95 | 8 / 33 / 200 / 0 / 14 / 42 / 0 / 0 |
| Defense | 1.08 / 0.94 / 1.15 | 7 / 14 / 180 / 0 / 33 / 50 / 0 / 0 |
| Bomber | 0.98 / 1.27 / 0.90 | 7 / 14 / 180 / 0 / 14 / 42 / 0 / 0 |
| Support | 1.00 / 1.00 / 1.00 | 7 / 14 / 180 / 0 / 14 / 42 / 0 / 0 |

Keep the first experiment on awakening 0. If an independently supported awakened reference needs a numerical scenario, use its own measured or explicitly modeled row. An initial **simulation-only** estimate is `1 + 0.08 × awakening step` times the same character's 5★ Lv.1 core and growth for steps 1–3, with inherited secondary values and regeneration recomputed from the new Lv.1 HP. This does not establish legal awakening steps for a particular Hunter. Vincent's 4,980/2,634/1,992 is an observed effective Lv.30 tuple with unknown equipment and is useful as a wide check. [Awakened Vincent panel](../../datasets/hunters/observed-stats/010_1.md)

| Worked ordinary row | Lv.1 HP / ATK / DEF | Wire base | Growth |
| --- | --- | --- | --- |
| 1★ legacy main avatar | 173 / 154 / 113 | 171 / 151 / 111 | 2 / 3 / 2 |
| 1★ opening Captain | 173 / 175 / 188 | 171 / 174 / 185 | 2 / 1 / 3 |
| 1★ Tyltyl | 156 / 174 / 179 | 155 / 173 / 178 | 1 / 1 / 1 |
| 2★ opening Scar | 298 / 283 / 217 | 296 / 281 / 216 | 2 / 2 / 1 |
| 3★ Akasha | 543 / 362 / 372 | 532 / 355 / 365 | 11 / 7 / 7 |
| 3★ Hermes | 637 / 507 / 358 | 624 / 497 / 351 | 13 / 10 / 7 |
| 4★ Genovia, no numerical archive row | 904 / 695 / 565 | 886 / 681 / 554 | 18 / 14 / 11 |

**Revival growth model.** The [complete core curves](core-curves.json) give level-one values and integer growth for each supported rank scenario. At level L, add (L − 1) × growth to the listed starting value. The [offline generator](build-core-curves.py) reproduces the table from the catalogue and archive. It includes 289 ordinary rank rows and 45 awakened scenarios. The latter are modeling inputs; the client still needs the correct unlock and identity. All other Hunters keep the existing role or archive estimate until a comparable panel is available.

| Hunter | Lv.1 HP / ATK / DEF | Growth per level | Chosen Lv.30 | Recorded Lv.30 card column |
| --- | --- | --- | --- | --- |
| Beckhen 3★ | 533 / 410 / 322 | 18 / 13 / 10 | 1,055 / 787 / 612 | 2,879 / 1,471 / 1,149 |
| Hermes 5★ | 1,654 / 1,309 / 937 | 50 / 12 / 9 | 3,104 / 1,657 / 1,198 |

Hermes has an identified level-one panel at three stars plus a late five-star panel. The five-star fit picks the integer growth nearest the earlier estimate while matching the late card column and preserving the previous promotion. His modeled four-star cap is 1,599/1,275/892. Confidence is high in the displayed endpoint and lower in the path between levels.

Beckhen's recorded white column separates gear and the three-star badge is visible. His underlying growth, bonuses outside the equipment column and matched starting panel remain unknown. Fitting that entire jump from the estimated opening would give about 81 HP growth per level and force an unusually high floor on every later promotion. For the playable version I chose a conservative buff: move one quarter toward each observed level-30 value, cap the increase at 25% over the previous modeled level-30 value, then round the slope down to an integer. This is a balance choice, and it deliberately falls short of that screenshot. At four stars his starting values now equal the three-star cap. The starting Captain, Tyltyl and Scar keep their measured HP. [Beckhen evidence](../../datasets/hunters/observed-stats/051.md) · [Hermes evidence](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-61-hits.md)

## Expedition enemies

Keep the shipped Episode actors byte-identical. Their ranks, levels and stats belong to particular encounters. M034 has multiple different stat lines, including 7,000/6,800/280 and 16,000/7,000/300. The Episode model gives useful scaling context, with monster HP/ATK/DEF medians of 275/160/100 at rank one and 7,000/6,000/280 at rank five. Those numbers describe scripted fights with different combat tuning. The 22 pack basenames contain 64 actor namespaces, of which 22 have scripted stat rows. Expedition assignments are estimates wherever an original Expedition observation is absent. [Monster namespace and stat audit](../hunters/base-stats-visual-hunt/monster-stat-estimates-2026-10-11/REPORT.md)

Retain the Area 1 compatibility record while calibrating a replacement. Areas 2–7 keep the observed portrait and encounter sequences documented in the atlas. The table gives the baseline assignments.

| Area | Preview Strength | Base boss HP / ATK / DEF | HP pages | Stage HP multiplier |
| --- | --- | --- | --- | --- |
| 2 | 650 estimate | 450 / 24 / 5 | 3 | 100% |
| 3 | 800 estimate | 450 / 24 / 5 | 3 | 100% |
| 4 | 950 estimate | 450 / 24 / 5 | 3 | 110% |
| 5 | 1,140 observed | 2,700 / 90 / 50 | 10 observed | 100% |
| 6 | 1,300 observed | 500 / 27 / 5 | 4 | 125% |
| 7 | 1,450 observed | 450 / 24 / 5 | 3 | 145% |

The 450 HP is observed for the Area 2 and 3 bosses. The Area 5 Lapis result is observed before both attempts. Fill ordinary Area 2–7 enemies with 75 or 85 base HP, 15 or 16 ATK respectively, DEF 5 and one HP page. Use rank 1 for the wildlife. The white round creature and yellow bird show level 5 in Areas 2 and 3 and level 10 in Areas 4, 6 and 7. The orange owl shows level 10 in Area 3 and 20 in Area 7. These levels use distinct server references that share the original artwork. Level-1 Lapis uses the original Episode 4 opponent’s primary skill as the estimate for her Area 5 cast. Keep stage ATK at 100%. [Snowfields encounter atlas and timestamps](../../datasets/campaign/README.md#snowfields-opponents)

For ordinal stages 8–50, the following is a complete provisionally paced scenario for the published stage IDs. The tuples below are authored anchors. Interpolate each column geometrically by ordinal and round once. At each anchor the table gives the exact result. Use one five-opponent encounter, with four regular opponents based on the mob tuple and the boss tuple for the last opponent. For four distinct regulars use HP multipliers 0.90/1.00/0.95/1.10, ATK multipliers 1.00/1.00/1.10/0.90 and DEF multipliers 1/1/1/1. Keep stage HP and ATK multipliers at 100% when publishing stage-specific records.

| Ordinal | Preview Strength | Mob HP / ATK / DEF | Boss HP / ATK / DEF |
| --- | ---: | --- | --- |
| 7 handoff | 1,450 | 120 / 16 / 5 | 653 / 24 / 5 |
| 10 | 2,000 | 155 / 21 / 12 | 850 / 34 / 22 |
| 20 | 5,000 | 260 / 38 / 32 | 1,450 / 65 / 55 |
| 30 | 11,000 | 450 / 64 / 60 | 2,400 / 108 / 95 |
| 40 | 23,000 | 730 / 105 / 95 | 3,800 / 170 / 145 |
| 50 | 45,000 | 1,120 / 160 / 135 | 5,600 / 250 / 200 |

For ordinals 8–50, rank is the area number (1–5), regular level is `min(30, 10 + floor((ordinal−7)/2))` and boss level is regular level plus five capped at 30. Regular HP pages are 1. Boss pages are `min(7, 3 + area − 1)`. All late enemies use role 1, overcome 0, critical chance 0, critical damage 100, penetration 0, block chance 0, block reduction 0, enhancement 0 and resistance 0 until adding specific, independently evaluated mechanics. Use `skill_start_time: 0` and empty skill arrays. The recovered Expedition parser has no evidenced `spd` or `hp_regen` field. With no observed per-stage actor identity, choose distinct original namespaces with admitted original assets. A reproducible first test rotation is the same four known Snowfields mob namespaces `M006/M004/M022/M003` and bosses `M019/M012/M020` cycled by ordinal, with existing Snowfields element choices. Such a rotation establishes balance coverage for 50 stages while leaving later placements and art variety open. [Stage identifier source](../../datasets/campaign/stage-identifiers.json) · [Native monster schema](../../sources/client-tables/recovered-data/native-key-vocabulary/monster-card-wave-keys.tsv) · [Server artwork admission](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/src/monster-art.ts)

Native GetMonster caches by the record's `_server` key. The 43 stages after the opening have 215 stable stage-specific enemy IDs. Each wave and preview links to the same definition across requests, with the original art namespace in `res_prefix`. The Server verifies these joins and art owners. Android rendering and combat pacing for these encounters still need playtesting. [Server reference construction](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/src/bootstrap.ts)

Wolf’s Mouth adds ten stages with the same geometric interpolation from the Area 50 anchor to Area 60. The final preview Strength is 51,000. The base regular has 1,250 HP, 180 ATK and 150 DEF. The boss has 6,400 HP, 285 ATK and 220 DEF. The four regulars use M035, M034, M041 and M036. Bosses rotate between M040, M044 and M057. These art and element pairs occur on original Episode actors. Their placement, ordinary fight stats and preview Strength are revival estimates. Each slot has a stage-specific cache key. [Area 57 Dispatch evidence](../../datasets/campaign/README.md)

## Skills and gear

The [installed ordinary skill selections](ordinary-skills.json) specify 55 encounter slots for 18 Hunters and five reconstructed slots for Bruce Bang, Lily & Lyla and Halloween Denali. The complete vector for each selected encounter slot retains its order, selectors, timing, rank and critical chance. The revival supplies its ordinary binding, display serials and descriptive name. The source index and actor ID identify the exact encounter. The reconstructed slots name the actor, skill type and effect index for each borrowed effect. Historical ordinary coefficients and titles generally remain unknown. [Original actor records](../../sources/client-tables/reference/EPISODE_STAT_ACTORS.json) · [Ordinary skill text](../../sources/client-tables/reference/SKILL_REF.json)

All 113 ordinary and awakened Hunter references have a two-star follow-up. Forty-one retain their earlier encounter selections. The [remaining 72 follow-ups](second-skills.json) match the target and effect described in the original ordinary text. The [generator](build-second-skills.py) identifies the encounter, slot and effect used for each clause and records every numerical substitution. Persistent removable effects use the original 999-second representation. Percentage and recovery magnitudes and the per-level increments are authored estimates. Calibur’s own speed penalty decreases from 20% at skill level zero to 5% at level 50. Monica gains a four-second reduction to her counterattack delay. The duration label and numeric labels keep their original display serials even when two text records share an index. [Client construction](../hunters/skill-followup-construction-contract.md)

Nineteen fifth skills retain their encounter records. The [94 reconstructed fifth skills](fifth-skills.json) include timed recovery, enemy debuffs and targeted immunity. Eight rows list an unresolved ordinary clause. Dumble’s effect reads Attack from the debuff recipient and Junia’s reads it from the opposing actor. Their coefficients are revival estimates. [Fifth-skill source choices](build-fifth-skills.py)

**Counterattack timing.** The original ordinary stage defaults are 999 seconds between Hunter counters, 0.5 seconds for the separate monster setting and 90 seconds of play. For Monica and awakened Hecate, the modeled five-star basic counter interval is three seconds. Stat 24 reads a reference of one, divides the raw skill magnitude by 100 and subtracts the result from the additive cooldown. With the ordinary 999-second base, the five-star effect therefore uses 99,600. Monica’s two-star follow-up subtracts another 0.75 seconds for four seconds. These durations are design choices. Other actor modes can load different level defaults. In the original ARM executable, the ordinary level loader reads `count_atk_delay` at ELF 0xa093a8 and stores it at level +0x248. The stat-24 branch at 0x98d242 subtracts its amount through `AddBuffCountAtkCool`. The getter at 0x98b39c clamps the combined cooldown at zero. The elapsed-time test at 0x970f18 precedes the stun and attack-lock checks. The timing gate can be checked offline, while actual retaliatory damage and animation require a battle. [Original stage constants](../../sources/client-tables/recovered-data/campaign-stages.raw-LEVELING-chunk9.txt)

Four ordinary third-slot descriptions account for 110 references. For the 105 without a matching encounter aura, the revival implements the described self attack, self defense, team HP or team attack. The shipped skill text supplies the behavior. The October estimate table supplies the balance choice of 8 + 0.4 per skill level for self bonuses and 4 + 0.2 per level for team bonuses, in percentage points. The original actor rows anchor the native targets and 300 ms refreshable aura records. Bibi’s ordinary text calls for self attack while her encounter third slot supplies stun resistance. Her ordinary card now uses self attack. Five other standard auras retain matching encounter magnitudes. Bear and Beckhen retain their special third-slot behavior. Papillon gains one second of periodic immunity every three seconds using Beckhen’s encounter effect. The separate critical-damage immunity remains unresolved. [Magnitude estimates](../hunters/base-stats-visual-hunt/skill-magnitude-estimates-2026-10-11/skill-magnitude-estimates-2026-10-11.tsv) · [Native registration and refresh](../hunters/skill-passive-registration-contract.md)

Some encounter slots differ materially from the ordinary text. Bruce Bang’s encounter 91 fourth slot repeats a block buff while his ordinary text describes Defense-based healing over time. Both of his healing slots use Bright’s matching periodic heal. The two Alia variants preserve their distinct ordinary Rage amounts. Audrey’s ordinary fourth-slot hit uses a coefficient calibrated to 2,000 neutral damage. Elemental adjustments still apply. Halloween Teresa’s second slot follows the ordinary critical-chance text. Other missing components include Beckhen’s Fight Club bonus and Sylvester’s additional stun. Published skill counts measure nonempty slots.

For the remaining slots, the dated 565-row estimates provide **display-level targets** keyed by card and slot. Their units and effect descriptions are part of each estimate. For example, direct damage uses `value=800`, `value_up=120`, and duration 0 seconds in the symbolic display equation. A DEF debuff uses 12, 0.6 and 4 seconds. The proposed three-second immunity cycle uses the observed range midpoint 0.75 seconds for the immunity window. For an effect with known behavior but missing magnitude, select the matching table archetype by effect, target scope and timing. For unknown behavior, the gameplay fallback is an empty effect list with zero magnitude, growth, duration and interval. A known literal chance or Rage cost comes from that Hunter's own shipped text or is left unset. Effect construction, parser scaling, signs, rank gates and ticks require their native contracts before any estimate becomes a wire value. For example, the native parser scales ordinary coefficients by 100 and durations by 1,000 while fixed damage and Rage have effect-specific handling. [Skill estimates](../hunters/base-stats-visual-hunt/skill-magnitude-estimates-2026-10-11/skill-magnitude-estimates-2026-10-11.tsv) · [Later material skill boundaries](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/later-material-skill-native-boundary-2026-10-23.md) · [Fixed damage parser audit](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/fixed-damage-skill-native-audit-2026-10-11.md)

The installed catalogue uses individual mechanics for all 113 primary skills. The revival replaced 66 early role estimates using the target, effect and cost in the ordinary text. Encounter records supply effect structure and selected magnitudes. The remaining 47 retain their prior effect lists. All 113 four-star starting chances follow the ordinary text. The revival reconstructed 73 missing fourth slots. Partial clauses and numerical choices are recorded with the Hunter. [Primary skills](primary-skills.json) · [Four-star skills](fourth-skills.json) · [Generator](build-active-skills.py) · [Shared effect sources](two_star_effects.py)

For unmeasured jewel numerics, use documented jewel-family and set identities. Apply a single modeled main stat for an approved family, indexed by jewel rank 1–5. At level zero use HP 6/12/20/30/44, ATK or DEF 2/4/7/11/16, percentage stats 0.5/1/1.5/2/2.5 percentage points, and additive crit-damage or block-reduction 1/2/3/4/5 points. HP regeneration uses 1/2/3/4/5 HP per native regeneration tick. At +15 double that starting value, interpolate linearly in between, then convert to the individual field's wire units once. Model substat unlocks at +3/+6/+9/+12 from distinct eligible families other than main. Give each one 25% of its same-rank level-zero main value, with no additional growth. Never round a nonzero percentage down before conversion. For measured jewel/main/sub tuples retain their observed totals only for that specific item context; the fallback does not overwrite a known set bonus. [Observed jewel effects](../../datasets/equipment/GEAR.md)

The observed gear cap is +134 ATK weapon, +102 DEF armor and +260 HP accessory at Lv.50. For a starter-neutral estimate, set those slots to zero at Lv.1 and use these rank-band endpoints, with linear growth within each band. Use the exact slot artwork and the current native equipment parser. For each stat, divide the difference from its base to the rank cap by 9 for rank 1 and by 10 for ranks 2–5. The rank-1 base is zero. The base in later bands is the prior band's cap, corresponding to native step zero. Store decimal increments with two places after conversion through the wire units, and round effective values only for display. This fits armor 101→102 at Lv.49→50. Apply a slot's curve only to its main stat and set the other eleven effects and two other core increments to zero as the model fallback. Expose authored gear through a separate candidate policy with original equipment art admission. The earlier accessory estimate starts at +135 HP at Lv.1, enough to overwhelm the observed opening HP if added to fresh Hunters' default Lv.1 gear. Preserve existing gem settings and keep undocumented jewel substats at zero in an ungemmed comparison. [Gear observations](../../datasets/equipment/GEAR.md) · [Accessory model](../hunters/base-stats-visual-hunt/accessory-stat-estimates-2026-10-11/REPORT.md) · [Native equipment arithmetic](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/hunter-equipment-growth-native-2026-10-11.md)

| Slot | Lv.1 | Lv.10 | Lv.20 | Lv.30 | Lv.40 | Lv.50 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Weapon ATK | 0 | 20 | 46 | 75 | 104 | 134 |
| Armor DEF | 0 | 14 | 36 | 62 | 92 | 102 |
| Accessory HP | 0 | 36 | 84 | 136 | 196 | 260 |

For example, rank-five armor gives base DEF 92 and growth 1 in effective units, so the equipment row writes `def: "9200"` and `def_up: "100"`. Rank-one accessory has base 0 and growth 4, giving +36 HP at Lv.10. The native mode-100 equipment row divides core and core growth fields by 100, while speed, critical chance, penetration and block chance retain their wire values. [Equipment reference format](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/equipment-reference-profile-2026-10-11.md)

## Qualification

Generate a per-field table with each estimate's method, observation locator and row key. Validate every published Hunter rank and all 50 stage IDs, all required actor owners, monotonic core stats on supported promotions, and exact parity of shipped Episode data. Compare before-contact HP, damage per hit, healing and defeat time with documented parties, ranks, skill levels and gear. Record native combat seconds and elapsed time separately. Playback of the September opening should account for the Area 5 tutorial defeat and retry and the level-20 owl preview. Test ordinary late stages independently from Episodes. Compare fresh and progressed saves under the same authored profile before enabling any gear, skill or late enemy changes. [Timing and encounter evidence](../balance-research-2026-11-23.md#follow-up-measurements)

## Catalogue lookup

This is a numerical lookup for all 113 card identities in the public catalogue. The eight `is_noncard` entries are outside the table. The birth column uses the legacy catalogue rarity where recorded, with 3★ as a simulation fallback where it is absent. Role uses that same catalogue, with the neutral shape and Support secondary defaults when absent. An _1 entry is modeled from the exact parent ID at 5★ and awakening step one. Its tuple and role inference share the parent's inputs. It is a separate lookup row for existing identity work, with no independent gameplay or art admission implied. For ordinary IDs, the art marker only records whether the exact `C<ID>.jet` basename appears in the legacy catalogue's art field. Actual draw families and profile delivery still require verification. [Identity rows](../../datasets/hunters/identities.json) · [Catalogue rarity, role and art fields](../../catalog/legacy-catalogue-data/card-catalogue.tsv)

To regenerate, filter `identities.json` by `is_noncard == false` and keep its order. Join the catalogue's `card_id` and the archive's `catalog_id` to the exact identity string. Apply the ordinary formulas above at the selected birth grade and round half up. Use the fitted opening ATK, DEF and growth for Captain 009, Tyltyl 004 and Scar 032. The next rank starts at or above the previous rank’s level-30 stats. For awakened rows use the ordinary parent's 5★ projection and round each of its six values after multiplying by 1.08. When the entire source row is unavailable, use the role or neutral estimates. Repeated tuples are expected where the same fallback and rank supply all six values. The runtime selects a smaller roster and may admit older ranks. [Archive inputs](../hunters/base-stats-visual-hunt/archived-hunter-database-2019.tsv)

| ID | Hunter | Birth grade or scenario | Role | Lv.1 HP/ATK/DEF | Growth HP/ATK/DEF | Core basis | Identity or art status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `001` | Lantern | 3★ | Bomber | 483/489/319 | 10/10/6 | Archive ratio | Catalogue card |
| `002` | Mowgli | 2★ | Offense | 298/230/192 | 6/5/4 | Archive ratio | Catalogue card |
| `003` | Nene | 3★ | Defense | 556/345/422 | 11/7/8 | Archive ratio | Catalogue card |
| `004` | Tyltyl | 1★ | Support | 156/174/179 | 1/1/1 | Opening HP and Strength fit | Catalogue card |
| `004_1` | Tyltyl (Awakened) | 5★ / awake 1 estimate | Support | 1307/906/931 | 26/18/18 | Parent 5★ × 1.08 | Awakened simulation |
| `005` | Gerard | 2★ | Defense | 298/172/252 | 6/3/5 | Archive ratio | Catalogue card |
| `005_1` | Gerard (Awakened) | 5★ / awake 1 estimate | Defense | 1448/838/1224 | 29/17/25 | Parent 5★ × 1.08 | Awakened simulation |
| `006` | Sylvester | 1★ | Offense | 164/130/100 | 3/3/2 | Archive ratio | Catalogue card |
| `007` | Metis | 1★ | Bomber | 146/144/100 | 3/3/2 | Archive ratio | Catalogue card |
| `008` | Akasha | 3★ | Support | 543/362/372 | 11/7/7 | Observed Akasha panel | Catalogue card |
| `009` | Captain | 1★ | Defense | 173/175/188 | 2/1/3 | Opening HP and Strength fit | Catalogue card |
| `009_1` | Captain (Awakened) | 5★ / awake 1 estimate | Defense | 1449/838/1224 | 29/17/25 | Parent 5★ × 1.08 | Awakened simulation |
| `010` | Vincent | 4★ | Offense | 977/782/561 | 20/16/11 | Archive ratio | Catalogue card |
| `010_1` | Vincent (Awakened) | 5★ / awake 1 estimate | Offense | 1715/1372/984 | 35/27/19 | Parent 5★ × 1.08 | Awakened simulation |
| `011` | Hecate | 1★ | Defense | 164/97/134 | 3/2/3 | Archive ratio | Catalogue card |
| `011_1` | Hecate (Awakened) | 5★ / awake 1 estimate | Defense | 1371/813/1120 | 27/16/23 | Parent 5★ × 1.08 | Awakened simulation |
| `012` | Karl Steiner | 3★ | Offense | 556/478/336 | 11/9/6 | Archive ratio | Catalogue card |
| `013` | Denali | 2★ | Support | 291/207/192 | 6/4/4 | Archive ratio | Catalogue card |
| `014` | Locke | 1★ | Bomber | 146/144/100 | 3/3/2 | Archive ratio | Catalogue card |
| `015` | Levi | 2★ | Bomber | 256/278/172 | 5/6/3 | Archive ratio | Catalogue card |
| `016` | Bruce Bang | 1★ | Support | 156/105/117 | 3/2/2 | Archive ratio | Catalogue card |
| `017` | Lapis | 1★ | Offense | 164/136/100 | 3/3/2 | Archive ratio | Catalogue card |
| `017_1` | Lapis (Awakened) | 5★ / awake 1 estimate | Offense | 1371/1139/836 | 27/23/16 | Parent 5★ × 1.08 | Awakened simulation |
| `018` | Robin | 1★ | Defense | 164/102/123 | 3/2/2 | Archive ratio | Catalogue card |
| `019` | Balian | 1★ | Offense | 164/130/100 | 3/3/2 | Archive ratio | Catalogue card |
| `019_1` | Balian (Awakened) | 5★ / awake 1 estimate | Offense | 1371/1090/836 | 27/22/16 | Parent 5★ × 1.08 | Awakened simulation |
| `020` | Sienna | 1★ | Bomber | 146/150/100 | 3/3/2 | Archive ratio | Catalogue card |
| `020_1` | Sienna (Awakened) | 5★ / awake 1 estimate | Bomber | 1220/1259/836 | 25/25/16 | Parent 5★ × 1.08 | Awakened simulation |
| `021` | Rebecca | 2★ | Offense | 298/245/172 | 6/5/3 | Archive ratio | Catalogue card |
| `021_1` | Rebecca (Awakened) | 5★ / awake 1 estimate | Offense | 1448/1191/836 | 29/24/16 | Parent 5★ × 1.08 | Awakened simulation |
| `022` | Sunny | 2★ | Support | 291/197/203 | 6/4/4 | Archive ratio | Catalogue card |
| `023` | Hermes | 3★ | Offense | 637/507/358 | 13/10/7 | Observed Hermes panel | Catalogue card |
| `024` | Riko | 2★ | Defense | 298/187/232 | 6/4/5 | Archive ratio | Catalogue card |
| `024_1` | Riko (Awakened) | 5★ / awake 1 estimate | Defense | 1448/909/1125 | 29/18/23 | Parent 5★ × 1.08 | Awakened simulation |
| `025` | Teddy Bomber | 2★ | Bomber | 256/268/182 | 5/5/4 | Archive ratio | Catalogue card |
| `026` | — | 3★ estimate | Unknown | 466/323/331 | 9/6/6 | Archive ratio | Catalogue card |
| `026_1` | — | 5★ / awake 1 estimate | Unknown | 1308/906/931 | 26/18/18 | Parent 5★ × 1.08 | Awakened simulation |
| `027` | Athena | 3★ | Defense | 556/327/440 | 11/6/9 | Archive ratio | Catalogue card |
| `028` | Octavia | 3★ | Offense | 556/428/336 | 11/8/6 | Archive ratio | Catalogue card |
| `029` | Kain | 3★ | Defense | 568/327/492 | 11/6/10 | Archive ratio | Catalogue card |
| `030` | Acerola | 2★ | Support | 291/197/203 | 6/4/4 | Archive ratio | Catalogue card |
| `031` | Diana | 3★ | Bomber | 483/485/336 | 10/10/6 | Archive ratio | Catalogue card |
| `032` | Scar | 2★ | Offense | 298/283/217 | 2/2/1 | Opening HP and Strength fit | Catalogue card |
| `033` | Patrone | 3★ | Bomber | 483/476/354 | 10/9/7 | Archive ratio | Catalogue card |
| `034` | — | 3★ estimate | Unknown | 516/324/401 | 10/6/8 | Archive ratio | Catalogue card |
| `034_1` | — | 5★ / awake 1 estimate | Unknown | 1448/909/1125 | 29/18/23 | Parent 5★ × 1.08 | Awakened simulation |
| `035` | Joy | 3★ | Support | 543/393/354 | 11/8/7 | Archive ratio | Catalogue card |
| `036` | Bear | 3★ | Defense | 611/359/422 | 12/7/8 | Archive ratio | Catalogue card |
| `037` | Natalia | 3★ | Offense | 556/419/369 | 11/8/7 | Archive ratio | Catalogue card |
| `038` | Rebecca (Christmas) | 3★ | Offense | 568/471/326 | 11/9/6 | Archive ratio | Catalogue card |
| `038_1` | — | 5★ / awake 1 estimate | Offense (parent) | 1596/1323/916 | 32/27/18 | Parent 5★ × 1.08 | Awakened simulation |
| `039` | Gullveig | 3★ | Bomber | 483/485/336 | 10/10/6 | Archive ratio | Catalogue card |
| `040` | Bibi | 3★ | Offense | 556/419/369 | 11/8/7 | Archive ratio | Catalogue card |
| `041` | Edward | 3★ | Defense | 578/341/440 | 11/7/9 | Archive ratio | Catalogue card |
| `042` | Santa Clauster | 3★ | Offense | 578/445/336 | 11/9/6 | Archive ratio | Catalogue card |
| `043` | Papillon | 3★ | Defense | 510/345/387 | 10/7/7 | Archive ratio | Catalogue card |
| `044` | Heidi | 3★ | Offense | 556/452/336 | 11/9/6 | Archive ratio | Catalogue card |
| `045` | Yuri | 3★ | Offense | 556/445/351 | 11/9/7 | Archive ratio | Catalogue card |
| `046` | Harley | 4★ | Defense | 1033/574/803 | 21/11/16 | Archive ratio | Catalogue card |
| `047` | Lily & Lyla | 4★ | Offense | 977/757/590 | 20/15/12 | Archive ratio | Catalogue card |
| `048` | Dumble | 3★ | Defense | 556/327/440 | 11/6/9 | Archive ratio | Catalogue card |
| `049` | Bright | 3★ | Support | 543/393/369 | 11/8/7 | Archive ratio | Catalogue card |
| `050` | Therapy | 3★ | Support | 543/392/372 | 11/8/7 | Archive ratio | Catalogue card |
| `051` | Beckhen | 3★ | Offense | 533/410/322 | 18/13/10 | Bounded Beckhen growth | Catalogue card |
| `052` | Windblade | 4★ | Offense | 994/754/652 | 20/15/13 | Archive ratio | Catalogue card |
| `053` | Calibur | 3★ | Defense | 556/402/502 | 11/8/10 | Archive ratio | Catalogue card |
| `054` | Dino | 3★ | Bomber | 495/489/363 | 10/10/7 | Archive ratio | Catalogue card |
| `055` | Apollon | 3★ | Bomber | 495/489/346 | 10/10/7 | Archive ratio | Catalogue card |
| `056` | Genovia | 4★ | Offense | 904/695/565 | 18/14/11 | Role estimate | Catalogue card |
| `056_1` | Genovia (Awakened) | 5★ / awake 1 estimate | Offense | 1585/1219/993 | 31/25/19 | Parent 5★ × 1.08 | Awakened simulation |
| `057` | Pansy | 3★ | Support | 553/362/393 | 11/7/8 | Archive ratio | Catalogue card |
| `058` | Crocus | 3★ | Support | 543/383/393 | 11/7/8 | Archive ratio | Catalogue card |
| `059` | Lantern (Halloween) | 3★ | Bomber | 483/489/319 | 10/10/6 | Archive ratio | Catalogue card |
| `060` | Denali (Halloween) | 3★ | Support | 543/393/354 | 11/8/7 | Archive ratio | Catalogue card |
| `061` | Chichi | 3★ | Offense | 578/445/390 | 11/9/8 | Archive ratio | Catalogue card |
| `062` | Juno | 3★ | Defense | 625/353/502 | 12/7/10 | Archive ratio | Catalogue card |
| `063` | Erise | 4★ | Defense | 1026/709/803 | 21/14/16 | Archive ratio | Catalogue card |
| `064` | Geranium | 4★ | Bomber | 852/735/536 | 17/15/11 | Role estimate | Catalogue card |
| `065` | Teresa | 4★ | Support | 869/579/595 | 17/12/12 | Role estimate | Catalogue card |
| `066` | Mary | 4★ | Offense | 904/695/565 | 18/14/11 | Role estimate | Catalogue card |
| `067` | Judith | 4★ | Bomber | 852/735/536 | 17/15/11 | Role estimate | Catalogue card |
| `068` | Selene | 4★ | Bomber | 852/735/536 | 17/15/11 | Role estimate | Catalogue card |
| `069` | Celine | 4★ | Support | 869/579/595 | 17/12/12 | Role estimate | Catalogue card |
| `070` | Alia | 4★ | Support | 869/579/595 | 17/12/12 | Role estimate | Catalogue card |
| `071` | Anemone | 4★ | Defense | 939/544/684 | 19/11/14 | Role estimate | Catalogue card |
| `072` | Audrey | 4★ | Bomber | 852/735/536 | 17/15/11 | Role estimate | Catalogue card |
| `073` | Sofia | 4★ | Support | 869/579/595 | 17/12/12 | Role estimate | Catalogue card |
| `074` | Leon | 4★ | Support | 869/579/595 | 17/12/12 | Role estimate | Catalogue card |
| `075` | Bella | 4★ | Offense | 904/695/565 | 18/14/11 | Role estimate | Catalogue card |
| `076` | Junia | 4★ | Defense | 939/544/684 | 19/11/14 | Role estimate | Catalogue card |
| `077` | Blondie | 4★ | Bomber | 852/735/536 | 17/15/11 | Role estimate | Catalogue card |
| `078` | Teresa (Halloween) | 4★ | Support | 869/579/595 | 17/12/12 | Role estimate | Catalogue card |
| `079` | Lawrence | 4★ | Defense | 939/544/684 | 19/11/14 | Role estimate | Catalogue card |
| `080` | Westfield | 4★ | Support | 869/579/595 | 17/12/12 | Role estimate | Catalogue card |
| `081` | Monica | 4★ | Defense | 939/544/684 | 19/11/14 | Role estimate | Catalogue card |
| `082` | Mary (Christmas) | 4★ | Offense | 904/695/565 | 18/14/11 | Role estimate | Catalogue card |
| `083` | Kamala | 4★ | Defense | 939/544/684 | 19/11/14 | Role estimate | Catalogue card |
| `084` | Lottery Mouse | 4★ | Bomber | 852/735/536 | 17/15/11 | Role estimate | Catalogue card |
| `085` | — | 3★ estimate | Unknown | 543/362/372 | 11/7/7 | Neutral role estimate | Catalogue card |
| `086` | Genovia (Valentine) | 4★ | Offense | 904/695/565 | 18/14/11 | Role estimate | Catalogue card |
| `086_1` | — | 5★ / awake 1 estimate | Offense (parent) | 1585/1219/993 | 31/25/19 | Parent 5★ × 1.08 | Awakened simulation |
| `087` | — | 3★ estimate | Unknown | 543/362/372 | 11/7/7 | Neutral role estimate | Catalogue card |
| `088` | — | 3★ estimate | Unknown | 543/362/372 | 11/7/7 | Neutral role estimate | Catalogue card |
| `089` | Clara | 4★ | Support | 869/579/595 | 17/12/12 | Role estimate | Catalogue card |
| `090` | Katrina | 4★ | Offense | 904/695/565 | 18/14/11 | Role estimate | Catalogue card |
| `091` | Anemone (Kid) | 4★ | Defense | 939/544/684 | 19/11/14 | Role estimate | Catalogue card |
| `092` | Themis | 4★ | Bomber | 852/735/536 | 17/15/11 | Role estimate | Catalogue card |
| `093` | Bella (Summer) | 4★ | Offense | 904/695/565 | 18/14/11 | Role estimate | Catalogue card |
| `094` | Leon (Summer) | 4★ | Support | 869/579/595 | 17/12/12 | Role estimate | Catalogue card |
| `095` | — | 3★ estimate | Unknown | 543/362/372 | 11/7/7 | Neutral role estimate | Catalogue card |
| `096` | Estelle | 4★ | Offense | 904/695/565 | 18/14/11 | Role estimate | Catalogue card |
| `097` | Lily & Lyla (Christmas) | 4★ | Offense | 904/695/565 | 18/14/11 | Role estimate | Catalogue card |
| `098` | Selene (Valentine) | 4★ | Bomber | 852/735/536 | 17/15/11 | Role estimate | Catalogue card |

## Opening party Strength cross-check, December 4

The original ARM routines reproduced ten individual Strength readings on the December 3 Android balance. Before Dispatch the screen showed 138/38/667 for Captain, Tyltyl and Scar. After Dispatch it showed 355/180/1,145, with Scar five levels above the historical footage. The revised opening uses integer ATK and DEF growth fitted to four comparable party screens. HP and its growth keep the earlier measured anchors.

| Blustone 2 moment | Levels | Recorded Strength | Revised Strength |
| --- | --- | --- | --- |
| Area 4 team selection | 4/4/1 | 336/231/818 | 336/229/816 |
| Before Dispatch | 5/5/2 | 345/235/828 | 345/233/826 |
| Lapis rematch | 25/25/17 | 536/317/969 | 536/318/970 |
| First Gym visit | 27/27/18 | 556/325/978 | 556/327/980 |

Captain also reaches the observed 586 at one-star level 30 and 799 immediately after promotion. His two-star row starts at 298/204/290 HP/ATK/DEF with growth of 6/3/5. Tyltyl’s two-star row starts at 269/203/208 to preserve her level-30 stats across promotion. Several ATK/DEF pairs fit the same Strength, and the footage leaves equipment bonuses uncertain. [Historical readings](../../datasets/gameplay/balance-observations.json) · [Installed curves](core-curves.json)

Silent Forest, Black Rock Mountain, Emerald Canyon and Crimson Chasm use separate opponent rotations. Their final preview Strength values are 57,000, 64,000, 72,000 and 80,000. The Area 100 boss uses M100 with 9,700 HP, 415 ATK and 315 DEF. The regular and boss stat curves interpolate between the ten-stage endpoints. Placement, stats and difficulty are revival estimates. The formation table retains the original Episode art and element pairs. [Encounter table](expedition-encounters.json) · [Historical stages](../../datasets/campaign/README.md#silent-forest-through-crimson-chasm)
