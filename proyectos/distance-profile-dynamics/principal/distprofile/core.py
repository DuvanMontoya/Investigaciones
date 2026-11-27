"""Distance-profile dynamics. 2026 exploratory research; originality unverified.

O(D)_{ij}=mean_{k != i,j}|D_ik-D_jk|, n>=3.
For symmetric hollow D, O(D) is a pseudometric even if D violates triangle.
For pseudometric D, 0 <= O(D) <= D (entrywise).

Caution: convergence of the iterated original map can be extremely slow;
`max_steps` is never a certificate that the true limit has been reached.
"""
from __future__ import annotations
import math
import numpy as np
from scipy.spatial.distance import pdist, squareform

try:
    from numba import njit, prange
except ImportError:
    njit = None
    prange = None


def _validate(d: np.ndarray) -> np.ndarray:
    d = np.asarray(d, dtype=np.float64)
    if d.ndim != 2 or d.shape[0] != d.shape[1] or d.shape[0] < 3:
        raise ValueError('Se requiere una matriz cuadrada de orden n >= 3.')
    if not np.all(np.isfinite(d)):
        raise ValueError('Todos los elementos deben ser finitos.')
    scale = float(np.max(np.abs(d)))
    if scale == 0.:
        scale = 1.
    if np.min(d) < -1e-12*scale:
        raise ValueError('Distancias negativas.')
    if np.max(np.abs(d-d.T)) > 1e-12*scale:
        raise ValueError('La matriz debe ser simétrica.')
    if np.max(np.abs(np.diag(d))) > 1e-12*scale:
        raise ValueError('La diagonal debe ser cero.')
    return d


def _cleanup(a: np.ndarray, d: np.ndarray) -> np.ndarray:
    # Roundoff suppression is NOT theoretical convergence detection.
    a = (a + a.T) * 0.5
    a = np.maximum(a, 0.)
    np.fill_diagonal(a, 0.)
    return a


def operator(d: np.ndarray, *, validate: bool = True) -> np.ndarray:
    """Exact formula (up to double precision); O(n^3) time, O(n^2) memory.

    pdist('cityblock') executes in compiled SciPy without a cubic ndarray,
    unlike broadcasting d[:,None,:]-d[None,:,:] (which uses O(n^3) memory).
    """
    d = _validate(d) if validate else np.asarray(d, dtype=np.float64)
    n = len(d)
    # Extremely large matrices can overflow inside an L1 row sum, even when
    # the mathematical result is finite. Positive homogeneity permits exact
    # normalization without changing the mathematical transformation.
    peak = float(np.max(d))
    rescale = peak if (peak > 1e150 or (0 < peak < 1e-150)) else 1.0
    z = d / rescale
    l1 = squareform(pdist(z, metric='cityblock'))
    out = ((l1 - 2.0*z) / (n-2)) * rescale
    return _cleanup(out,d)


def operator_direct(d: np.ndarray) -> np.ndarray:
    """Independent scalar reference implementation. Only for small n."""
    d = _validate(d)
    n = len(d)
    out = np.zeros((n,n), dtype=float)
    for i in range(n):
        for j in range(i+1,n):
            out[i,j] = out[j,i] = sum(abs(d[i,k]-d[j,k]) for k in range(n) if k not in (i,j))/(n-2)
    return out


if njit is not None:
    @njit(parallel=True, cache=True)
    def _numba_kernel(d):
        n = d.shape[0]
        out = np.zeros((n,n),dtype=np.float64)
        for i in prange(n):
            for j in range(i+1,n):
                acc = 0.0
                for k in range(n):
                    if k!=i and k!=j:
                        acc += abs(d[i,k]-d[j,k])
                out[i,j] = acc/(n-2)
                out[j,i] = out[i,j]
        return out


def operator_numba(d: np.ndarray) -> np.ndarray:
    """Optional compiled reference, O(n^3) time, O(n^2) memory."""
    if njit is None:
        raise ImportError('numba no está instalado.')
    d = _validate(d)
    peak = float(np.max(d))
    rescale = peak if (peak > 1e150 or (0 < peak < 1e-150)) else 1.0
    return _numba_kernel(np.ascontiguousarray(d / rescale)) * rescale


