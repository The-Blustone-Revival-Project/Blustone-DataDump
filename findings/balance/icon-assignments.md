# Original icon assets and revival display assignments

The [icon lookup](icon-assignments.json) records exact resource keys from 156
imported original JET packs. It covers all 98 ordinary base Hunter art
namespaces, 50 lettered costume prefixes, 23 item or currency display IDs,
and 75 Gem rank sprites. It also supplies local fallback art for all 75
awakened skill slots and for the ten Episode IDs with unresolved original
art. Ten of the 20 distinct item IDs in the
[chapter reward table](../../datasets/economy/episode-rewards.json) have
supported display assignments. A display assignment can use original
artwork with a reconstructed wire binding. Historical item and skill wire
rows remain a separate source of evidence.

## How to read the lookup

An animation tuple is `[AT, S2, I2]` and a sprite tuple is `[S2, I2]`.
`AT` is the animation entry, `S2` is the sprite and `I2` is its image
dependency. Each listed animation resolves to one frame and one image in
its owner pack. Each listed sprite resolves to one image in its owner
pack. The catalog stores byte counts and SHA-256 hashes for all 156 owners.
Keep IDs as strings, including leading zeros.

| Consumer | Wire value or native lookup | Example |
| --- | --- | --- |
| Ordinary Hunter picker | Native appends `_TH` to the Hunter art prefix and loads the AT | `C023` → `C023_TH` → `C023_THN` → `1B4CP8F` |
| Ordinary skill detail | `skill[].icon_id` is the AT passed to `CSRUIImageNode::LoadAnim` | `C049_SI1` → `C049_SI01` → `2S8NUR` |
| Item tile, inventory or reward | `item[].thumbnail_id` is the S2 passed to `CSRUIImageNode::LoadSprite` | `IT_CO` → `10LFVEV` |
| Hunter equipment tile | `SRGetResEquip` appends `_WEP`, `_AMOR`, or `_ACCRY` to the selected art prefix | `C001_WEP` → `1F38LB7` |

The native evidence is in the [starter skill lookup audit](../hunters/starter-skill-resource-bindings.md),
[Search capsule item lookup audit](../economy/search-capsule-thumbnail-binding.md),
and the Server's `docs/hunter-equipment-reference-audit-2026-10-11.md`.
Item rank supplies a separate background sprite. The item thumbnail
field accepts an S2 key, so use `C914_THN` for the local chest preview.
The prior `C914_TH` AT preview hit a resource-release assertion.
The S2 subsequently rendered in the chest receipt. Inventory rendering
remained unverified for that preview. See the Server's
`docs/campaign-origin-fix-2026-10-11.md`.

## Hunter, equipment and trace coverage

- All 98 base Hunter packs (`C001_Q.jet` through `C098_Q.jet`) contain
  the ordinary thumbnail AT and all five skill AT chains, for 490 skill
  icons. They contain all three equipment S2 chains, for 294 equipment
  icons. The lookup is indexed by ordinary Hunter ID. Each pack is
  `C{id}_Q.jet`. Applying these exact slot keys to an existing neutral or
  locked skill is a local display assignment and preserves its effects,
  target rank, names and cooldown.
- The optional secondary portrait AT exists for 96 base Hunters. Themis
  `092` and Bella (Summer) `093` have secondary portrait S2 keys
  `C092_STHN` and `C093_STHN`, but their Q packs omit the corresponding
  `_STH` AT wrappers. An animation consumer can use the same Hunter's
  ordinary `_TH`; a sprite consumer can use the existing `_STHN` where
  that presentation is appropriate. In the lookup the secondary AT
  tuple is null for those two Hunters.
