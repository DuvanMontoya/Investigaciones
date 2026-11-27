from fractions import Fraction as F
import json
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "cuadratura_global" / "intervalos_certificados.json"
cases = json.loads(source.read_text(encoding="utf-8"))
assert len(cases) == 7
for case in cases:
    counts = {int(x):n for x,n in case["counts"].items()}
    n = sum(counts.values())
    mean = F(sum(x*v for x,v in counts.items()),n)
    variance = sum(v*(x-mean)**2 for x,v in counts.items())/n
    delta = (variance-mean)/2
    second = sum(F(v*x*(x-1)*(2*x-1),6*n) for x,v in counts.items())
    right = F(case["right"])
    old = 2*second/delta
    upper = second/delta-1
    assert right < upper < old
    for i in range(10):
        new = second/(delta+mean**3/(3*(upper+mean)))-1
        if i == 0 and counts == {0:2,2:1}:
            assert (old,upper,new) == (6,2,F(5,4))
        assert right < new < upper
        upper = new
print("Setenta refinamientos exactos contrastados con siete certificados archivados.")
