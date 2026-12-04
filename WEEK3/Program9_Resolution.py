# Resolution refutation in FOL (clauses already in CNF, standardized apart)
# KB:
#  a) John likes all food.      b) Apple and vegetables are food.
#  c) Anything anyone eats and is not killed by is food.
#  d) Anil eats peanuts and is still alive.   e) Harry eats everything Anil eats.
# Query: Likes(John, Peanuts)
# Literal: (sign, pred, args) ; variables start with '?'
def is_var(t): return isinstance(t, str) and t.startswith("?")
def subst(t, s):
    if is_var(t) and t in s: return subst(s[t], s)
    if isinstance(t, tuple): return tuple(subst(a, s) for a in t)
    return t
def unify(x, y, s):
    if s is None: return None
    x, y = subst(x, s), subst(y, s)
    if x == y: return s
    if is_var(x): return {**s, x: y}
    if is_var(y): return {**s, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x)==len(y):
        for a, b in zip(x, y):
            s = unify(a, b, s)
            if s is None: return None
        return s
    return None
def lit(l):
    return ("~" if not l[0] else "") + l[1] + "(" + ",".join(map(str, l[2])) + ")"
def cstr(c): return " v ".join(lit(l) for l in c) if c else "[] (empty clause)"
KB = [
  [(False,"Food",("?x",)), (True,"Likes",("John","?x"))],        # ~Food(x) v Likes(John,x)
  [(True,"Food",("Apple",))],
  [(True,"Food",("Vegetables",))],
  [(False,"Eats",("?y","?z")), (True,"Killed",("?y",)), (True,"Food",("?z",))],
  [(True,"Eats",("Anil","Peanuts"))],
  [(False,"Killed",("Anil",))],                                    # Anil is alive
  [(False,"Eats",("Anil","?w")), (True,"Eats",("Harry","?w"))],
  [(False,"Alive",("?u",)), (False,"Killed",("?u",))],
  [(True,"Alive",("?k",)), (True,"Killed",("?k",))],
]
negated_query = [(False,"Likes",("John","Peanuts"))]
counter = [0]
def rename(c):
    counter[0] += 1; k = counter[0]
    def r(t):
        if is_var(t): return f"{t}_{k}"
        return t
    return [(s, p, tuple(r(a) for a in args)) for s, p, args in c]
def resolve(c1, c2):
    out = []
    c2 = rename(c2)
    for i, l1 in enumerate(c1):
        for j, l2 in enumerate(c2):
            if l1[0] != l2[0] and l1[1] == l2[1]:
                s = unify(l1[2], l2[2], {})
                if s is not None:
                    new = [(a, b, tuple(subst(x, s) for x in c)) for k, (a,b,c) in enumerate(c1) if k != i]
                    new += [(a, b, tuple(subst(x, s) for x in c)) for k, (a,b,c) in enumerate(c2) if k != j]
                    uniq = []
                    for l in new:
                        if l not in uniq: uniq.append(l)
                    out.append(uniq)
    return out
clauses = KB + [negated_query]
print("Clauses (KB + negated query):")
for i, c in enumerate(clauses, 1): print(f"  {i}. {cstr(c)}")
print()
# Set-of-support: always resolve starting from the negated query
step = 0; used = set()
found = False
agenda = [negated_query]
while agenda and not found and step < 30:
    cur = agenda.pop(0)
    for c in KB:
        for r in resolve(cur, c):
            key = cstr(r)
            if key in used: continue
            used.add(key); step += 1
            print(f"Step {step}: resolve [{cstr(cur)}] with [{cstr(c)}]\n         => {cstr(r)}")
            if not r:
                found = True; break
            agenda.append(r)
        if found: break
print("\nEmpty clause derived. Hence KB |= Likes(John, Peanuts): query PROVED by resolution." if found else "\nNot proved.")
