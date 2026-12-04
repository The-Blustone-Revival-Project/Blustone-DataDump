"""Build ordinary primary skills, four-star bonuses and starting chances from shipped skill text."""
import argparse
import json
import re
from two_star_effects import FIELDS, HERE, TEXT, encounter, rules as followups

EXISTING_FOURTH = set("""
001 003 004 005 008 009 010 012 013 016 017 018 019 021 023 024 028 032 034 036
038 039 040 041 042 043 046 051 052 054 056 057 060 064 068 070 078 080 082 085
""".split())
EXISTING_PRIMARY = set("""
001 002 003 004 005 006 008 009 010 011 012 013 014 016 017 018 019 021 023 024 028 032
034 036 038 039 040 041 042 043 046 047 049 051 052 054 056 057 060 064 068 070 072
078 080 082 085
""".split())

# Identical ordinary clauses use the established two-star mechanism. Independent
# numeric choices follow below. The first vector supplies the text display serial.
rules = {text: (label, [vector], 0) for text,(label,vector) in followups.items()}


def add(key, name, *vectors, display=0):
    rules[TEXT[key]["EN"]] = (name, vectors, display)


hit = encounter(31,4,0,base_number=-650,up_number=-10)
# Apply short-lived encounter debuffs before resolving the hit. The original
# target-16 counter and block-damage field can affect simultaneous effects too.
break_immunity = encounter(11,4,2)
break_reduction = encounter(11,4,1)
add("004_1|4|1","Bonus Strike",hit)
add("007|4|1","Piercing Strike",break_immunity,hit,display=1)
add("010_1|4|1","Piercing Group Strike",encounter(11,4,2,target_type=5),
    encounter(31,4,0,target_type=5,base_number=-500,up_number=-8),display=1)
add("055|4|1","Break Guard",break_immunity,break_reduction,hit,display=2)
add("037|4|1","Armor-Piercing Strike",break_immunity,encounter(134,4,0),hit,display=2)
# The two DEF getter calls select the same recipient. ARM integer DEF/DEF
# produces one when nonzero. Even after suppressing block damage the native
# getter clamps reduction at 10%. Calibrate the neutral-element HP delta.
add("067|4|1","Fixed Strike",break_immunity,break_reduction,
    encounter(11,4,0,base_number=round(-2000 * 100 / .9, 2)),display=2)
add("048|4|2","Turn Attack Against Its Owner",
    encounter(31,4,0,refer_target_type=2,base_number=-400,up_number=-6))
add("077|4|2","Suppress Damage Reduction",break_reduction)
add("005_1|4|1","Self Recovery",encounter(26,4,1,base_number=10,up_number=.15))
add("076|4|3","Self Recovery Over Time",encounter(77,4,0,base_number=3,up_number=.05))
add("065|4|1","Team Heal",encounter(18,1,0,target_type=3,base_number=55,up_number=.8))
add("076|4|1","Cleanse Self",encounter(7,2,2,target_type=2))
add("073|4|2","Cleanse Team",encounter(7,2,2,target_type=3))
add("073|4|3","Dispel Enemy Team",encounter(14,2,1,target_type=5))
add("019_1|4|2","Drain Two Rage",encounter(16,4,2,base_number=-2))
add("053|4|2","Self Stun",encounter(134,2,0,target_type=2,duration=1000))
add("021_1|4|2","Stun",encounter(134,2,0,duration=1500))
add("088|4|3","Suppress Enemy Immunity",encounter(11,4,2,duration=4000))
add("056_1|4|2","Weaken Critical Chance",encounter(8,4,0,target_stat=6,base_number=-15,up_number=-.2))
for index, label in enumerate(["Team Attack","Team Critical Chance","Team Critical Damage"]):
    add("069|4|"+str(index+1),label,encounter(19,4,index))

# Positive and negative stat modifiers that remain until removed.
for key, name, source, stat, base, growth, target in [
    ("005_1|4|2","Lasting Attack",(39,2,0),14,12,.2,2),
    ("005_1|4|3","Lasting Defense",(39,2,0),4,12,.2,2),
    ("009_1|4|3","Lasting Armor Penetration",(39,2,0),8,8,.1,2),
    ("075|4|2","Lasting Speed",(8,2,0),5,12,.2,2),
    ("010_1|4|2","Weaken Group Attack",(8,4,0),14,-10,-.15,5),
    ("010_1|4|3","Weaken Group Defense",(8,4,0),4,-10,-.15,5),
]:
    add(key,name,encounter(*source,target_type=target,target_stat=stat,base_number=base,
                           up_number=growth,duration=999000))

# Type 1 applies once and skips buff/debuff admission and unapplication. Model
# the ordinary non-dispellable adjustments per successful four-star trigger.
for key, label, target, stat, base, growth in [
    ("079|4|2","Increase Attack",2,14,4,.05),
    ("079|4|3","Increase Speed",2,5,4,.05),
    ("079|4|4","Reduce Own Damage Reduction",2,10,-2,-.03),
    ("020_1|4|2","Reduce Enemy Damage Reduction",1,10,-4,-.05),
]:
    add(key,label,encounter(39,2,0,effect_type=1,target_type=target,target_stat=stat,
                            base_number=base,up_number=growth,duration=0))

