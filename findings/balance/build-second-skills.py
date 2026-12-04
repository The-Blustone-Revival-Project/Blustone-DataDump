"""Build the ordinary two-star follow-ups from sourced effect rules."""
import argparse
import json
from two_star_effects import BLOCK, FIELDS, HERE, REMOVE, TEXT, rules

EXISTING = set("""
001 003 004 005 006 008 009 010 011 012 013 016 017 018 019 021 023 024 028 032 034
036 038 039 040 041 042 043 046 049 052 054 056 057 060 064 068 070 072 080 085
""".split())


def build():
    catalogue = json.loads((HERE / "hunter-catalogue.json").read_bytes())["cards"]
    cards = {}
    for ref in sorted(catalogue.keys() - EXISTING):
        clauses = [(k, v) for k,v in TEXT.items() if k.startswith(ref + "|2|")]
        assert clauses
        timed_block = any(v["EN"] == TEXT[BLOCK]["EN"] for _,v in clauses)
        # Give the text's numeric/duration placeholders their exact client serial.
        reserved = {int(v["SUB_SERIAL"]) for _,v in clauses if "[" in v["EN"]}
        literal_serials = {int(v["SUB_SERIAL"]) for _,v in clauses}
        used, labels, effects = set(), [], []
        for key, clause in clauses:
            en = clause["EN"]
            if timed_block and en == TEXT[REMOVE]["EN"]:
                continue
            label, vector = rules[en]
            serial = int(clause["SUB_SERIAL"])
            if serial in used or (serial in reserved and "[" not in en):
                if "[" in en:
                    raise ValueError("Incompatible display serial: " + key)
                serial = next(n for n in range(64) if n not in literal_serials and n not in used)
            used.add(serial)
            labels.append(label)
            effects.append([serial, *vector])
        assert effects
        cards[ref] = {"name": " / ".join(labels[:2]), "effects": effects}
    return {"fields": FIELDS, "existingEncounterRefs": sorted(EXISTING),
            "cards": cards}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    table = build()
    cards = table.pop("cards")
    lines = [json.dumps(k) + ": " + json.dumps(v, ensure_ascii=False, separators=(",", ":")) for k,v in cards.items()]
    content = json.dumps(table, ensure_ascii=False, indent=2)[:-2] + ',\n  "cards": {\n    ' + ',\n    '.join(lines) + '\n  }\n}\n'
    path = HERE / "second-skills.json"
    if parser.parse_args().write:
        path.write_text(content)
    elif content != path.read_text():
        raise SystemExit("Run build-second-skills.py --write")
    print(len(cards), "ordinary two-star follow-ups")
