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

## First guided recruit

After the Area 3 victory, the guide sends the Captain to the Suspicious Shop and introduces the Lottery Mouse. The Recruit screen displays a balance of 30 Manda, a price of 30 and zero in the other two counters. The player performs the fishing-style recruitment minigame. The result identifies the level-one, two-star Wandering Fighter Scar, an Ice Offense Hunter. He joins before Area 4. These screens establish one result and its displayed price. The underlying draw odds and whether the server guaranteed Scar remain unknown. [Referral](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=120s) · [Recruit quote](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=164s) · [Scar result](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=192s)

## First Gym visit

After Area 7, Westfield trains the Captain with a separate red-capped, sunglasses-wearing partner showing max level, the Fire icon and Strength 0. The advancement screen shows the same partner portrait again. The visible Captain goes from one star, level 27 and Strength 556 to level 30 and Strength 586, then to two stars, level 1 and Strength 799. Both tutorial quotes are zero Rupees. [Training](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=744s) · [Advancement](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=790s)

The portrait matches the decoded original `C902_TH → C902_THN → NRXO56` in `C902.jet` (SHA-256 `2b7d9c46eb402687f0a048c632e099b175bddba8328344af55adba970b3295ec`). The reference text identifies 902 as the two-star Trainer. The match establishes the artwork. The tutorial partner’s wire ID, supplied rank, delivery and replacement between actions still need verification. [Trainer catalogue](../hunters/catalogue/902.md)

## Snowfields scenery

The September 2019 footage shows a red-rock arch on the area map and snow-covered red cliffs behind preparation and combat. The original `ST003.jet` contains all three views. Its map animation is `ST003BG` (sprite `ST003_BG`), its preparation art is `STI003B` (sprite `STI003B_01`), and its battle layers are `STI003_A1` through `STI003_E1`. The pack SHA-256 is `a58c3a55a0b89c4beaf73bc46babac9b837874c5dabad88bc1b7c099fcd87e61`. Multiple rows in the original environment table use the same `STI003` prefix. The Server uses row 3 as a reconstruction choice. The footage identifies the art family more precisely than the selector. [Area map](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=4s) · [Preparation](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=58s) · [Battle](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=465s)

## Snowfields opponents

The September 2019 recording shows three creatures on the preparation screen in five ordinary areas. The fight also includes creatures absent from the preview. The last pictured opponent appears after the warning. Names below describe visible artwork. Colour and silhouette are sufficient to identify the matching animation family, but several original actor namespaces contain the same design.

| Area | Preparation portraits, top to bottom | Opponent Strength | Battle evidence |
| --- | --- | ---: | --- |
| 2 | White round creature, yellow bird, blue spiny beast | Unconfirmed | The blue spiny boss enters with a 450 HP bar. [Preparation and fight](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=9s) |
| 3 | Yellow bird, white round creature, orange owl | Unconfirmed | A blue penguin is the opening contact. The orange owl enters with a 450 HP bar. [Preparation](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=58s) · [Boss](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=83s) |
| 4 | White round creature, yellow bird, blue spiny beast | Unconfirmed | Scar meets an orange round creature, blue penguin and yellow bird before the blue spiny boss. [Tutorial and fight](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=254s) |
| 5 | Lapis alone, level 1 | 1,140 | Lapis starts with 2,700 HP and ten health pages on the first attempt and the successful retry. The player loses the first fight, trains through Dispatch and returns to the same opponent. [First fight](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=343s) · [Retry](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=462s). [Preparation](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=452s) |
| 6 | White round creature, yellow bird, red spiny beast, all level 10 | 1,300 | Orange and white round creatures, blue penguin and yellow bird precede the red boss. [Preparation and fight](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=527s) |
| 7 | Yellow bird level 10, white round creature level 10, orange owl level 20 | 1,450 | A blue penguin opens and the orange owl closes the fight. [Preparation](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=608s) · [Boss](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=635s) |

The original packs offer these visual matches. `M001.jet` contains the yellow bird (`M003`), `M002.jet` the white and orange round creatures (`M004/M006`), `M004.jet` the orange owl (`M012`), and `M007.jet` the blue and red spiny creatures (`M019/M020`). The blue penguin occurs as `M001` in `M001.jet` and `M022` in `M008.jet`. Internal server IDs, exact wave boundaries, per-hit timing and the complete enemy stat table remain open. [Original animation inventory](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/resources/reference/monster-art-namespaces.json)

## Repeat income and cost

Twenty guided dispatches to cleared Area 4 paid **1,098 Rupees**, averaging **54.9 per run**. The tutorial waived both Fuel and Skip All. Individual payouts and ordinary manual replay income are unknown. At Wolf’s Mouth Area 57, a later screen quotes **120 Fuel and 48 minutes for 20 runs** and ends before settlement. [Area 4 receipt](https://www.youtube.com/watch?v=gMKUEl3xf-k&t=434s) · [Area 57 quote](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-68.tsv#L22)

[Campaign stage IDs](stage-identifiers.json) · [Detailed observations](../gameplay/balance-observations.json) · [Campaign research](../../findings/campaign/)
