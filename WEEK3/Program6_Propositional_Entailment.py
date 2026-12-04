# Propositional logic: KB entails query? (truth-table enumeration)
from itertools import product
# Symbols: A=It rains, B=Road is wet, C=Traffic jam, D=Late to office
symbols = ["A", "B", "C", "D"]
KB = [
    lambda m: (not m["A"]) or m["B"],      # A -> B   (if it rains, road is wet)
    lambda m: (not m["B"]) or m["C"],      # B -> C   (if road wet, traffic jam)
    lambda m: (not m["C"]) or m["D"],      # C -> D   (if traffic jam, late)
    lambda m: m["A"],                      # A        (it rains)
]
queries = {"D (Late to office)": lambda m: m["D"], "not C": lambda m: not m["C"]}
print("KB: A->B, B->C, C->D, A")
print(f"{'A':<6}{'B':<6}{'C':<6}{'D':<6}{'KB':<7}")
models = []
for vals in product([True, False], repeat=4):
    m = dict(zip(symbols, vals))
    kb = all(f(m) for f in KB)
    print(f"{str(m['A']):<6}{str(m['B']):<6}{str(m['C']):<6}{str(m['D']):<6}{str(kb):<7}")
    if kb: models.append(m)
for name, q in queries.items():
    ent = all(q(m) for m in models)
    print(f"\nModels of KB: {len(models)}. Query '{name}' true in all of them? {ent}")
    print("KB entails query" if ent else "KB does NOT entail query")
