"""Regenerate the offline core-stat candidate. Run without arguments to check it."""
import csv
import json
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TARGETS = [(182, 121, 125), (314, 209, 215), (543, 362, 372), (869, 579, 595), (1412, 941, 967)]
SHAPES = {"Offense": (104,120,95), "Defense": (108,94,115), "Bomber": (98,127,90), "Support": (100,100,100)}
FIELDS = ("hp", "atk", "def")

# (Lv1 ATK, Lv1 DEF, ATK/level, DEF/level). The footage measures displayed
# Strength, so these integer splits are revival estimates. See ordinary-stats.md.
OPENING_STRENGTH = {
    ("009", 1): (175, 188, 1, 3),
    ("009", 2): (204, 290, 3, 5),
    ("004", 1): (174, 179, 1, 1),
    ("032", 2): (283, 217, 2, 1),
}


def nearest(number):
    return int(number + F(1, 2))


def dated_shapes(archive, ref, role):
    shape = [F(x, 100) for x in SHAPES.get(role, (100,100,100))]
    source = "role" if role else "neutral"
    if ref in archive:
        shape = [max(F(4,5), min(F(27,20), F(a,b))) for a,b in zip(archive[ref], archive["008"])]
        source = "archive-ratio"
    if ref == "023":
        shape = [F(a,b) for a,b in zip((637,507,358), TARGETS[2])]
        source = "Hermes panel"
    if ref == "009":
        shape[0] = F(173,182)
    if ref == "004":
        shape[0] = F(156,182)
    if ref == "032":
        shape[0] = F(298,314)
    return shape, source


def ordinary(ref, birth, shape):
    starts = [[nearest(a*b) for a,b in zip(row,shape)] for row in TARGETS]
    rows = []
    previous = [0,0,0]
    for rank in range(birth,6):
        start = [max(raw,floor) for raw,floor in zip(starts[rank-1],previous)]
        growth = [max(1,nearest(F(x,50))) for x in start]
        if rank < 5:
            growth = [max(1,min(g,(n-s)//29)) for s,g,n in zip(start,growth,starts[rank])]
        if (ref,rank) in {("009",1),("004",1),("032",2)}:
            growth[0] = 1 if ref == "004" else 2
        if (ref, rank) in OPENING_STRENGTH:
            start[1], start[2], growth[1], growth[2] = OPENING_STRENGTH[ref, rank]
        if (ref,rank) == ("051",3):
            # The Lv30 card panel separates gear, but has no matched Lv1 control.
            # Move a quarter of the residual, with a 25% ceiling on each old cap.
            for i,target in enumerate((2879,1471,1149)):
                old = start[i]+29*growth[i]
                limit = min(old + F(target-old,4), old*F(5,4))
                growth[i] = (limit-start[i])//29
        if (ref,rank) == ("023",5):
            # Closest integer slope that fits the cap and the prior promotion.
            for i,cap in enumerate((3104,1657,1198)):
                slope = min(nearest(F(cap-start[i],29)), (cap-previous[i])//29)
                assert slope >= 1
                growth[i], start[i] = slope, cap-29*slope
        assert all(g>=1 for g in growth) and all(s>=n for s,n in zip(start,previous))
        rows.append([rank,0,*start,*growth])
        previous = [s+29*g for s,g in zip(start,growth)]
    return rows


def render():
    identities = json.loads((ROOT/"datasets/hunters/identities.json").read_text())
    with (HERE.parent/"hunters/base-stats-visual-hunt/archived-hunter-database-2019.tsv").open() as stream:
        archive = {}
        for row in csv.DictReader(stream,delimiter="\t"):
            if all(row[field].strip().replace(",","").isdigit() for field in FIELDS):
                archive[row["catalog_id"]] = [int(row[field].replace(",","")) for field in FIELDS]
    cards = {}
    for card in identities:
        if card["is_noncard"] or "_" in card["id"]:
            continue
        ref, claims = card["id"], card["claims"]
        role = claims.get("role",{}).get("value")
        birth = int(claims.get("rarity",{}).get("value") or 3)
        shape,source = dated_shapes(archive,ref,role)
        if (ref, birth) in OPENING_STRENGTH:
            source = "opening-strength-and-archive-ratio"
        cards[ref] = {"basis":source,"rows":ordinary(ref,birth,shape)}
    for card in identities:
        if card["is_noncard"] or "_" not in card["id"]:
            continue
        ref = card["id"]
        parent,variant = ref.split("_")
        assert variant == "1"
        parent_max = cards[parent]["rows"][-1]
        rows = [[5,step,*[nearest(x*(1+F(8*step,100))) for x in parent_max[2:]]] for step in (1,2,3)]
        cards[ref] = {"basis":"parent-awakening-scenario","rows":rows}
    assert len(cards) == 113
    lines = [json.dumps(k)+": "+json.dumps(v,separators=(",",":")) for k,v in sorted(cards.items())]
    return ('{\n  "status": "Blustone 2 revival balance",\n  "fields": '
            '["rank","awakening","lv1HP","lv1ATK","lv1DEF","hpPerLevel","atkPerLevel","defPerLevel"],\n'
            '  "cards": {\n    '+',\n    '.join(lines)+'\n  }\n}\n')


if __name__ == "__main__":
    path = HERE/"core-curves.json"
    content = render()
    if sys.argv[1:] == ["--write"]:
        path.write_text(content)
    elif sys.argv[1:] or content != path.read_text():
        raise SystemExit("Run build-core-curves.py --write to regenerate")
    else:
        print("Core curves match source inputs")
