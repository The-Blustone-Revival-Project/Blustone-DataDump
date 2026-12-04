# Expeditions

## Midgard Snowfields

One September 2019 Blustone 2 playthrough follows the Captain, Tyltyl and, from Area 4, Scar. HP is the value at full health before contact. All seven entries quote six Fuel.

| Area | Entry levels, Captain / Tyltyl / Scar | Full HP, same order | First victory, Rupees |
| ---: | --- | --- | ---: |
| 1 | 1 / 1 / — | 173 / 156 / — | 56 |
| 2 | 2 / 2 / — | 175 / 157 / — | 54 |
| 3 | 3 / 3 / — | 177 / 158 / — | 54 |
| 4 | 4 / 4 / 1 | 179 / 159 / 298 | 54 |
| 5 | 25 / 25 / 17 | 222 / 180 / 331 | 56 |
| 6 | 26 / 26 / 17 | 224 / 181 / 331 | 52 |
| 7 | 26 / 26 / 17 | 224 / 181 / 331 | 52 |

The seven receipts total **378 Rupees**. Area 5 pays on the successful retry after the guided loss to Lapis. The Area 7 team-level popup separately awards 60 Fuel and raises the Fuel cap by one. [Stage data and footage](snowfields-gameplay.json) · [Level-up popup](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=675s)

The recording shows 114/61 Fuel before Area 2 and 102/61 before Area 4. The next team level raises it to 156/62 before Area 5. After the free Dispatch and the six-Fuel retry, Area 6 shows 150/62 and Area 7 shows 144/62. The balances imply a starting wallet of 60/60 if the first clear costs six Fuel and grants the displayed 60-Fuel level-up award. Team-level crossings fall on Areas 1, 4 and 7. The underlying team XP awards are unknown. [Area 2 preparation](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=4s) · [Area 4](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=245s) · [After Dispatch](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=452s) · [Area 7](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=608s)

The male Captain’s original identity is `009`. The publisher catalogue lists the one-star Lightning Defense protagonist. The opening Episode actors bind `009` to `C009`, and the decoded `C009_Q.jet` portrait matches the brown hair and red coat in the Gym recording. Tyltyl is `004`. Scar is `032`. [Captain catalogue](../hunters/catalogue/009.md) · [Episode actor records](../../exports/server/EPISODE_STAT_ACTORS.json) · [Gym recording](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=718s)

### Opening Hunter progression in the revival

The 2019 recording shows Captain, Tyltyl and Scar entering the guided Dispatch at levels 5/5/2 and returning at 25/25/17. The first two reach level 26 by Area 6, while Scar still shows level 17 before Area 7. The December 3 Android run overshot Scar by five levels on the rematch.

The revival assigns 100, 100, 150, 100, 50, 40 and 60 Hunter XP to the seven wins. The free 20-run Dispatch pays the participating tutorial Scar 1,500 XP and the other participants 2,000 each. These amounts reconstruct the observed levels. The footage does not show the original XP awards. The last clear yields 27/27/18 on the revival curve, matching the first Gym roster in the footage. At those levels the revival gives 556/327/980 Strength against the observed 556/325/978. [Installed economy data](../../findings/balance/economy-model.json) · [Historical Dispatch readings](../gameplay/balance-observations.json)

## Expedition scenery

Each destination has ten stages. Map positions run from one to ten within each destination. Stage titles count across destinations from Area 1 to Area 190. The shipped environment catalogue and installed artwork identify these landscapes. The opening footage establishes the Snowfields placement. The placement of Glacier, Red Rock, Aurora Tundra and Deep Cavern, and the English name Red Rock, are revival choices. The Area 57 and 60 screens anchor Wolf’s Mouth.