- All 50 lettered prefixes in `costumeArtPrefixes` have both portrait
  animations. Only 38 have their own five skill animations and 40 have
  their own equipment sprites. Costume keys are indexed by art prefix.
  When an already-bound costume has no variant skill or equipment art,
  the verified ordinary art of that Hunter is a display fallback. The
  original art selection for the 15 awakened reference IDs in
  [the identity dataset](../../datasets/hunters/identities.json) is
  unresolved. Suffix `_1` is a reference ID convention and does not
  establish any specific lettered resource prefix. The eight
  noncard identity records are outside the ordinary Hunter mapping.
- Original `UI_ITEM_CHA.jet` supplies `IT_CHA_001` through `IT_CHA_065`
  and `IT_CHA_901`. The latter resource has no ordinary Hunter join.
  Individual Hunter Q packs supply 33 further original sprites for IDs 066–098. Each row names its owner in `tracePack`. Mary’s Q pack contains the ribbon in her Search result. Valentine Genovia’s Q pack spells its sprite `IT_CHA_C086` and binds it to texture `HYP4YW`. Dedicated trace artwork now covers all 98 base identities and every one of the 77 searchable Hunters. The Market uses the portrait animation for its acquisition-source control. Resolve
  the Hunter through the existing trace item's `effect` on a
  `use_type: 3` row. Original trace inventory IDs and original
  `thumbnail_id` bindings remain unrecovered.
  [Native trace join](../hunters/hunter-trace-item-binding.md)
- The installed manifest serves 777 original packages, including all 98 base Hunter Q packs, `UI_ITEM_CHA.jet`, `GEM.jet` and `C914.jet`. In inventory the Server uses dedicated trace sprites when supplied, then falls back to the Hunter portrait. Acquisition-source thumbnails use the native animation key.


## Item, currency and chapter reward display

The item lookup distinguishes original UI controls, verified local
bindings and display candidates. A `native_recruitment_control` or
currency-control row records a positive control-to-sprite join. It does
not describe a historical GetItem response, recruitment pool, item effect
or settlement policy. A `local_name_based_candidate` row records a
plausible sprite for the already-authored local Rupee coupon based on
its role and asset family. The candidate remains unqualified in the client.

| Existing ID or group | S2 key | Basis |
| --- | --- | --- |
| RP1 | `IT_CO` | Original gold control, local reward-item binding |
| FMD1 | `IT_FMD_S` or `IT_FMD` | Original free-Manda art. Canonical preview uses the small variant; Snowfields and Arena preview use the full-size variant |
| VIP1 | `ICON_VE` | Original Veteran footer glyph and current local reference. Original full-size reward art is unresolved |
| FC1 | `IT_BT` | Original Fight Chip counter family and existing full-size local reference |
| EM02, LCOIN | `UI_ITM_95`, `IT_RC_S` | Original Mirage and Lottery Mouse Coin controls respectively |
| AIRSHIP_TICKET | `IT_TK_SE` | Original Search ticket family. Native header and inventory consumer join the ID to the small family member; the full-size sprite is a local choice |
| GC2, GC7, GC8 | `IT_HQ_S`, `IT_2HQ_S`, `IT_3HQ_S` | Distinct native recruitment controls |
| GC9, GC10, GC11, GC12 | `IT_3SE_S`, `IT_10FREE_S`, `IT_4HQ_S`, `IT_4SE_S` | Distinct native selection or recruitment controls |
| 914 | `C914_THN` | Native local Snowfield chest receipt replay, independent of its historical payout ID |
| LU003 | `BAIT02_L` | Native shore inventory uses `BAIT02_S` for the same bait; original large sprite is the local shop binding |
| LOCAL_PRACTICE_FISH | `FS001`, `FS001_V` | Authored practice fish uses original fish art. `_V` is a separate presentation sprite |
| local_ap, local_bp | `IT_ST`, `IT_LT` | Existing local references use native Fuel and Letter resources. `IT_TK_ST` and `IT_TK_LT` are ticket-family candidates for the corresponding local coupon rows |
| local_rupee_pack, local_rupee_coupon | `IT_CO`, `IT_TK_CO` | Existing pack binding and local coupon candidate respectively |

