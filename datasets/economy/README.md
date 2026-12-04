# Markets and currencies

[Shipped Blustone 2 balance tables](../../findings/balance/README.md) covers playable prices, Hunter growth, icons, upgrades and earning rates.

The [58-offer price ledger](market-quotes.json) records filename date, era, shop, item, lot size, total price and currency. Each quote has the original screenshot hash and transcription line.

| Era and date | Shop | Lot | Total price |
| --- | --- | --- | --- |
| Blustone 1, September 2017 | Fight Club | 4 Akasha traces | 300 Fight Chips |
| Blustone 1, August 2018 | Rupee | 10 Metron Fragments | 3,000 Rupees |
| Blustone 2, March 2019 | Fight Chips | 5 Akasha traces | 375 Fight Chips |
| Blustone 2, May 2019 | Fight Chips | 5 Beckhen, Natalia or Juno traces | 375 Fight Chips per lot |
| Blustone 2, June 2021 | Rupee | 60 Metron Fragments | 2,000 Rupees |
| Blustone 2, June 2021 | Rupee | 6 Helium Capsules | 10,000 Rupees |

The 1.4.4.1 and 2.8.0.1 clients describe timed stock rotation and Manda refresh for the Rupee and Fight Chips shops. The interval, refresh fee, ordinary Manda Shop prices and Blustone 2 Mowgli/Riko offers remain open. [Client help](../../findings/gameplay/original-help-excerpts-2026-11-23.json)

## Jewel sets

The June 19, 2021 Mine screen lists a free rank 1-4 Jewel, premium rank 3-5 Jewels at 25 Manda each, and eleven for 250 with a guaranteed rank 4 or better. The revival checks room for all eleven before charging ten paid entries. Its free rank odds are 70/25/4/1 percent. The premium odds before the guarantee are 80/18/2 percent. [June 2021 screen transcription, entry 3386](../../findings/hunters/base-stats-visual-hunt/manual-scrapes-2026-10-14/batch-68.tsv)

| Matching pieces on one Hunter | Blustone 2 bonus per complete set |
| --- | --- |
| Two | Maximum HP +6%, Attack +6%, Defense +6%, critical chance +6%, or block chance +5% |
| Four | Critical damage +60%, block damage reduction +10%, elemental enhancement +35, elemental resistance +35, attack speed +1.72, HP regeneration +30, or penetration +16 |

Each family grants its own effect. Four HP Jewels grant two six-percent bonuses. The final English and Korean help agree on these amounts. The older client lists five percent for the HP, Attack and Defense sets. Final Simplified Chinese retains older wording. The revival draws uniformly from twelve families. Its individual rolls, rank growth and assignment of 75 original sprites to 180 definitions are reconstruction choices. [Set and roll data](../../findings/balance/jewel-mine.json) · [Original client text by version and language](../../findings/hunters/base-stats-visual-hunt/jewel-help-locales-2026-10-05.md)

## Hunter Search

The original Blustone 2 guide describes four increasingly difficult battles, one box for each completed wave and a partial payout on defeat. The June 14, 2019 Lily & Lyla result shows four red pom-poms at one each, followed by the same icon at 142/160 traces. An undated Mary result shows three piles of ten blue fragments and a single ribbon, followed by the ribbon at 7/160. All three images match shipped sprites, including Mary’s ribbon in `C066_Q.jet`. Each screenshot records one outcome. Neither gives a probability. [Original guide text](../../findings/hunters/base-stats-visual-hunt/help-2_8-sweep-2026-10-05.md#contents12_2--4-consecutive-battles) · [Screenshots and quantities](../../findings/gameplay/hunter-search-results.json) · [Item artwork](../../findings/balance/icon-assignments.md#hunter-equipment-and-trace-coverage)

| Search target | Capsules | Full-clear boxes in the revival |
| --- | ---: | --- |
| One-star | 2 | Fragment, trace, fragment, trace |
| Two-star | 8 | Trace, trace, fragment, trace |
| Three-star | 15 | One trace per wave |
| Four-star | 25 | Three single traces and two traces in the last box |
| Lily & Lyla | 25 | One trace per wave |
| Mary | 25 | Standard four-star payout on the first entry. On the next completed entry that day the first three waves give ten fragments each and the fourth gives one trace. |

After a manual full clear, instant Dispatch costs the same capsules, uses one play and delivers the same four wave boxes. The selected expedition party must reach 150% of stage Strength. The tier thresholds of 2,175, 3,000, 7,500 and 34,500 use the original client multiplier with the revival’s stage values. Each accepted batch step pays for one run.

At two full wins per day a player starting at zero can collect 160 Lily & Lyla traces in 20 days, or 160 Mary traces in 27. These rates assume enough capsules and no paid retries. The lower-tier fragment payouts, Mary’s alternating schedule and enemy HP and Attack are revival balance choices. The guided Sylvester encounter has its own settlement. [Installed Search balance](../../findings/balance/economy-model.json)

[Expedition income](../campaign/README.md) · [Episode reward IDs](episode-rewards.json) · [Purchases, recruitment and currency research](../../findings/economy/)
