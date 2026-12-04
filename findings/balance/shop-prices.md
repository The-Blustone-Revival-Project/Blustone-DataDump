# Blustone 2 shop economy

The revival catalogue combines dated Blustone 2 observations with explicitly modeled prices and limits. It uses April–May 2019 for the Fight Chips and Mirage shops and June 2021 for the Rupee Shop. An offer marked **observed** carries the displayed price and lot from the named source. A **projected** offer adapts a different era, shop, or incomplete quote. A **modeled** offer supplies a missing value. All reset and stock limits below are modeled. Offer prices are totals for a single lot. VisualShower dates the Korean Blustone 2 launch to November 21, 2018 and its Japanese launch notice to December 3. [58-offer ledger](../../datasets/economy/market-quotes.json) · [Original client help](../gameplay/original-help-excerpts-2026-11-23.json) · [Server market audit](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/market-price-evidence-2026-11-23.md) · [Korean publisher release](https://m.inven.co.kr/webzine/wznews.php?idx=210886&site=mobilegame) · [Japanese publisher release](https://www.4gamer.net/games/442/G044285/20181203042/)

[Executable-plan inputs for the three least documented shelves](estimated-offers-and-rewards.json) give the lot, tender, fee, counter and reset for all 22 offers. Keys group local products; an inventory wire ID requires its own binding.

## Market stock and refresh

| Shop | Currency | Stock and boundary | Manda refresh |
| --- | --- | --- | --- |
| Rupee | Rupees | Page A at 00:00 UTC, B at 12:00 UTC | 5 Manda, shared cap of one paid Market refresh per UTC day across Rupee and Fight Chips |
| Fight Chips | Fight Chips | Page A at 00:00 UTC, B at 12:00 UTC | Same shared cap and price |
| Manda | Free or paid Manda unless the offer specifies Free Manda | Fixed list with per-offer counters | None |
| Mirage | Mirage Fragments, EM02 | Fixed core, rotating trace and material slots at 00:00 UTC. Even UTC days use A, odd UTC days B | None |
| Secret | Lottery Mouse Coins, LCOIN | Fixed catalogue, zero refresh deadline | None |
| Medal | HMEDAL | Fixed catalogue with weekly counters, Monday 00:00 UTC | None |

Each active rotating offer supplies one lot per stock issuance and up to two lots of the same SKU per UTC day across all issuances. A paid refresh opens the opposite page for the remainder of the current slot. It does not move the next automatic boundary or clear purchase counts. Force-expiry and restart preserve purchased serials. Reopen and polling return the same purse, balance and stock until an authorized purchase, reset, or boundary changes them. The April 2019 Mirage countdown is consistent with the proposed day window because the screenshot has over seven hours remaining. The original help establishes timed stock and optional Manda refresh for Rupee and Fight Chips, and the May 2019 Fight Chips screenshot shows 03:19:16 remaining. [April Mirage screenshot](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-08.tsv#L24) · [May Fight Chips screenshot](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-61.tsv#L21)

Publish each SKU only after its owned reward path, art and item reference are valid. Preserve one canonical owned stack per fungible item, distinct Hunter instances for cards, and native quantity or balance fields for each payment path. The existing optional Chip shop rotates a single trace lot every 24 hours and changes Akasha's lot from 4/300 to 5/375 in Blustone 2 mode. It requires persistence and the Mowgli exchange flag. Expanding it requires a stock snapshot and settlement shared by boot, timer refresh, paid refresh and purchase. Key purchases by account, shop, issuance and offer serial. Reject stale quotes and duplicate rotating offers, and persist debit, item or card, serial consumption and counters in one transaction. Keep the same receipt for replay of a settled purchase where the request identifies it uniquely. [Existing Chip shop](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/src/fight-chip-market.ts) · [Native stock and receipt paths](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/arena-atomic-transitions-2026-10-16.md#market-refresh-and-paid-reset-receipts)

## Rupee Shop

| Page | Offer | Rupees | Basis |
| --- | --- | ---: | --- |
| Both | Metron Fragment ×60 | 2,000 | Observed 2021 |
| Both | Rusty Metal Piece, Broken Shell, Cold Flamestone and Withered Herb ×10 each | 1,000 each | Four observed 2021 lots |
| A | Helium Capsule ×6 | 10,000 | Observed 2021, with native item ID AIRSHIP_TICKET |
| A | Trace Magnifier ×5 | 5,000 | Observed 2021. The native purchase control separately joins STP1. Revival redemption gives one chosen recruitable Hunter trace per magnifier |
| A | ★1 Trainer ×1 | 9,000 | Observed 2021 price. Quantity one is modeled. The original catalogue labels Hunter 901 as the product |
| A | Recruitment Request ×1 | 12,000 | Modeled. The 2021 offer was marked purchased and its price hidden. Route it to the single owned GC2 coupon only after that item and redemption policy are available |
| B | Fuel ×60 | 5,000 | Projected from the 2018 rotating Rupee offer. Shares the standalone Fuel cap and Rupee price |
| B | Challenge Invitation ×2 | 5,000 | Projected from the 2018 rotating Rupee offer. Shares the standalone Challenge Invitation cap and Rupee price |
| B | Evaluation Request ×3 | 6,000 | Projected 2018 lot. Keep its own draw identity |
| B | My Trace ×3 | 1,500 | Projected from the June 2019 separate popup. The revival exchanges 10 owned My Traces for Beckhen or a one-star Captain. The historical popup describes a chicken and leaves its identity unknown. |

The 2018 cards also quote 10 Metron Fragments for 3,000 Rupees, five Rusty Metal Pieces for 1,000 and one Special Request for 60,000. Preserve those in a historical preset. The 2021 regular stock uses the much cheaper fragment lot. At 55 Rupees per early repeat, 37 victories buy the 2,000-Rupee lot and 182 buy six capsules. Those ratios show why later expedition income and routine earned rewards matter. The Korean preregistration gift was five basic requests, one advanced request, 300 Fuel, 10,000 Rupees and 100 Veteran Points. It belongs to that launch event schedule. [2018 and 2021 quotes](../../datasets/economy/market-quotes.json) · [Item and Search purchase bindings](../economy/search-capsule-purchase-contract.md) · [901 Trainer catalogue](../../datasets/hunters/catalogue/901.md) · [Snowfields income](../../datasets/campaign/README.md#repeat-income-and-cost) · [VisualShower preregistration release](https://m.inven.co.kr/webzine/wznews.php?idx=210228&p=3&searchwhere=writer&site=mobilegame&svalue=%EC%9D%B4%EB%91%90%ED%98%84)

## Fight Chips Shop

| Page | Offer | Fight Chips | Basis |
| --- | --- | ---: | --- |
| A | Lantern, Akasha, Octavia and Therapy traces ×5 each | 375 each | Observed March 2019 |
| B | Beckhen, Natalia and Juno traces ×5 each | 375 each | Observed May 2019 |
| B | Mowgli and Riko traces ×5 each | 150 each | Modeled sequel lots. September 2017 quotes 2/75 each |
| B | Metron Crystal ×1 | 1,000 | Projected 2017–18 Fight Club Shop offer |

At 25 Chips per competitive victory, six wins buy a modeled 150-Chip lot, 15 buy an observed 375-Chip lot and 40 buy the Crystal. An 80-trace recruit at 375 per five needs 16 lots, 6,000 Chips or 240 victories before separate league or ranked payouts. The 2019 result screenshots show the original awarded ten Chips in specific fights. The 2017 account observed Lantern 2/150 and Akasha 4/300, which share the later 75-per-trace rate. In May 2018 Scar, Gerard and Acerola cost 75 for five while Karl Steiner, Octavia and Heidi cost 375 for five. That variation supports keeping SKU-specific values. Current trace code's small Library denominators are navigation fallbacks. Assign proven exchange thresholds only where a named reference can be joined, and use the explicit modeled thresholds from the economy ledger elsewhere. [Historical Market quotes](../../datasets/economy/market-quotes.json) · [Native results and amount anchors](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/arena-atomic-transitions-2026-10-16.md#historical-preparation-screens) · [Trace threshold projection](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/src/hunter-traces.ts)

## Mirage Shop

| Page | Offer | Mirage Fragments | Basis |
| --- | --- | ---: | --- |
| Both | Special Request ×1 | 3,000 | Observed April 2019. Publish after exact coupon route and allocation policy are defined |
| Both | Metron Crystal ×1 | 500 | Observed April 2019 |
| Both | Nene and Dumble traces ×3 each | 150 each | Observed April 2019 |
| A | Harley traces ×3 | 300 | Observed April 2019 |
| A | Unusual Metal Piece, Invincible Shell, Scorching Flamestone and Fruit-Bearing Herb ×10 each | 500 each | Four observed April 2019 lots |
| B | Papillon traces ×3 | 300 | Modeled alternate Hunter |
| B | Flammable Material, Coolant and Lightning Box ×2 each | 500 each | Observed undated Mirage lots, separated from the dated catalogue |

The model pays 75 Fragments per first cleared floor each day, up to four floors and 300 per day. Two floors pay for a Nene or Dumble lot, four for Harley, seven for a 500-price lot and 40 for the Special Request. E12 declares an additional one-time 2,000 Fragments when its earned reward is supported. The upgrade-material names remain separate from unresolved CERUM reward IDs. [Historical lot ledger](../../datasets/economy/market-quotes.json) · [Episode declarations](../../datasets/economy/episode-rewards.json) · [Mirage materials and item joins](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/episode-reward-item-join-boundary-2026-10-23.md)

## Manda Shop

| Offer | Manda | Model limit |
| --- | ---: | --- |
| Helium Capsule ×6 | 12 | 1/day |
| Trace Magnifier ×5 | 6 | 1/day |
| ★1 Trainer ×1 | 10 | 1/day |
| Metron Crystal ×1 | 20 | 2/week |
| Each of Rusty Metal Piece, Broken Shell, Cold Flamestone and Withered Herb ×30 | 4 each | 1/week per material |
| ★4 Transcendence Ticket ×1 | 300 Free Manda | 1/month, UTC calendar |

All Manda Shop prices above are modeled. At the 2021 standalone exchange rate of 1,000 Rupees per Manda, the parallel capsule, magnifier, Trainer and material lots carry an expected convenience premium. Treat the 6-capsule, 5-magnifier and one-star Trainer Rupee and Manda listings as shared lots. Allow two combined per UTC day, at most one via Manda and at most one per rotating issuance. The Medal weekly allotment and the fixed Secret catalogue have their own counters. Products sold under those programs keep their own limits even when another currency buys the same inventory item. The shared Fuel and Invitation caps across Market and standalone refill are specified below. Currency prices for the large material bundles do not add a new Rupee conversion. The period community report about the ★4 ticket supports an explicitly free-only purchase, with the value 300 authored here. Paid/free splitting on general purchases spends free first and subtracts one total price. An offer can require Free Manda or paid Manda only by explicit product rule. The April 2019 Light Green and Dark Green Bundle screens have visible contents but stop before the payment controls. The 2018 98-Manda price for 120 Sharp Metal Pieces was a once-only Hot Deal. Keep these as separate evidence records. [Bundle images](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-61.tsv#L3-L5) · [Hot Deal](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-14.tsv#L36) · [Free Manda ticket observation](../hunters/base-stats-visual-hunt/ECONOMY-LEDGER-2026-10-09.md#24--free-manda-is-a-harder-constraint-than-the-replica-models)

A base week of 165 modeled Free Manda can fund five 30-Manda single recruits and leave 15, or accumulate a 300-Manda bundle in two full weeks with 30 remaining. Two one-lot resource purchases at 5 Manda per day leave 95 after a week. Such a mix makes the 300-cost Free Manda ticket, recruiter bundle and optional spending actual alternatives.

## Secret and Medal shops

| Shop | Offer | Price | Basis and limit |
| --- | --- | ---: | --- |
| Secret | ★3 Trainer ×1 | 4 Coins | Observed 4/16 cohort and independently supported by two Trainers for eight Coins. Stock is coin-limited |
| Secret | ★4 Trainer ×1 | 16 Coins | Observed 4/16 cohort. Stock is coin-limited |
| Secret | Twins Lily & Lyla traces ×5 | 10 Coins | Modeled lot and price. The observed 160-trace threshold totals 320 Coins. Stock is coin-limited |
| Secret | Metron Crystal ×1 | 5 Coins | Observed undated. Stock is coin-limited |
| Secret | Burning Heart, Frozen Heart and Sparkling Heart ×1 each | 8 Coins each | Observed products and quantities, modeled price. Stock is coin-limited |
| Secret | ★3 Selection Request ×1 (GC9) | 108 Coins | Observed undated. One per UTC month |
| Secret | ★4 Request ×1 (GC11) | 298 Coins | Observed undated. One per UTC month |
| Medal | Metron Crystal ×1, Helium Capsule ×6, ★3 Trainer ×1, ★3 Selection Request ×1 | 20, 30, 60, 240 Medals respectively | All modeled; 2/week for the first two, 1/week for Trainer, 1/month for selection |

The August 2019 Secret Shop reports describe permanent stock and repeat sales while funded. Tests should preserve that behavior for the coin-limited rows. The native client skips the hot sold-out setter for this shop. Repeatable offers reuse the same request shape, so a paid purchase retry is ambiguous. Qualify an account-specific order serial and server-driven list sync before enabling automatic retries. Add the two modeled coupon caps once the UI reflects purchase availability. Preserve the undated 3/12 Trainer quote as an alternate observation, and keep the earlier 5-Coin Elite and 20-Coin Special Request offers distinct from final-client coupon IDs. The eight-Coin release example for a naturally three-star Hunter pays for two three-star Trainers or one Crystal with three Coins left. The Twins would require the equivalent of 40 such releases on the modeled terms, before any other sources. E13 separately declares 20 Coins. Trainers bought in the Secret Shop are excluded from Coin-producing release in the proposed loop, since a bought 4-Coin Trainer paying eight Coins would duplicate purchasing power. For the active Medal Shop, the authored Guild co-op award pays 30 HMEDAL once per UTC week. It settles on the donor’s third successful Fuel support for a different request owner in the same Guild. One co-op award buys six capsules or a Crystal with ten Medals left. The separate proposed Guild War schedule pays ten Medals for the first eligible win per day and 30 for weekly participation, up to 100 per week, once real season ownership and battle finalization exist. [Trainer price evidence](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/episode-reward-item-join-boundary-2026-10-23.md#three-star-trainer-identity-offer-art-and-historical-prices) · [Permanent-stock evidence](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/episode-reward-item-join-boundary-2026-10-23.md#august-2019-secret-shop-stock-was-reported-as-permanent) · [Selections and Crystal](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/episode-reward-item-join-boundary-2026-10-23.md#secret-shop-selection-and-four-star-request-quotes) · [Native shop type mapping](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/episode-reward-item-join-boundary-2026-10-23.md#wire-shop-types-and-reset-price-records)

## Standalone refills and coupons

| Offer | Payment per lot | Modeled cap |
| --- | --- | --- |
| Fuel ×60 | 5,000 Rupees, 5 Manda or one Fuel Coupon | 3 lots/day, shared with Rupee Market Fuel |
| Challenge Invitation ×2 | 5,000 Rupees, 5 Manda or one Invitation Coupon | 3 lots/day, shared with Rupee Market Invitations |
| Rupees ×5,000 | 5 Manda or one Rupee Coupon | 5 lots/day across both payment types |
| Dorm capacity +3 | Tiers from capacity 100 to 157. At tier index n from 0 to 19, pay 50,000 + 10,000n Rupees or 3 + floor(n/3) Manda | 20 lifetime upgrades, ends at 160 |

The first two base quotes are documented 2018 projections. Preserve the competing undated Invitation quotes of 10,000 Rupees and either 5 or 12 Manda, and the community account of Fuel escalating to 8,000 Rupees after the third purchase. The 2021 Rupee quote is documented at 5 Manda and the July 2017 quote at 10. Observed Veteran tiers alter displayed caps, and jackpot screenshots show multipliers including 1,600%. The modeled rows use a neutral Veteran purchase modifier, one lot per charge, a multiplier of 1 and zero jackpot rolls. The dorm's observed 51→54 cost 12,800 Rupees or 3 Manda and 60→63 cost 50,000 or 3. The first local tier begins at the existing 100 slots. Well-funded accounts may overflow Fuel and BP from purchases or earned settlement while natural regeneration stops at the current cap. [Resource quote ledger](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/resources/reference/resource-shop-screen-quotes.json) · [Rupee quote ledger](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/resources/reference/rupee-shop-screen-quotes.json) · [Dorm quote ledger](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/resources/reference/dorm-expansion-screen-quotes.json) · [Historical Fuel escalation lead](../hunters/base-stats-visual-hunt/cost-ledger-2026-10-09.md#12-ap-fuel--the-best-evidenced-contradiction-in-the-project)

Use an owned matching coupon instance, exactly one unit per refill or pack. Give one Fuel Coupon on the modeled fourth eligible weekly login, one Invitation Coupon from the first completed weekly Fight Club objective, and one Rupee Coupon on the first cleared region's 10-star chest as its coupon component. These are specific proposed sources to reconcile with the final reward ledger, and each source claim is idempotent. Resource coupons have zero sell and exchange value. Ordinary items displayed as RP1, FMD1 or FC1 should use their respective wallet settlement where authorized by the actual acquisition path. A coupon purchase's owned instance and counter are independent of the wallet debit path. Model a Veteran Point Gift Certificate as +20 Veteran EXP to one eligible other player, one owned certificate per gift, with one certificate from the weekly social objective. The native GC6 recipient path supports a configured amount separately from the observed +20 daily-login callback. [Native Fuel purchase counters](../economy/shop-fuel-price-and-inventory.md) · [Login bonus Veteran receipt](../economy/login-bonus-veteran-receipt.md) · [Configured GC6 gift](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/src/veteran-gift.ts)

## Recruitment, boutiques and other shops

| Mode | Revival terms | Evidence or implementation boundary |
| --- | --- | --- |
| Standard Lottery Mouse | 30 Manda for one, 300 for 11. Bundle final draw is at least ★3. The guided 30 Free Manda grant and first Scar draw settle together once | Prices and valid counts are native constants. One September 2019 video shows the tutorial 30-Manda draw yielding Scar. Standard draw pool and weights are modeled elsewhere |
| Owned recruitment coupons | GC2 buys one ordinary draw, GC8 one ★3 draw, GC10 one 11-draw bundle, GC11 one ★4 draw, GC9 one chosen eligible ★3, GC12 one chosen eligible ★4. Each consumes one matching owned coupon at 0 Manda | Distinct controls and wire routes. Only publish after each coupon distribution and metadata is qualified. Keep GC3 and GC4 out of store offers while their final-client authority remains open |
| Search | Per Hunter, ★1 costs 2 capsules with 5 base plays/day, ★2 costs 8 with 4, ★3 costs 15 with 3, and ★4 costs 25 with 2. Model one extra play for 10 Manda per Hunter per day. One global 30-Manda reset per day restores a single Hunter's exhausted base bucket. Neither purchase replenishes owned capsules | Community-era table gives 2/8/15 capsules and 5/4/2 plays by grade ★1/2/3. Shipped guide artwork independently shows Lantern at 15 capsules and 3 plays. The proposed ★3 denominator follows that example, and all ★4 terms are modeled. Three Market lots fund one Lantern attempt, underlining the role of free earned capsules such as E05's declared 20 |
| Boutique | Standard direct purchase of 85 Boutique Tickets, event edition 120. Model single draw at 30 Manda and 11 at 300, with 2 Boutique Tickets per 11-draw and 10 per owned duplicate. Keep tickets out of the static Secret Shop | April 2019 Christmas Octavia shows 85 beside an icon transcribed as soulstone. The Boutique Ticket currency and that icon still need an exact join. The client help supplies ticket patterns. Current skin price and ownership support require separate work |
| Jewel Mine | One free draw per day (rank 1-4). Premium rank 3-5 Jewels cost 25 Manda singly or 250 for eleven with a guaranteed rank 4 or better. Ten paid entries per day | The June 19, 2021 screen records the prices, ranges and bundle guarantee. Individual odds and the daily purchase limit are revival terms. [Archive entry 3386](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-68.tsv) |
| Fishing | Ten High-quality Bait for 6 Manda, cap 3 lots/day. Basic Bait ×10 for 500 Rupees, cap 3 lots/day. Modeled ordinary fish sell at 20/40/80 Rupees for bronze/silver/gold; uncommon at 50/100/200 and rare at 100/200/400 | 2018 bait quote and native LU003 are established. Proposed fish values replace the practice-only 10/20/30 table when real catalogue, lure and economy are qualified. Bound the starter basic-bait pool so its expected proceeds stay below 50 Rupees per cast, including misses |
| Mirage services | Three free attempts per modeled day, zero paid extra runs, first aid at 10, 20 and 30 Manda for the first, second and third one-Hunter uses of a run | The original first-aid screen and reset path have no recovered prices. Keep configured run purchases and per-floor settlement distinct |
| Rival refresh | Model one free refresh per day, then 500 Rupees up to five paid refreshes/day. Each refresh issues a fresh eligible opponent list | Native gold quote path is established, while the dated screens show no price. Current local preview uses 100 gold with the paid route refused |
| Expedition Skip All | Model 300 seconds per Manda quote denominator and max 20 runs. Preserve the one-time free guided batch | Use native floor(remaining/300 + 1) preview conversion with an eligible ongoing job. A 48-minute twenty-run quote costs 10 Manda initially |
| Guild services | Guild creation 50,000 Rupees, rename 50 Manda, country 25 Manda, donation 1,000–100,000 Rupees in 1,000-Rupee steps, with Contribution equal to amount / 10 and a daily 100,000-Rupee cap | Native creation checks Rupees, while name/country check total Manda. Donation step size and conversion follow the existing local planner and native slider preview. Creation, rename, country and cumulative daily donation values are modeled |

[Standard recruitment native constants](../economy/recruitment-price-currency.md) · [Coupon controls and earned-selector evidence](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/episode-reward-item-join-boundary-2026-10-23.md) · [Search guide artwork](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/search-original-help-art-2026-11-19.md) · [Community Search table adjudication](../hunters/base-stats-visual-hunt/trace-cost-adjudication-2026-10-08.md) · [Outfit quote](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-08.tsv#L26) · [Boutique, mine and historical quote context](../hunters/base-stats-visual-hunt/cost-ledger-2026-10-09.md) · [Bait shop](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/src/fishing-bait-shop.ts) · [Mirage first aid evidence](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/docs/mirage-first-aid-image-evidence-2026-10-17.md) · [Guild currency gates](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/src/guild-prices.ts) · [Guild donation planner](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/src/guild-local-donate.ts) · [Native Skip All quote](https://github.com/The-Blustone-Revival-Project/Blustone-Server/blob/main/src/expedition-skip-quote.ts)

## Historical cash offers and earned equivalents

The Server uses earned currencies and leaves checkout disabled. Historical cash offers measure the scale of the original storefront. The 80,000-Rupee package corresponds to 16 standalone 5,000-Rupee exchanges. At five Manda per lot that takes 80 earned Manda, or four calendar days under the modeled five-lot cap. This is a gameplay comparison in Rupees, independent of the yen price. The 550 and 990 package labels are reported as displayed because the receipts and paid/free split are unavailable.

| Record | Amount | Price | Context |
| --- | --- | ---: | --- |
| 2019 Japan Rupee Package | 80,000 Rupees | ¥980 | Display showed “Purchasable 2/2” and fleur icon 1,100 without a label or renewal period |
| 2018 Daily Manda Packages | Displayed 550 and 990 | 4.79 and 8.49 | Screenshot amounts only. Contents, billing currency details, exact delivery and schedule require product evidence |
| Undated Manda card | 50 Manda and separate +550 label, first-purchase bonus shows 8,000 with coin icon | $4.49 as displayed | Preserve the separate counters. The crop lacks enough context to derive the baseline paid/free split |
| Dated promotion records | 10% extra purchased currency in May 2019. October 2018 walnut event offers at 95 or 125 walnuts | Promo-only | Schedule separately from the standard catalogue. Event reward odds and unrelated checkout amounts remain open |

[Japanese Rupee package](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-63.tsv#L3) · [2018 Manda package](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-49.tsv#L34) · [Undated Manda card](../hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-72.tsv#L38) · [VisualShower May 2019 promotion](https://www.inven.co.kr/webzine/news/?iskin=sc&news=219676&premonth=16) · [VisualShower October 2018 event archive](https://web.archive.org/web/20181025015633/http://bs.visualshower.com:80/?mid=event_en&document_srl=1003633&l=en)

## Settlement checks

- Exercise all six Market currency paths separately, including ordinary items versus wallet receipt fields. Trace or coupon item purchases must produce actual redeemable owned inventory. Buying AP, BP or Rupees uses the standalone response schema with scalars or balance pairs where the native consumer expects them.
- Test a fully sold page at natural expiry, a paid reset before expiry, a retry of a committed offer, an expired serial with the same price, duplicate SKU across two payment channels, and concurrent purchases for the last stock. Status, stock and purse must agree after restart.
- Test that converting 5 Manda into 5,000 Rupees and completing ten extra six-Fuel runs cannot earn enough Rupees to repeat the purchase from those wins. Exclude one-time quest, chest and progression grants from that loop.
- Test Secret Shop trainers, progression catalysts, trace inventory and currency coupons for release/sale loops. Restrict the value of unit sellbacks below acquisition value and keep award-only currencies out of ordinary wallet or material conversion.
- Qualify each unavailable catalogue SKU through native preview, funded purchase or earned grant, restart and intended consumption on an isolated account. Markets and services not yet supported retain explicit refusal even when this document assigns a proposed price.