See the [gold display](../economy/gold-display-reference.md),
[Veteran receipt](../economy/veteran-reward-thumbnail-contract.md),
[Search capsule](../economy/search-capsule-thumbnail-binding.md),
[Fuel](../economy/shop-fuel-contract.md), [Letters](../economy/shop-bp-contract.md)
and [coupon control](../economy/gc2-coupon-contract-audit.md) evidence.
Further control joins and the local fishing configurations are in the Server's
`docs/episode-reward-item-join-boundary-2026-10-23.md`,
`docs/fishing-reference-2026-10-11.md`,
`docs/fishing-bait-purchase-native-2026-10-16.md` and
`scripts/resources/verify-fishing-art.mjs`.

The ten unresolved chapter item assignments are GC3, GC4, OV1,
CERUM01–03, and SK13/SK23/SK33/SK43. GC3 and GC4 have no exact
thumbnail join. Native sort order identifies the three CERUM IDs
without identifying their corresponding element or artwork. The four
SK IDs have no exact join to named skill materials. OV1 has no recovered
join to Metron Crystal. Original art for Metron Crystal, the three
elemental hearts and the three-star Transcendence Ticket is indexed
under their observed display names, separately from the inventory ID
lookup. A missing join stays null in `episodeItemArt`. The separate local
choice fills the tile while preserving the exact ID or independently
verified label.

The scope also leaves GC6 (Veteran Ticket), SU1 and SU2 (Advancement
Tickets), LU001 (the other native bait ID) and the local Dorm Expansion
item without verified thumbnail bindings. The named Veteran footer
glyph represents Veteran EXP and does not identify GC6. The
Advancement popup backgrounds `PACKPOP_02` and `PACKPOP_04` are separate
from the SU1/SU2 inventory thumbnail. Arbitrary imported fish, material
or gift definitions keep their explicitly sourced thumbnail fields.
An unbound imported ID can use the same neutral local tile. A
specific original item binding still needs evidence for that ID.

Gem artwork is indexed by the original S2 key
`G_{target}_{artOrdinal}_R{rank}` with targets 1–3, art ordinals
001–005 and ranks 1–5. This gives 75 verified S2-to-I2 chains in
`GEM.jet`. Gem gameplay references, pools and owned rolls are separate.
The Server's `resources/reference/gem-materials.json` also lists
the ancillary Gem UI packages.

## Local presentation choices

`localPresentation` contains the authored display choices. The original
binding tables still distinguish unknowns from established evidence.
Use an available exact assignment first. Use these choices when that
assignment is missing or its owner pack is unavailable. The wire ID,
existing name, rarity, item kind, description and settlement remain
under their existing owners.

### Awakened skills and unresolved rewards

The lookup explicitly identifies the ordinary base Hunter for each of
the 15 awakened references and supplies five same-Hunter AT tuples
for each, one per numeric skill type. A verified awakened-specific
binding takes priority. In the absence of one, the base icon depicts
the slot without implying the awakened skill has the same effect.
The installed manifest serves the required base Q owners for all 75 fallback slots, including Hunters 026, 034, 038 and 086.

Use original `UI_ITEM.jet` S2 `IT_RANBOX` → I2 `ESWOMS` for all ten
opaque chapter items. The decoded image is a closed chest with a
question mark. It stays the same across the ten items, so it neither
implies a type of coupon or material nor teaches a false color-to-ID
convention. Keep GC3, GC4, OV1, CERUM01–03 and SK13/SK23/SK33/SK43
as their own identities. The same neutral tile can fill existing GC6,
SU1/SU2 and Dorm Expansion references until dedicated art is known,
and can represent the 914 receipt when its owner pack is unavailable.
For LU001, the local choice is `BAIT01_L`, an original worm sprite
from the average-bait art family. The exact LU001 assignment remains
unresolved.

### Economy category tiles

Use the listed S2 for an item, category or badge as indicated. The
skill-material and toolbox choices are visually grounded local
assignments. A material category key is never a chapter reward ID.