def full_profile(d: np.ndarray) -> np.ndarray:
    """P(D)_ij = mean_k |D_ik-D_jk| (includes endpoints).

    Identity: P(D) = ((n-2) O(D) + 2 D) / n.
    This maps metrics to metrics and is NOT an independent new construction.
    """
    d = _validate(d)
    peak = float(np.max(d))
    rescale = peak if (peak > 1e150 or (0 < peak < 1e-150)) else 1.0
    return _cleanup(squareform(pdist(d / rescale, metric='cityblock'))/len(d)*rescale, d)


def is_pseudometric(d: np.ndarray, *, tol: float = 1e-9) -> bool:
    try: d = _validate(d)
    except ValueError: return False
    for k in range(len(d)):
        # Compare differences rather than sum: robust to overflow for huge d.
        if np.any(d - d[:, k, None] > d[k, None, :] + tol):
            return False
    return True


def trajectory(d: np.ndarray, steps: int = 5) -> list[np.ndarray]:
    if steps < 0: raise ValueError('steps must be nonnegative')
    d = _validate(d).copy()
    out=[d.copy()]
    for _ in range(steps):
        d = operator(d, validate=False)
        out.append(d)
    return out


def multiscale(d: np.ndarray, weights=(0.5,0.3,0.2)) -> np.ndarray:
    """Nonnegative mixture D0, O(D0),..., preserving strict metric for w0>0.

    Weights must be nonnegative; w0>0, sum(weights)=1.
    """
    w = np.asarray(weights,dtype=float)
    if len(w)==0 or np.any(~np.isfinite(w)) or np.any(w<0) or not np.isclose(w.sum(),1) or w[0]<=0:
        raise ValueError('Se requieren pesos no negativos, suma 1 y peso inicial > 0.')
    d = _validate(d)
    result = w[0]*d
    current=d.copy()
    for weight in w[1:]:
        current=operator(current, validate=False)
        result += weight*current
    return _cleanup(result,d)


def anchored(d0: np.ndarray, lam: float=0.30, *, tol: float=1e-9,
             max_iter: int=100, return_info: bool=False):
    """R=(1-lam)D0+lam O(R), with 0<=lam<1/2 (Banach contraction).

    Certified a-posteriori infinity-norm error <= ||R_t-R_{t-1}||/(1-2*lam).
    Positive D0 weight keeps pairwise distances positive at the fixed point.
    Note this operator is *not* ordinary iteration of O.
    """
    if not (0 <= lam < 0.5):
        raise ValueError('Para la garantía de contracción se requiere 0<=lambda<1/2.')
    if tol<=0 or max_iter<1:
        raise ValueError('tol>0 y max_iter>=1 son requeridos.')
    d0 = _validate(d0)
    r = d0.copy()
    residual=float('inf')
    q=2*lam
    for it in range(1,max_iter+1):
        nex=(1-lam)*d0+lam*operator(r,validate=False)
        residual=float(np.max(np.abs(nex-r)))
        r=nex
        if residual/(1-q) <= tol * max(1,float(np.max(d0))):
            break
    info={'iteraciones':it,'residuo':residual,
          'cota_error_sup':residual/(1-q),'certificado': residual/(1-q)<=tol*max(1,float(np.max(d0)))}
    return (r,info) if return_info else r


def divisor_jaccard(m:int,n:int, s:float=0.) -> float:
    """Separate arithmetic geometry, for experiments only (not used in clustering)."""
    if m<1 or n<1 or s<0 or not float(s)==s:
        raise ValueError('m,n>=1 y s>=0 finito')
    if not math.isfinite(s): raise ValueError('s debe ser finito')
    def weight(k):
        divisors=[]
        for d in range(1,math.isqrt(k)+1):
            if k%d==0:
                divisors.append(d)
                if d*d!=k: divisors.append(k//d)
        return math.fsum(x**(-s) for x in divisors)
    wg=weight(math.gcd(m,n))
    wm=weight(m); wn=weight(n)
    return max(0., 1.-wg/(wm+wn-wg))
