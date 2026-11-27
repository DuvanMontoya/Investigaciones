import csv
import math
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

revision = Path(__file__).resolve().parent
original = revision.parent / "principal"
tables = sorted((revision / "resultados").glob("*.csv"))
assert len(tables) == 11

def equivalent(left, right):
    if left == right:
        return True
    try:
        return math.isclose(float(left), float(right), rel_tol=5e-11, abs_tol=1e-12)
    except ValueError:
        return False

with TemporaryDirectory() as temp:
    work = Path(temp)
    for script in sorted(original.glob("auditoria_*_v5.py")):
        local = work / script.name
        shutil.copyfile(script, local)
        subprocess.run([sys.executable, "-B", str(local)], cwd=work, check=True)
    assert {p.name for p in work.glob("*.csv")} == {p.name for p in tables}
    for ref in tables:
        with ref.open(encoding="utf-8-sig", newline="") as a, (work/ref.name).open(encoding="utf-8-sig", newline="") as b:
            for row, (expected, actual) in enumerate(zip(csv.reader(a), csv.reader(b), strict=True),1):
                if len(expected) != len(actual) or not all(equivalent(x,y) for x,y in zip(expected,actual)):
                    raise AssertionError((ref.name,row,expected,actual))
print("Once tablas de valuaciones regeneradas y comparadas celda por celda.")