LIMITS = {
    TEXT["037|4|1"]["EN"]: "Temporary Defense reduction has a native floor. Full Defense bypass is unresolved.",
    TEXT["021_1|4|2"]["EN"]: "The normal stun is implemented. Half duration against an immune target is unresolved.",
    TEXT["067|4|1"]["EN"]: "2000 HP in neutral-element arithmetic. Elemental advantage and disadvantage still modify the hit.",
}


# Primary effects use stronger direct hits and heals than the incidental bonuses.
# Retain the ordinary target, reference stat, duration and number of pulses.
primary_rules = rules.copy()


def primary(key, label, *vectors, display=0):
    primary_rules[TEXT[key]["EN"]] = (label, vectors, display)


active_hit = encounter(31,4,0,base_number=-1500,up_number=-20)
primary("005_1|1|1","Frontline Strike",active_hit)
primary("007|1|1","Piercing Strike",break_immunity,active_hit,display=1)
primary("056_1|1|1","Break Guard",break_immunity,break_reduction,active_hit,display=2)
primary("092|1|1","Armor-Piercing Strike",break_immunity,encounter(134,4,0),active_hit,display=2)
primary("004_1|1|1","Frontline Heal",encounter(18,1,0,base_number=120,up_number=1.6))
primary("030|1|1","Frontline Recovery",encounter(19,2,0,base_number=22,up_number=.3,duration=4100))
primary("015|1|1","Bleeding",encounter(1,2,0,base_number=-320,up_number=-5,duration=4100))
primary("037|1|1","Piercing Bleed",encounter(11,4,2,duration=4100),
        encounter(1,2,0,base_number=-320,up_number=-5,duration=4100),display=1)
primary("067|1|1","Group Bleeding",encounter(1,2,0,target_type=5,base_number=-240,up_number=-4,duration=4100))
primary("056_1|1|2","Weaken Elemental Resistance",encounter(22,4,1,up_number=-.25))
primary("071|1|2","Force Retreat",encounter(38,1,1))
# These four identities have named, same-Hunter examples for the hit itself.
# Sienna and Metis retain their ordinary Rage charge. Anemone's unrelated
# encounter stun and role remain outside the ordinary card.
primary_overrides = {
    "007|1|1": ("Piercing Strike",[break_immunity,encounter(90,1,0,up_number=-20)],1),
    "020|1|1": ("Piercing Strike",[encounter(141,1,1),encounter(141,1,0,up_number=-20)],1),
    "059|1|1": ("Piercing Strike",[encounter(33,1,1),encounter(33,1,0,up_number=-20)],1),
    "071|1|1": ("Frontline Strike",[encounter(38,1,0,up_number=-20)],0),
}


def build(rank):
    catalogue = json.loads((HERE / "hunter-catalogue.json").read_bytes())["cards"]
    existing = EXISTING_PRIMARY if rank == 1 else EXISTING_FOURTH
    lookup = primary_rules if rank == 1 else rules
    chances, cards, limits = {}, {}, {}
    for ref in sorted(catalogue):
        source = TEXT[ref + "|4|0"]["EN"]
        match = re.fullmatch(r"This effect has a (30|40|50)% chance to activate when using a skill\.",source)
        if not match:
            raise ValueError("Unknown ordinary trigger: " + ref)
        chances[ref] = int(match[1])
        if ref in existing:
            continue
        prefix = f"{ref}|{rank}|"
        clauses = [(k,v) for k,v in TEXT.items() if k.startswith(prefix) and k != prefix+"0"]
        reserved = {int(v["SUB_SERIAL"]) for _,v in clauses}
        display_serials = {int(v["SUB_SERIAL"]) for _,v in clauses if "[" in v["EN"]}
        used, labels, effects = set(), [], []
        for key, text in clauses:
            en = text["EN"]
            label, vectors, display = primary_overrides[key] if key in primary_overrides else lookup[en]
            labels.append(label)
            if en in LIMITS:
                limits[key] = LIMITS[en]
            for i, vector in enumerate(vectors):
                serial = int(text["SUB_SERIAL"])
                if i != display or serial in used or ("[" not in en and serial in display_serials):
                    if i == display and "[" in en:
                        raise ValueError("Conflicting display serial: " + key)
                    serial = next(n for n in range(64) if n not in reserved and n not in used)
                used.add(serial)
                effects.append([serial,*vector])
        assert effects, ref
        cards[ref] = {"name":" / ".join(labels[:2]),"effects":effects}
    table = {"fields": FIELDS, "existingEncounterRefs": sorted(existing), "partialClauses": limits, "cards": cards}
    if rank == 4:
        table["startingChance"] = chances
    return table


def publish(rank, filename, write):
    table = build(rank)
    cards = table.pop("cards")
    lines = [json.dumps(k) + ": " + json.dumps(v,ensure_ascii=False,separators=(",",":")) for k,v in cards.items()]
    content = json.dumps(table, ensure_ascii=False, indent=2)[:-2] + ',\n  "cards": {\n    ' + ',\n    '.join(lines) + '\n  }\n}\n'
    path = HERE / filename
    if write:
        path.write_text(content)
    elif content != path.read_text():
        raise SystemExit("Run build-active-skills.py --write")
    print(len(cards), "reconstructed slots in",filename)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    write = parser.parse_args().write
    publish(1,"primary-skills.json",write)
    publish(4,"fourth-skills.json",write)
