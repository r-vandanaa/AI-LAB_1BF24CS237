# Unification in First Order Logic
# Terms: variables = lowercase strings starting with '?', constants = other strings,
# compound = tuples ('f', arg1, arg2,...)
def is_var(t): return isinstance(t, str) and t.startswith("?")
def occurs(v, t, s):
    t = subst(t, s)
    if v == t: return True
    return isinstance(t, tuple) and any(occurs(v, a, s) for a in t[1:])
def subst(t, s):
    if is_var(t) and t in s: return subst(s[t], s)
    if isinstance(t, tuple): return (t[0],) + tuple(subst(a, s) for a in t[1:])
    return t
def unify(x, y, s):
    if s is None: return None
    x, y = subst(x, s), subst(y, s)
    if x == y: return s
    if is_var(x): return None if occurs(x, y, s) else {**s, x: y}
    if is_var(y): return None if occurs(y, x, s) else {**s, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple) and x[0]==y[0] and len(x)==len(y):
        for a, b in zip(x[1:], y[1:]):
            s = unify(a, b, s)
            if s is None: return None
        return s
    return None
def fmt(t):
    if isinstance(t, tuple): return f"{t[0]}({', '.join(fmt(a) for a in t[1:])})"
    return t
tests = [
    (("Knows","John","?x"), ("Knows","?y","Mary")),
    (("Knows","John","?x"), ("Knows","?y",("Mother","?y"))),
    (("P","?x",("f","?y")), ("P","a",("f","b"))),
    (("P","?x","?x"), ("P","a","b")),
    (("P","?x"), ("P",("f","?x"))),
]
for a, b in tests:
    r = unify(a, b, {})
    print(f"Unify {fmt(a)} and {fmt(b)}")
    if r is None: print("  -> FAILS (no unifier)")
    else: print("  -> MGU:", {k: fmt(subst(v, r)) for k, v in r.items()})