| Destination | Environment ID | Map | Preparation |
| --- | ---: | --- | --- |
| Midgard Snowfields | 3 | ST003BG | STI003B |
| Glacier | 2 | ST002BG | STI002B |
| Red Rock | 4 | ST004BG | STI004B |
| Aurora Tundra | 5 | ST005BG | STI005B |
| Deep Cavern | 6 | ST006BG | STI006B |
| Wolf’s Mouth | 7 | ST001BG | STI001B |
| Silent Forest | 12 | ST005BG | STI005B |
| Black Rock Mountain | 4 | ST004BG | STI004B |
| Emerald Canyon | 2 | ST002BG | STI002B |
| Crimson Chasm | 10 | ST003BG | STI003B |
| Flamestone Basin | 11 | ST004BG | STI004B |
| Non-melting Forest | 12 | ST005BG | STI005B |
| Crescent Hill | 13 | ST001BG | STI001B |
| Burned Forest | 14 | ST004BG | STI004B |
| Blue Wing Valley | 15 | ST002BG | STI002B |
| Forest of the Wanderers | 16 | ST001BG | STI001B |
| Hawk Turn Highlands | 17 | ST004BG | STI004B |
| West Forest Outskirts | 18 | ST001BG | STI001B |
| Gray Valley | 19 | ST005BG | STI005B |

For each row the original package also contains five scrolling battle layers, A1 through E1. The nineteen destinations share six scenery packages. All 42 distinct map, preparation and battle animations resolve to sprite and image records in those packages. Android rendering after the opening region still needs verification. [Shipped environment rows](../../exports/server/environments.csv) · [Runtime assignments](../../findings/balance/expedition-scenery.json)

## First guided recruit

After the Area 3 victory, the guide sends the Captain to the Suspicious Shop and introduces the Lottery Mouse. The Recruit screen displays a balance of 30 Manda, a price of 30 and zero in the other two counters. The player performs the fishing-style recruitment minigame. The result identifies the level-one, two-star Wandering Fighter Scar, an Ice Offense Hunter. He joins before Area 4. These screens establish one result and its displayed price. The underlying draw odds and whether the server guaranteed Scar remain unknown. [Referral](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=120s) · [Recruit quote](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=164s) · [Scar result](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=192s)

