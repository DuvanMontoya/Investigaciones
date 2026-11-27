from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path

base = Path(__file__).resolve().parents[1]
source = next(base.rglob("oficial_retranscrito.txt"))
rows = [line.split() for line in source.read_text().splitlines()]
dates = [row[0] for row in rows]
assert len(set(dates)) == 100 and sorted(dates, reverse=True) == dates
sets = [set(map(int, row[1:6])) for row in rows]
assert all(len(s) == 5 and min(s) >= 1 and max(s) <= 43 for s in sets)
overlaps = [len(a & b) for a,b in zip(sets, sets[1:])]
assert Counter(overlaps) == {0:56,1:35,2:8}
weights = [comb(5,k)*comb(38,5-k) for k in range(6)]
counts = [1]
for _ in overlaps:
    new = [0]*(len(counts)+5)
    for j,c in enumerate(counts):
        for k,w in enumerate(weights):
            new[j+k] += c*w
    counts = new
total = sum(counts)
assert total == comb(43,5)**99
mean = Fraction(sum(j*c for j,c in enumerate(counts)),total)
assert mean == Fraction(2475,43)
distance = abs(sum(overlaps)-mean)
tail = Fraction(sum(c for j,c in enumerate(counts) if abs(j-mean)>=distance),total)
assert round(float(tail),8) == 0.33983241
print(f"99 pares, 51 coincidencias, p bilateral exacto = {float(tail):.8f}")
