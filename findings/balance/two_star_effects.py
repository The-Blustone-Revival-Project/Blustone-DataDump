"""Reconstruct ordinary two-star follow-ups from ordinary text and original encounter effects."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = HERE.parents[1] / "sources/client-tables/reference"


def load_source(name, digest):
    data = (SOURCES / (name + ".json")).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Source changed: " + name)
    return json.loads(data)


TEXT = load_source("SKILL_REF", "50ad32940affdd74f070a59ebc0a99727fa1c35a386f1526ce17c3a9291ebf70")
ACTORS = load_source("EPISODE_STAT_ACTORS", "f3b8cb90372c89490467e75ed0564bfc3f8a4d094370264caa2c821b0eb13b56")
FIELDS = ["serial", "effect_type", "target_type", "target_stat", "refer_target_type",
          "refer_target_stat", "base_number", "up_number", "duration", "interval"]
rules = {}


def encounter(actor, slot, index, **changes):
    """Return the original raw effect with explicit ordinary balance substitutions."""
    row = next(s for s in ACTORS[actor]["skill"] if s["type"] == slot)["effect"][index]
    values = dict(row, up_number=0)
    values.update(changes)
    return [values[field] for field in FIELDS[1:]]


def select(key, label, actor, slot, index, **changes):
    text = TEXT[key]["EN"]
    assert text not in rules
    rules[text] = (label, encounter(actor, slot, index, **changes))


# Damage and recovery. The ordinary four-second bleed display formula counts
# five applications. Keep the original periodic input for the native parser.
select("002|2|0","Bleeding",1,2,0,base_number=-250,up_number=-4,duration=4100)
select("077|2|0","Group Bleeding",1,2,0,target_type=5,base_number=-180,up_number=-3,duration=4100)
select("075|2|0","Lasting Bleeding",2,4,0,base_number=-160,up_number=-2)
select("075|2|1","Suppress Regeneration",2,4,1)
select("090|2|2","Weaken Elemental Resistance",2,1,1)
select("011_1|2|0","Follow-up Strike",31,4,0,base_number=-400,up_number=-8)
select("004_1|2|0","Frontline Recovery",19,2,0,base_number=15,up_number=.25,duration=4100)
select("069|2|0","Team Recovery",23,4,0,up_number=.1,duration=4100)
select("084|2|0","Frontline Heal",18,1,0,base_number=70,up_number=1)
select("044|2|0","Self Heal",18,1,0,target_type=2,base_number=70,up_number=1)

# Stats with fixed durations use the same native additive or multiplicative
# selector as the original family. The percentages and growth are revival choices.
select("014|2|0","Weaken Defense",8,4,0,up_number=-.3)
select("015|2|0","Weaken Attack",23,2,0,base_number=-20,up_number=-.3)
select("077|2|1","Weaken Group Defense",8,4,0,target_type=5,base_number=-12,up_number=-.2)
select("029|2|1","Weaken Speed",8,4,0,target_stat=5,base_number=-18,up_number=-.25)
select("037|2|0","Weaken Block",3,4,1,base_number=-18,up_number=-.25)
select("082|2|0","Weaken Damage Reduction",135,2,1,base_number=-12,up_number=-.2)
select("009_1|2|0","Raise Block",31,2,0,base_number=20,up_number=.3)
select("009_1|2|1","Raise Speed",8,2,0,up_number=.3)
select("011_1|2|1","Raise Attack",39,2,0,target_stat=14,base_number=20,up_number=.3)
select("017_1|2|0","Raise Critical Chance",89,4,0,base_number=15,up_number=.2)
select("027|2|0","Raise Damage Reduction",39,2,0,target_stat=10,base_number=12,up_number=.2)
select("076|2|0","Raise Defense",39,2,0,base_number=20,up_number=.3)
select("076|2|1","Raise Critical Damage",142,4,0,base_number=.3,up_number=.005)
select("053|2|0","Self Slow",8,2,0,effect_type=4,base_number=-20,up_number=.3)
select("026|2|0","Frontline Critical Chance",18,2,0,base_number=15,up_number=.2)
select("022|2|0","Frontline Defense",39,2,0,target_type=4,base_number=20,up_number=.3)
select("051|2|0","Frontline Speed",8,2,0,target_type=4,base_number=18,up_number=.25)
select("055|2|0","Frontline Attack",14,2,0,base_number=20,up_number=.3)
select("089|2|1","Frontline Block",30,2,0,base_number=18,up_number=.25,duration=4000)

# The original encounter uses 999000 ms for removable long-lived effects.
for example, label, target_stat in [
    ("062|2|0","Lasting Block Reduction",9), ("062|2|1","Lasting Damage Reduction Penalty",10),
    ("063|2|0","Lasting Attack Reduction",14), ("063|2|1","Lasting Defense Reduction",4),
    ("083|2|1","Lasting Speed Reduction",5)
]:
    select(example,label,8,4,0,target_stat=target_stat,base_number=-10,up_number=-.15,duration=999000)
select("065|2|0","Lasting Frontline Block",30,2,0,up_number=.2)
select("078|2|0","Lasting Frontline Critical Chance",18,2,0,base_number=10,up_number=.15,duration=999000)

# An immediate cleanse and a temporary lock use the same native stat, with
# different durations. The timed lock also removes active beneficial effects.
REMOVE, BLOCK = "055|2|1", "055|2|2"
select(REMOVE,"Remove Beneficial Effects",14,2,1)
select(BLOCK,"Remove and Block Beneficial Effects",135,2,0)
select("050|2|1","Cleanse Frontline",7,2,2)
select("004_1|2|1","Frontline Debuff Immunity",15,2,1)
select("071|2|0","Debuff Immunity",15,2,1,target_type=2)
select("005_1|2|0","Stun",134,2,0,duration=1500)
select("067|2|0","Group Stun",134,2,0,target_type=5,duration=1000)
select("056_1|2|0","Prevent Swap",2,4,3)
select("096|2|0","Prevent Attack",134,2,0,target_stat=21,duration=2500)
select("010_1|2|0","Immunity",134,2,0,effect_type=3,target_type=2,target_stat=16,duration=2000)
select("073|2|0","Frontline Immunity",134,2,0,effect_type=3,target_type=4,target_stat=16,duration=2000)
select("005_1|2|1","Drain Rage",16,4,2)
select("074|2|1","Gain Rage",16,4,1)
select("087|2|1","Gain Team Rage",16,4,1)

# Stat 24 subtracts seconds from the additive counterattack cooldown.
select("081|2|2","Quicken Counterattack",39,2,0,target_stat=24,base_number=75,duration=4000)