| Category or local fixture | S2 | Owner and use |
| --- | --- | --- |
| Fuel, Challenge Invitation | `IT_ST`, `IT_LT` | `UI_ITEM.jet`. Original fuel can and letter controls |
| Metron Fragment | `UI_ITM_8` | `UI_TUTO.jet`, texture `FCCO3G`. June 2021 named Market tile. Small version `UI_ITM_8XS` in `PK_RENEW.jet`. |
| Metron Crystal | `UI_ITM_41` | `UI_ITEM.jet`. Historical visual match to the named crystal |
| Trainer | `C903_THN` | `C010_Q.jet`. Original silhouette for the generic category; use `C903_TH` for an AT consumer |
| Basic, rare metal | `UI_ITM_51`, `UI_ITM_53` | `UI_ITEM.jet`. Brown metal and iridescent metal |
| Basic, rare shell | `UI_ITM_61`, `UI_ITM_63` | `UI_ITEM.jet`. Pale shell and purple-gold shell |
| Basic, rare flamestone | `UI_ITM_71`, `UI_ITM_73` | `UI_ITEM.jet`. Dark veined stone and luminous crystal |
| Basic, rare herb | `UI_ITM_81`, `UI_ITM_83` | `UI_ITEM.jet`. Wilted herb and fruiting herb |
| Toolbox, Advanced Toolbox | `UI_ITM_97`, `UI_ITM_96` | `UI_ITEM.jet`. Blue toolbox and gold toolbox |
| Guild Medal | `GD_MEDAL` | `GUILD.jet`. Original Guild medal glyph |
| Fish | `FS001` | `FISH_LIST.jet`. Original fish art reused on the existing local practice fish |
| Outfits | `C004A_THN` | `C004A_Q.jet`. Verified example outfit thumbnail; `C004A_TH` is the AT for an animation consumer |
| Event, generic event gift | `SH_EV_IC`, `EV35` | `UI_SHOP.jet` contains the Event badge and `UI_ITEM.jet` contains the wrapped gift |
| Jewel Mine, jewel ticket | `EV28`, `IT_GEM` | `UI_ITEM.jet`. Jewel in ore and jewel ticket artwork |

For a known owned outfit with a verified art prefix, use that
outfit's own portrait tuple. The outfit category example grants no
skin and describes no historical boutique inventory. The event badge
serves the category UI. The wrapped gift can fill a generic event
reward tile independently of an event's own reward art.

The original Trainer silhouettes for grades one and three live in
`C010_Q.jet` and the grade-two original lives in `C902.jet`. The installed manifest includes `C902.jet`.
The one-star Market tile retains its original silhouette. The owned one-star Trainer uses the red-capped grade-two portrait because both partners in the recorded Gym visit show that art. This assignment applies to every owned one-star Trainer. [Gym footage and reconstruction](../../datasets/campaign/README.md#first-gym-visit)

The fourth-grade exact portrait remains unresolved. The local
rank-four tile uses the generic silhouette with the grade-four label
and rank treatment supplied by the existing display context.

## Verification

Used the Server's `scripts/resources/jet-index.py` and
`resources/manifests/imported-files.json` on the sibling Server
workspace with CPU affinity 0–7. Checked the byte count, SHA-256, exact
EOF, unique entry keys and typed dependency links for each owner in
the lookup. `UI_ITEM.jet` has 391 entries, including 194 supported
one-image sprites. `UI_ITEM_CHA.jet` has 133 entries and 67
one-image sprites. The identity comparison uses the published DataDump
Hunter identities and skill references (113 playable IDs, 565 unique
ID/type pairs across 1,070 symbolic records). It matches all 490
ordinary base ID/type pairs to exact icon artwork. The remaining 75
pairs are the 15 awakened variants. Reward coverage is counted by
distinct `ref_id` across the 18 original chapter reward records. The local proposals were verified against their original
pack dependencies, and representative economy art was decoded for
visual review. There was no new device rendering check.
