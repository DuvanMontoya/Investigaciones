"""Contrasta las leyes de réplica y la cota de la distancia límite con matrices completas."""
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path


def direct(matrix):
    n = len(matrix)
    result = [[F(0)]*n for _ in range(n)]
    for i, j in combinations(range(n), 2):
        result[i][j] = result[j][i] = sum(
            abs(matrix[i][k]-matrix[j][k]) for k in range(n) if k not in (i, j)
        ) / F(n-2)
    return result


def copies(a, x, c, r):
    # Los dos índices finales corresponden a P y Q.
    m = [[F(0)]*(r+2) for _ in range(r+2)]
    for i in range(r):
        m[i][r] = m[r][i] = F(x)
        m[i][r+1] = m[r+1][i] = F(a)
    m[r][r+1] = m[r+1][r] = F(c)
    return m


def check_replication():
    cases = 0
    regimes = set()
    for a in range(6):
        for x in range(a, 6):
            for c in range(x-a, min(5, x+a)+1):
                for r in range(2, 7):
                    cases += 1
                    matrix = copies(a,x,c,r)
                    invariant = x-r*a-abs(c-x)
                    regimes.add((invariant>0)-(invariant<0))
                    for step in range(3):
                        old_a,old_x,old_c = matrix[0][r+1],matrix[0][r],matrix[r][r+1]
                        matrix = direct(matrix)
                        a1,x1,c1 = matrix[0][r+1],matrix[0][r],matrix[r][r+1]
                        assert r*x1 == (r-1)*old_x+abs(old_c-old_a)
                        assert r*a1 == (r-1)*old_a+abs(old_c-old_x)
                        assert x1 >= max(a1,c1) and c1-r*a1 == invariant
                        assert all(matrix[i]==matrix[0] for i in range(1,r))
    assert regimes == {-1,0,1}
    for r in range(2,9):
        matrix=copies(1,r,r,r)
        near=[]
        for _ in range(9):
            matrix=direct(matrix)
            near.append(matrix[0][r+1])
            assert matrix[r][r+1] == r*near[-1]
        for a,b,c in zip(near,near[1:],near[2:]):
            assert r**2*c == r*(r-2)*b + 2*(r-1)*a
    print("Recurrencia crítica verificada sobre matrices completas para r de 2 a 8.")
    for r,limit in ((2,(0,3,3)),(5,(0,0,0)),(6,(F(1,6),F(1,6),0))):
        m = copies(1,5,5,r)
        for _ in range(360):
            m = direct(m)
        vals = m[0][r+1],m[0][r],m[r][r+1]
        assert all(0 <= v-l <= F(1,10**8) for v,l in zip(vals,limit))
    print(f"{cases} triángulos con multiplicidades: tres pasos expandidos por caso. "
          "Tres límites contrastados a 360 pasos.")


def energies(m):
    # El punto de índice 2 es el singleton P.
    inside = (0,1,3)
    return sum(m[i][2] for i in inside), sum(m[i][j] for i,j in combinations(inside,2))


def check_enclosure():
    raw = copies(1,5,5,2)
    matrix = [[v + (F(1,10) if i!=j else 0) for j,v in enumerate(row)]
              for i,row in enumerate(raw)]
    X,Y = energies(matrix)
    assert 6*Y < X < F(17,2)*Y and direct(raw)==direct(matrix)
    trajectory=[]
    for _ in range(22):
        trajectory.append(energies(matrix))
        assert min(matrix[2][i] for i in (0,1,3)) > max(matrix[i][j] for i,j in combinations((0,1,3),2))
        matrix=direct(matrix)
    for t in range(len(trajectory)-3):
        X,Y = trajectory[t]
        B = sum(row[1] for row in trajectory[t:t+3])
        assert trajectory[t+3][1] <= Y/2
        assert (X-2*B)/3 <= 3 <= (X-B)/3
    print("Diecinueve intervalos racionales contienen la distancia límite exacta 3.")


def check_paired_results():
    folder=Path(__file__).resolve().parents[1]/"principal"/"resultados"
    data=json.loads((folder/"benchmark.json").read_bytes())["sinteticos"]
    for name,expected in (("blobs2",(12,2,16)),("circles",(22,2,6)),("moons",(4,2,24))):
        differences=[r["O2"]-r["avg_raw"] for r in data[name]["observaciones"]]
        counts=(sum(v>1e-12 for v in differences),sum(abs(v)<=1e-12 for v in differences),
                sum(v < -1e-12 for v in differences))
        assert counts==expected
    rows=json.loads((folder/"frontera_circulos.json").read_bytes())["records"]
    selected={r["factor"]:r for r in rows if r["noise"]==.035}
    assert selected[.4]["ARI_O2"]==1 and round(selected[.46]["ARI_O2"],3)==.135
    assert selected[.46]["ARI_spectral5"]==1 and selected[.46]["repeticiones"]==20
    print("Contrastes pareados de semillas y ablación de los círculos cotejados.")


if __name__ == "__main__":
    check_replication()
    check_enclosure()
    check_paired_results()
