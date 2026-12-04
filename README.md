# Blustone DataDump

Game data recovered from Blustone and Blustone 2. Start with the measurements for the system you are working on.

[Playable Blustone 2 balance tables](findings/balance/README.md) cover individual Hunter growth, market stock, chapter rewards, upgrades, cosmetics and side income. Historical observations and revival estimates are labeled separately.

| Game area | What you can use |
| --- | --- |
| [Hunters](datasets/hunters/README.md) | Level-one stat panels, starter HP through level 26, promotion, skills and equipment. |
| [Expeditions](datasets/campaign/README.md) | The first seven Midgard Snowfields clears paid **378 Rupees**. Twenty guided repeats of Area 4 paid **1,098**. Includes Fuel, entry levels and timestamped footage. |
| [Markets and currencies](datasets/economy/README.md) | **58 historical offers** with lot size, total price, currency and era. Includes shop refresh evidence. |
| [Episodes and combat](datasets/episodes/README.md) | Story graph, rewards and timed combat examples. The Episode 15 fight used **27 combat seconds** across roughly **72 seconds of footage**. |
| [Monsters](datasets/monsters/README.md) · [Equipment](datasets/equipment/README.md) · [Other systems](datasets/systems/README.md) | Actor identities, gear and jewel readings, Arena, Guild, Fishing and Training. |

**Working with the data?** The [JSON index](catalog/README.md) lists the machine-readable files and their units. Download a [dated release](https://github.com/The-Blustone-Revival-Project/Blustone-DataDump/releases) for a fixed snapshot with checksums. The [Server](https://github.com/The-Blustone-Revival-Project/Blustone-Server) contains the playable balance rules.

## Evidence and reproduction

Every historical price belongs to its pictured lot and currency. A Hunter panel records the displayed stats at the observed level and equipment state. The 2019 archive has 62 numeric profiles with unknown level and gear. [Evidence definitions](docs/EVIDENCE.md) · [Research by system](findings/README.md) · [Source inventory](sources/README.md)

```sh
python tools/normalize/build-datasets.py
python tools/normalize/validate-datasets.py
```

[Release procedure](docs/RELEASING.md) · [Migration records](manifests/README.md) · [License for authored project material](LICENSE). Original game assets and third-party sources retain their respective rights. Private captures and saves stay in local storage.
