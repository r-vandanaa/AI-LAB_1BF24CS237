# Forward chaining in FOL (Horn clauses)
# KB: "The law says it is a crime for an American to sell weapons to hostile nations.
# Country Nono, an enemy of America, has some missiles, and all of its missiles were sold to it by Colonel West, who is American."
# Query: Criminal(West)
facts = {("American","West"), ("Enemy","Nono","America"), ("Owns","Nono","M1"), ("Missile","M1")}
# rules: (premises, conclusion); variables start with '?'
rules = [
  ([("American","?x"),("Weapon","?y"),("Sells","?x","?y","?z"),("Hostile","?z")], ("Criminal","?x")),
  ([("Missile","?x"),("Owns","Nono","?x")], ("Sells","West","?x","Nono")),
  ([("Missile","?x")], ("Weapon","?x")),
  ([("Enemy","?x","America")], ("Hostile","?x")),
]
def match(pat, fact, b):
    if len(pat) != len(fact): return None
    b = dict(b)
    for p, f in zip(pat, fact):
        if p.startswith("?"):
            if b.get(p, f) != f: return None
            b[p] = f
        elif p != f: return None
    return b
def solve(prem, b):
    if not prem: yield b; return
    for f in list(facts):
        nb = match(prem[0], f, b)
        if nb is not None: yield from solve(prem[1:], nb)
def inst(c, b): return tuple(b.get(t, t) for t in c)
print("Initial facts:", sorted(facts))
query = ("Criminal", "West")
step, changed = 0, True
while changed and query not in facts:
    changed = False
    for prem, concl in rules:
        for b in list(solve(prem, {})):
            new = inst(concl, b)
            if new not in facts:
                facts.add(new); step += 1; changed = True
                print(f"Step {step}: inferred {new}")
print("\nQuery", query, "proved by forward chaining:", query in facts)
