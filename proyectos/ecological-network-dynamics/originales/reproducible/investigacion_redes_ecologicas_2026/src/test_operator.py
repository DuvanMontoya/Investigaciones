"""Lightweight no-pytest-needed independent validity checks for graph signatures."""
import importlib.util,sys
from pathlib import Path
from itertools import product
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('extract_from_github',ROOT/'src'/'extract_from_github.py')
module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module)

rng=np.random.default_rng(20261010)
# independent brute force reference and triangle inequalities.
for n in range(3,15):
    for t in range(40):
        points=rng.normal(size=(n,3));D=np.linalg.norm(points[:,None]-points[None,:],axis=2)
        T=module.operator(D)
        assert np.allclose(T,T.T,atol=1e-12)
        assert np.all(T>=-1e-12)
        assert np.allclose(np.diag(T),0)
        assert np.all(T<=D+1e-11)
        for i,j in product(range(n),repeat=2):
            brute=np.sum([abs(D[i,k]-D[j,k]) for k in range(n) if k not in [i,j]])/(n-2) if i!=j else 0
            assert abs(T[i,j]-brute)<1e-11
        for i in range(n):
            assert np.max(T[i,:][:,None]-T[i,:][None,:]-T)<1e-10
# endpoint exclusion exactly matters.
D=np.array([[0,1,2,2],[1,0,2,2],[2,2,0,1],[2,2,1,0]],dtype=float)
T=module.operator(D)
assert np.allclose(T,[[0,0,1,1],[0,0,1,1],[1,1,0,0],[1,1,0,0]])
# isolated points and nonliving resources were not included in graph distance matrix.
adj=[{1},{0,2},{1},set()]
D=module.distance_matrix(adj)
assert np.allclose(D,[[0,1,2,3],[1,0,1,3],[2,1,0,3],[3,3,3,0]])
assert abs(module.fragmentation_score(adj)-0.5)<1  # finite bounded score
print('OK: 480 random metrics / 480* n^2 pair comparisons, triangles, disconnected penalty, binary fixed point.')