The surviving client introduces the offer as a first-visit gift and displays 30 Free Manda. Its tutorial action posts `/shop/GachaPremium` for one draw, type 1 and bonus level 2, between tutorial steps 2/0 and 2/1. The Hunter comes from the premium result. The later Sylvester trace exchange uses separate tutorial step 37/1. The original Server’s ledger for the gift and charge is unknown. [Shipped first-visit text](../../sources/client-tables/recovered-data/leveldb-tables/all-tables.json#L55494) · [Premium result contract](../../findings/economy/gacha-premium-contract.md) · [Search tutorial](../../findings/revival/search-guide-completion.md)

The original deck guide reads tutorial 2/2 before pointing to the third Hunter. The final preparation callback removes the local `tuto_gacha` marker, acknowledges 2/2 and then starts the mission. The revival keeps this step pending while Scar joins the party. The deck check begins at ARM ELF offset `0xfdd40c`, and the preparation callback calls the marker removal at `0xeeae10`.

## First Gym visit

After Area 7, Westfield trains the Captain with a separate red-capped, sunglasses-wearing partner showing max level, the Fire icon and Strength 0. The advancement screen shows the same partner portrait again. The visible Captain goes from one star, level 27 and Strength 556 to level 30 and Strength 586, then to two stars, level 1 and Strength 799. The promotion result names the new skill **Increased Block Chance**. Both tutorial quotes are zero Rupees. [Training](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=744s) · [Advancement](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=790s)

The portrait matches the decoded original `C902_TH → C902_THN → NRXO56` in `C902.jet` (SHA-256 `2b7d9c46eb402687f0a048c632e099b175bddba8328344af55adba970b3295ec`). The reference text identifies 902 as the two-star Trainer. The match establishes the artwork. The recording does not expose either instance ID or show how the partners enter inventory. [Trainer catalogue](../hunters/catalogue/902.md)

The revival issues an unlocked, max-level two-star Trainer (902) when the player opens the first lesson and a one-star Trainer (901) after the Captain reaches level 30. The original English descriptions identify both grades as substitutes for Hunters in training and advancement. The one-star second partner satisfies the Captain’s same-grade promotion requirement. Both owned Trainer references select the red-cap portrait seen in the footage. The two IDs, grant timing and one-star portrait assignment are reconstruction choices. Completing both lessons costs zero Rupees and leaves Tyltyl and Scar in the party. [Character table](../../sources/client-tables/reference/CHAR_STR.json) · [Installed terms](../../findings/balance/economy-model.json)

## Snowfields scenery

The September 2019 footage shows a red-rock arch on the area map and snow-covered red cliffs behind preparation and combat. The original `ST003.jet` contains all three views. Its map animation is `ST003BG` (sprite `ST003_BG`), its preparation art is `STI003B` (sprite `STI003B_01`), and its battle layers are `STI003_A1` through `STI003_E1`. The pack SHA-256 is `a58c3a55a0b89c4beaf73bc46babac9b837874c5dabad88bc1b7c099fcd87e61`. Multiple rows in the original environment table use the same `STI003` prefix. The Server uses row 3 as a reconstruction choice. The footage identifies the art family more precisely than the selector. [Area map](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=4s) · [Preparation](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=58s) · [Battle](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=465s)

## Snowfields opponents

The September 2019 recording shows three creatures on the preparation screen in five ordinary areas. The fight also includes creatures absent from the preview. The last pictured opponent appears after the warning. Names below describe visible artwork. Colour and silhouette are sufficient to identify the matching animation family, but several original actor namespaces contain the same design.

| Area | Preparation portraits, top to bottom | Opponent Strength | Battle evidence |
| --- | --- | ---: | --- |
| 2 | White round creature (5), yellow bird (5), blue spiny beast (10) | Unconfirmed | The blue spiny boss enters with a 450 HP bar. [Preparation and fight](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=9s) |
| 3 | Yellow bird (5), white round creature (5), orange owl (10) | Unconfirmed | A blue penguin is the opening contact. The orange owl enters with a 450 HP bar. [Preparation](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=58s) · [Boss](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=83s) |
| 4 | White round creature, yellow bird, blue spiny beast, all level 10 | Unconfirmed | Scar meets an orange round creature, blue penguin and yellow bird before the blue spiny boss. [Tutorial and fight](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=254s) |
| 5 | Lapis alone, level 1 | 1,140 | Lapis starts with 2,700 HP and ten health pages on the first attempt and the successful retry. The player loses the first fight, trains through Dispatch and returns to the same opponent. [First fight](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=343s) · [Retry](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=462s). [Preparation](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=452s) |
| 6 | White round creature, yellow bird, red spiny beast, all level 10 | 1,300 | Orange and white round creatures, blue penguin and yellow bird precede the red boss. [Preparation and fight](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=527s) |
| 7 | Yellow bird level 10, white round creature level 10, orange owl level 20 | 1,450 | A blue penguin opens and the orange owl closes the fight. [Preparation](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=608s) · [Boss](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=635s) |

On the first Area 5 attempt, Lapis draws her sword and a blue ice crystal forms around Scar. The original effect movie `C017_E05` matches the crystal in the footage. The original Episode 4 opponent `CB0401_017_1` has a four-second bleeding skill. The revival uses that opponent’s damage and eight-second cooldown in Area 5. The recording leaves the original cooldown, damage and any stun unresolved. The English display name **Frost Sword** comes from Lapis’s weapon entry. Her historical skill title is unknown. [First cast](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=352s) · [Stage observations](../../findings/campaign/snowfields-opponents-2026-12-04.json) · [Revival encounter data](../../findings/balance/expedition-encounters.json)

The original packs offer these visual matches. `M001.jet` contains the yellow bird (`M003`), `M002.jet` the white and orange round creatures (`M004/M006`), `M004.jet` the orange owl (`M012`), and `M007.jet` the blue and red spiny creatures (`M019/M020`). The blue penguin occurs as `M001` in `M001.jet` and `M022` in `M008.jet`. Internal server IDs, exact wave boundaries, per-hit timing and the complete enemy stat table remain open. [Original animation inventory](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/resources/reference/monster-art-namespaces.json)

## Silent Forest through Crimson Chasm

| Revival areas | Destination | Fuel per run | Surviving evidence |
| --- | --- | ---: | --- |
| 61–70 | Silent Forest | 7 | A June 2017 quote shows one run at Area 66 for 7 Fuel. Area 70 shows 50 runs for 350. [Area 66](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-03.tsv#L51) · [Area 70](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-35.tsv#L39) |
| 71–80 | Black Rock Mountain | 8 | An undated Area 80 preparation shows four available items, three opponents and an 8-Fuel entry. An August 2017 item window names Mt. Black Rock at Area 76. [Area 80](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-25.tsv#L50) · [Area 76](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-43.tsv#L5) |
| 81–90 | Emerald Canyon | 8 | A version 1110 profile places Area 85 here. The revival estimates 8 Fuel from its neighbors. [Area 85](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-43.tsv#L16) |
| 91–100 | Crimson Chasm | 8 | A September 2017 map shows all ten nodes and chests at 10, 20 and 30 stars. The Area 98 and 100 screens each quote 376 Fuel for 47 runs. [Map](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-44.tsv#L43) · [Area 98](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-42.tsv#L33) · [Area 100](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-32.tsv#L12) |

The dated 2017 screens belong to Blustone 1. They establish individual locations and quotes. The revival assigns continuous ten-stage regions and fills the neighboring prices, encounters, art and rewards. A party Strength total in a Dispatch window measures the selected Hunters. Blustone 2 timings and enemy stats for these stages remain unknown.

The August 2017 Rusty Metal Piece window shows nine owned and a Move button beside Area 76. The full-view transcription also records Areas 81 and 86. All three stages now give the material, display it before battle and appear in its source list. The remaining stage materials follow revival farming rules. The original cruise layout has distinct marker positions for the four added destinations. The preparation layout has four item buttons, and the native stage-confirmation loop selects at most four item references in order. The original client activates an item’s Move button after the source stage earns stars. [Item window](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-43.tsv#L5) · [Source navigation](../../findings/campaign/training-trace-stage-gateway.md)

A September 2018 profile independently places Crescent Hill at Area 128. Later screenshots put Hawk Turn Highlands at 230 and Top of the Crimson Chasm at 429. The placements beyond Area 130 remain open across versions. [Area 128](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-59.tsv#L5) · [Area 230](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-62.tsv#L46) · [Area 429](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-19.tsv#L44)

## Flamestone Basin through Crescent Hill

| Areas | Archived destination | Fuel per run | Enemy elements | Hunter trace | Archived XP and Rupees per stage |
| --- | --- | ---: | --- | --- | --- |
| 101–110 | Flamestone Basin | 9 | Ice, Fire | Denali | 21 XP, 135 ± 5 Rupees |
| 111–120 | Non-melting Forest | 9 | Lightning, Ice | Gerard | Unrecorded |
| 121–130 | Crescent Hill | 9 | Lightning, Ice | Gerard | 23 XP, 140 ± 5 Rupees |

The August 2019 community archive preserves the location tables, including the image labels for the opposing elements and obtainable traces. The capture dates establish the age of the pages. They do not establish which patch supplied every value. The revival carries the nine-Fuel price forward and sets repeat pay at 495 Rupees to continue its existing late-game economy. Internal stage IDs, monster stats, the 1,000-Rupee first-clear bonus and trace quantities are reconstruction choices. [Flamestone Basin, revision 3270](https://web.archive.org/web/20190821031257id_/https://vsfan.net/wiki/Flamestone_Basin) · [Non-melting Forest, revision 3279](https://web.archive.org/web/20190821024028id_/https://vsfan.net/wiki/Non-melting_Forest) · [Crescent Hill, revision 5832](https://web.archive.org/web/20190821035813id_/https://vsfan.net/wiki/Crescent_Hill)

The July 2018 Blustone 1 Area 115 screen gives four opponent portraits. The revival supplies M010 (Ice owl, level 10), M012 (Lightning owl, level 20), M019 (Ice hedgehog, level 20) and M007 (Ice narwhal, level 5). The first three rings are gold and the narwhal’s is green. The art matches establish the appearance. The first three designs also occur under other original namespaces. The chosen IDs and assignment of the narwhal to the last wave are revival decisions. The original environment names at rows 12 and 13 match the forest and hill, respectively. [Area 115 record](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-57.tsv#L16) · [Original environment table](../../exports/server/environments.csv)

The two displayed drops at 115 are the blue Metron Fragment pile and Gerard’s paper trace portrait. The June 2021 named Blustone 2 Market offer shows the later faceted blue pile. In the installed client its full-size sprite is `UI_TUTO.jet / UI_ITM_8 → FCCO3G`; its smaller counterpart is `PK_RENEW.jet / UI_ITM_8XS → ZSWRVM`. Later Gerard trace art uses `UI_ITEM_CHA.jet / IT_CHA_005`. The revival awards one of each at Area 115 and one trace at each of four finales. Denali drops at Areas 100 and 110, Gerard at 120 and 130. Both manual wins and ordinary Dispatch settle these awards. The revival exchange charged 40 traces to recruit each two-star Hunter in a signed run. The older community catalogue lists a 100-trace exchange. Original drop probabilities and inventory IDs remain unknown. [2021 Market observation](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-68.tsv#L18) · [Trace source inventory](../../findings/hunters/base-stats-visual-hunt/vsfan-wiki-2026-10-05.md) · [Playable terms](../../findings/balance/economy-model.json)

## Burned Forest through Forest of the Wanderers

| Revival areas | Destination | Original environment | Fuel per run | Archived enemy elements | Obtainable trace |
| --- | --- | --- | ---: | --- | --- |
| 131–140 | Burned Forest | 14, STI004 | 10 | Lightning and Ice | Levi |
| 141–150 | Blue Wing Valley | 15, STI002 | 10 | Lightning and Ice | Levi |
| 151–160 | Forest of the Wanderers | 16, STI001 | 10 | Lightning and Ice | Scar |

The twelve structured observations cover six location tables, one victory receipt, four profiles and one Search screen. [Source records](../../findings/campaign/later-expedition-observations.json) The three August 2019 archived pages identify Fuel, elements and trace identity. Their navigation table and previous/next links give the order above. The individual infoboxes disagree on numbering. Both Burned Forest and Blue Wing Valley say 131–140, and Forest of the Wanderers says 141–150. The installed Korean environment table independently names the same three destinations in positions 14, 15 and 16. The revival uses that order and ten stages per destination. The exact Blustone 2 stage boundaries remain unverified. [Burned Forest](https://web.archive.org/web/20190821024040id_/https://vsfan.net/wiki/Burned_Forest) · [Blue Wing Valley](https://web.archive.org/web/20190821035109id_/https://vsfan.net/wiki/Blue_Wing_Valley) · [Forest of the Wanderers](https://web.archive.org/web/20190821031610id_/https://vsfan.net/wiki/Forest_of_the_Wanderers) · [Original environment catalogue](../../exports/server/environments.csv)

An April 2018 Blustone 1 result screen records three stars, 159 Rupees and one blue crystal at **Forest of the Wanderers, Area 1**. The screenshot transcription supplies neither an item ID nor a drop probability. The revival pays 550 base Rupees per replay or Dispatch in these regions and places one Levi or Scar trace at the corresponding finale. The trace item detail links back to its source, and forty traces recruit that two-star Hunter. The older catalogue lists 100 for Levi. [Historical Levi entry](../../findings/hunters/base-stats-visual-hunt/vsfan-wiki-2026-10-05.md#L796)

Enemy composition, numerical stats, trace quantities and regional XP are revival tuning. [Historical victory receipt](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-51.tsv#L47) · [Playable economy](../../findings/balance/economy-model.json) · [Encounter strengths and formations](../../findings/balance/expedition-encounters.json)

## Hawk Turn Highlands through Gray Valley

| Revival areas | Destination | Archived Fuel | Archived enemy elements | Archived trace | Revival base Rupees per replay |
| --- | --- | ---: | --- | --- | ---: |
| 161–170 | Hawk Turn Highlands | 10 | Ice and Fire | Scar | 550 |
| 171–180 | West Forest Outskirts | 12 | Lightning and Ice | Acerola | 660 |
| 181–190 | Gray Valley | 12 | Lightning and Fire | Acerola | 660 |

The archive gives no Rupee amounts for these three regions. West Forest Outskirts and Gray Valley list 32 EXP without identifying the recipient. The revival assigns 270, 320 and 320 Hunter XP per run and one trace at each regional finale. Five 12-Fuel replays yield 3,300 base Rupees against a 5,000-Rupee refill of 60 Fuel. [Hawk Turn Highlands](https://web.archive.org/web/20190821030056id_/https://vsfan.net/wiki/Hawk_Turn_Highlands) · [West Forest Outskirts](https://web.archive.org/web/20190821010555id_/https://vsfan.net/wiki/West_Forest_Outskirts) · [Gray Valley](https://web.archive.org/web/20190826065814id_/https://vsfan.net/wiki/Gray_Valley)

## Later numbering across versions

Beyond Crescent Hill the archived navigation table places Hawk Turn Highlands at 161–170. A June 2019 Blustone 2 profile visibly places it at 230. The Hawk Turn page’s own infobox gives 151–160. The revival uses the earlier navigation range, which agrees with the October 2018 Area 166 profile. The later version’s surrounding boundaries remain unknown. [Navigation table](https://web.archive.org/web/20190821035813id_/https://vsfan.net/wiki/Crescent_Hill) · [Area 230 profile](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-62.tsv#L46)

An October 2, 2018 profile transcription independently places Hawk Turn Highlands at Area 166, within the archived 161–170 range. Another profile transcription records **Heart of the Cryogenic Abyss at Area 194**. That file has no capture date in its name. Both are individual position readings. The 194 screen supplies neither a region boundary nor stage Fuel or drops. A dated 2018 Search screen also calls a timed Extreme search “The Heart of the Cryogenic Abyss.” Extending Expedition past Gray Valley requires evidence of the next destination and its placement. [Search transcription](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-11.tsv#L10) The different Hawk Turn readings at 166 and 230 should stay attached to their respective versions. [October 2018 profile](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-59.tsv#L19) · [Area 194 profile](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-72.tsv#L32)

## Wolf’s Mouth

A June 2021 Blustone 2 screen quotes 120 Fuel and 48 minutes for 20 Dispatches at Area 57. The team shows individual Strength values of 1,804, 1,249, 1,199 and 754. It shows a Dispatch quote, which leaves enemy stats, battle duration and reward payouts unknown. A separate March 2018 Blustone 1 profile records Wolf’s Mouth Area 60. Its Fight Club attacking power belongs to the player. [2021 Dispatch transcription](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-68.tsv#L22) · [2018 profile transcription](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-49.tsv#L33)

The revival groups global Areas 51–60 under Wolf’s Mouth. The internal IDs from `n_06_01` to `n_06_10`, white-forest scenery and five-enemy formations are authored. Each stage costs six Fuel. The original client applies the selected Guild time multiplier to a 150-second base per Dispatch. The observed quote averages 144 seconds per run. The Guild benefit on that account is unknown. [Scenery and provenance](../../findings/balance/expedition-scenery.json) · [Revival reward terms](../../findings/balance/economy-model.json)

## Repeat income and cost

Twenty guided dispatches to cleared Area 4 paid **1,098 Rupees**, averaging **54.9 per run**. The tutorial waived both Fuel and Skip All. Individual payouts and ordinary manual replay income are unknown. At Wolf’s Mouth Area 57, a later screen quotes **120 Fuel and 48 minutes for 20 runs** and ends before settlement. [Area 4 receipt](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=434s) · [Area 57 quote](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-68.tsv#L22)

[Campaign stage IDs](stage-identifiers.json) · [Detailed observations](../gameplay/balance-observations.json) · [Campaign research](../../findings/campaign/)
