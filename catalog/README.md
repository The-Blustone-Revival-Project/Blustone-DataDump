# Machine-readable data

Use character reference IDs for catalogue joins. Owned-instance IDs identify a player's individual Hunters. Stage IDs, story-node IDs and shop observation IDs belong to separate tables.

| Question | Files | How to read them |
| --- | --- | --- |
| What did the starting party earn and spend? | [Snowfields 1–7](../datasets/campaign/snowfields-gameplay.json) · [Stage identifiers](../datasets/campaign/stage-identifiers.json) | One observed first victory per area. Fuel is the entry quote. HP is full battle HP before contact. |
| What did a Hunter actually show? | [Level-one video panels](../datasets/hunters/level-one-panels.json) · [Follow-up readings](../datasets/gameplay/balance-observations.json) | Check era, Hunter, rank, level and gear. Follow-up rows also cover dispatch, combat timing and shop stock. |
| Who is this Hunter and what can they do? | [Identities](../datasets/hunters/identities.json) · [Skills](../datasets/hunters/skill-reference.json) · [Equipment](../datasets/equipment/hunter-gear-identities.json) | Core stat fields can be unknown. Skill records preserve symbolic formulas. |
| How do Hunters compare in the 2019 archive? | [Archived stat observations](../datasets/hunters/stat-observations.json) | Historical display units. Level and equipment are unknown. |
| What did an item cost? | [Market quotes](../datasets/economy/market-quotes.json) | Group by era, shop and currency. Divide the total by quantity only when the quantity is known. |
| What happens in an Episode? | [Story graph](../datasets/episodes/story-graph.json) · [Rewards](../datasets/economy/episode-rewards.json) · [Monster identities](../datasets/monsters/identities.json) | Story nodes carry original reward identifiers. Monster identities map to art packages. |

[Coverage counts](coverage.json) · [Server export manifest](../exports/server/manifest.json) · [Historical catalogue](INDEX.md)
