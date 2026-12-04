"""Build ordinary fifth-slot effects from the shipped text, Episode examples and revival estimates."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = HERE.parents[1] / "sources/client-tables/reference"


def source(name, digest):
    data = (SOURCES / (name + ".json")).read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest, name
    return json.loads(data)


TEXT = source("SKILL_REF", "50ad32940affdd74f070a59ebc0a99727fa1c35a386f1526ce17c3a9291ebf70")
ACTORS = source("EPISODE_STAT_ACTORS", "f3b8cb90372c89490467e75ed0564bfc3f8a4d094370264caa2c821b0eb13b56")
# These cards already publish encounter vectors in the regular catalogue.
EXISTING = set("001 004 013 024 034 039 040 046 052 054 056 057 060 068 070 072 080 082 085".split())
FIELDS = ["serial", "effect_type", "target_type", "target_stat", "refer_target_type",
          "refer_target_stat", "base_number", "up_number", "duration", "interval"]
RULES = {}


def effect(target, stat, base, growth=0, *, kind=2, who=2, ref=0, duration=300, interval=0):
    return [kind, target, stat, who, ref, base, growth, duration, interval]


def original(actor, slot, index, **changes):
    record = next(s for s in ACTORS[actor]["skill"] if s["type"] == slot)["effect"][index]
    values = dict(record, up_number=0)
    values.update(changes)
    return [values[key] for key in FIELDS[1:]]


def rule(example, name, rows, display=0):
    en = TEXT[example]["EN"]
    assert en not in RULES
    RULES[en] = (name, rows, display)


# Each ordinary text controls its own scope. A positive displayed penalty still
# requires a negative native buff. Critical damage's display equation multiplies by 100.
for sample, name, target, stat, base, growth in [
    ("003|5|0","Maximum HP",2,2,4,.2), ("053|5|0","Maximum HP",2,2,4,.2),
    ("006|5|0","Critical Chance",2,6,2,.1), ("011|5|0","Block Chance",2,9,6,.3),
    ("017|5|0","Attack Speed",2,5,6,.3), ("021|5|0","Critical Damage",2,7,.2,.01),
    ("018|5|1","Attack",2,14,8,.4), ("036|5|0","Defense",2,4,8,.4),
    ("041|5|0","Damage Reduction",2,10,4,.2), ("009|5|0","Armor Penetration",2,8,4,.2),
    ("044|5|0","Elemental Enhancement",2,11,2,.1), ("029|5|1","Elemental Resistance",2,12,2,.1),
    ("035|5|0","Team Attack",3,14,4,.2), ("008|5|0","Team Defense",3,4,4,.2),
    ("013|5|0","Team Block",3,9,6,.3), ("001|5|0","Team Critical Chance",3,6,2,.1),
    ("014|5|0","Team Critical Damage",3,7,.2,.01), ("039|5|0","Team Attack Speed",3,5,3,.15),
    ("050|5|0","Team Damage Reduction",3,10,4,.2), ("064|5|0","Team Armor Penetration",3,8,4,.2),
    ("055|5|0","Team Elemental Enhancement",3,11,2,.1), ("022|5|0","Team Elemental Resistance",3,12,2,.1),
    ("007|5|0","Weaken Enemy Block",5,9,-6,-.3), ("025|5|0","Weaken Enemy Damage Reduction",5,10,-4,-.2),
    ("015|5|0","Weaken Enemy Defense",5,4,-4,-.2), ("065|5|0","Weaken Enemy Attack",5,14,-4,-.2),
    ("058|5|0","Weaken Enemy HP",5,2,-4,-.2), ("084|5|0","Weaken Enemy Resistance",5,12,-2,-.1),
    ("019|5|0","Weaken Frontline Block",1,9,-6,-.3), ("012|5|1","Weaken Frontline Critical Chance",1,6,-2,-.1),
    ("027|5|1","Weaken Frontline Critical Damage",1,7,-.2,-.01), ("028|5|1","Weaken Frontline Speed",1,5,-6,-.3),
    ("090|5|1","Weaken Frontline Damage Reduction",1,10,-4,-.2), ("096|5|2","Weaken Frontline Resistance",1,12,-2,-.1)
]:
    rule(sample, name, [effect(target, stat, base, growth)])

# RefData selector 2 uses GetAtk()/10000. Dumble reads the recipient;
# Junia reads the opposing actor. GetDef clamps its multiplier to 0.4..3.
rule("048|5|0","Turn Attack Against Defense",[effect(1,4,-5,-.1,who=2,ref=2)])
rule("076|5|0","Read Opponent's Attack",[effect(2,6,200,5,who=3,ref=2)])
# Original LEVELING chunk 9 sets the ordinary cooldown to 999 seconds.
# A modeled three-second basic counter requires subtracting 996 seconds.
# RefData is 1 for stat 24 and native applies base_number / 100.
level_bytes = (SOURCES.parent / "recovered-data/campaign-stages.raw-LEVELING-chunk9.txt").read_bytes()
assert hashlib.sha256(level_bytes).hexdigest() == "c9f9c1bbd99e76e6c486928bad4a8c4cc4a0cf98dea121efbd1eed9cb57bf010"
counter_delay = json.loads(level_bytes)["count_atk_delay"]
rule("081|5|0","Basic Counterattack",[effect(2,24,int((counter_delay - 3) * 100))])
rule("003|5|1","Reserve Recovery",[original(18,5,0,target_type=2)])
rule("004|5|0","Team Reserve Recovery",[original(18,5,0)])
rule("024|5|0","Stun Resistance",[original(31,5,1)])
rule("066|5|0","Nullify Immunity",[original(2,5,0)])
rule("077|5|1","Suppress Enemy Regeneration",[effect(5,13,-100)])
# Scope the immunity map via type-seven child keys. An empty stat-19 list
# means global immunity; it is never substituted for a keyed protection.
for sample, name, key in [
    ("005|5|0","Defense Debuff Resistance",4), ("071|5|0","Attack Debuff Resistance",14),
    ("081|5|1","Damage Reduction Debuff Resistance",10), ("075|5|1","Attack Lock Resistance",21)
]:
    rule(sample, name, [effect(2,19,1), effect(2,key,1,kind=7)])

rule("002|5|0","Periodic Immunity",[original(8,3,0),original(8,3,1)],1)
rule("062|5|1","Periodic Defense",[original(8,3,0),effect(2,4,100,kind=5,duration=1000)],1)
rule("089|5|1","Periodic Group Stun",[effect(5,17,1,interval=10000),effect(5,15,1,kind=6,duration=1000)],1)
for sample, period in [("056|5|1",500),("018|5|0",1000)]:
    rule(sample,"Periodic Cleanse",[original(135,5,0,interval=period),original(135,5,1)],1)
for sample, target in [("009_1|5|1",2),("049|5|0",3),("094|5|0",4)]:
    rule(sample,"Periodic Recovery",[original(23,5,0,target_type=target,base_number=2,up_number=.05)])
for sample, target, delta, period in [
    ("009_1|5|2",2,.2,3000),("069|5|1",2,.1,1000),("010|5|1",1,-.1,1000),
    ("010_1|5|2",1,-.15,1000),("084|5|1",1,-.1,5000),("084|5|2",2,.1,5000)
]:
    rule(sample,"Rage Recovery" if delta>0 else "Rage Drain",
         [original(19,5,1,target_type=target,base_number=delta,interval=period)])
# Use one group clock per cadence and recipient. A five-second child with a
# one-second trigger models the ordinary five-stack text. Actual tick order
# and expiration at the boundary still require a battle.
for sample, name, stat in [
    ("040|5|0","Erode Defense",4),("046|5|0","Erode Attack",14),("037|5|0","Erode Damage Reduction",10),
    ("096|5|0","Erode Block",9),("096|5|1","Erode Critical Chance",6)
]:
    rule(sample,name,[original(39,5,0),original(39,5,1,target_stat=stat,base_number=-3,up_number=-.1)],1)

# Keep Windblade's original raw periodic bleed input and adapt its 1.5 s
# cadence to the ordinary one-second description. The client owns HP/DoT
# conversion, companion creation and group processing.
rule("052|5|0","Continuous Bleeding",
     [original(134,5,0,interval=1000),original(134,5,1,base_number=-200,up_number=-5,duration=1000,interval=1000)],1)

# No unqualified team-wide stun shield, universal immunity or unconditional
# 10% stat boost substitutes for a role- or mode-conditional clause.
PENDING = {
    TEXT[k]["EN"]: reason for k,reason in [
        ("065|5|1","Protection is conditional on the attacker's role."),
        ("051|5|0","Fight Club condition is missing from ordinary aura data."),
        ("074|5|1","Guild Blitz condition is missing from ordinary aura data."),
        ("062|5|0","Critical-damage immunity admission is unresolved."),
        ("092|5|1","Critical-damage immunity removal is unresolved."),
        ("098|5|1","Tap-attack disable is distinct from the ordinary attack-lock counter.")
    ]
}


def build():
    cards = json.loads((HERE/"hunter-catalogue.json").read_bytes())["cards"]
    output = {}
    for ref in sorted(cards.keys() - EXISTING):
        entries = [(key,row) for key,row in TEXT.items() if key.startswith(ref+"|5|")]
        assert entries, ref
        used = set()
        # Give numeric and duration labels priority when literal text shares their serial.
        reserved = {int(row["SUB_SERIAL"]) for _,row in entries if "[" in row["EN"] and row["EN"] in RULES}
        def serial(preferred=None, numeric=False):
            if preferred is not None and preferred not in used and (numeric or preferred not in reserved):
                result = preferred
            else:
                result = next(i for i in range(64) if i not in used and i not in reserved)
            used.add(result)
            return result

        effects, labels, pending = [], [], []
        clock = None
        for key, row in entries:
            name = row["EN"]
            if name in PENDING:
                pending.append(key)
                continue
            label, rows, displayed = RULES[name]
            labels.append(label)
            for i, vector in enumerate(rows):
                if vector[0] == 2 and vector[2] == 17:
                    if clock is not None:
                        if vector != clock: raise ValueError("Incompatible periodic effects in " + ref)
                        continue
                    clock = vector
                display = i == displayed
                preferred = int(row["SUB_SERIAL"]) if display else None
                index = serial(preferred, display and "[" in name)
                effects.append([index,*vector])
        output[ref] = {"name":" / ".join(labels[:2]),"effects":effects}
        if pending: output[ref]["pending"] = pending
    return {"fields":FIELDS,"existingEncounterRefs":sorted(EXISTING),
            "pendingReasons":{k:PENDING[v["EN"]] for k,v in TEXT.items() if "|5|" in k and v["EN"] in PENDING},
            "cards":output}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    table = build()
    # One line per Hunter keeps this file usable as a reference beside the catalogue.
    lines = [json.dumps(k) + ": " + json.dumps(v,ensure_ascii=False,separators=(",",":")) for k,v in table["cards"].items()]
    meta = {k:v for k,v in table.items() if k!="cards"}
    content = json.dumps(meta, ensure_ascii=False, indent=2)[:-2] + ',\n  "cards": {\n    ' + ',\n    '.join(lines) + '\n  }\n}\n'
    path = HERE / "fifth-skills.json"
    if args.write: path.write_text(content)
    elif path.read_text() != content: raise SystemExit("Run build-fifth-skills.py --write")
    print(sum(bool(c["effects"]) for c in table["cards"].values()),"new fifth skills")
