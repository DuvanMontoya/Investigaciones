import math
import numpy as np
import pytest
from scipy.spatial.distance import pdist, squareform
from distprofile import (operator, operator_direct, operator_numba, full_profile,
                         trajectory, multiscale, anchored, is_pseudometric, divisor_jaccard)


def random_metric(n, seed):
    rng=np.random.default_rng(seed)
    return squareform(pdist(rng.normal(size=(n,4))))


@pytest.mark.parametrize('n',[3,4,5,7,10,20])
def test_fast_equals_direct_random_dissimilarity(n):
    rng=np.random.default_rng(n)
    for _ in range(60):
        x=rng.uniform(0,10,size=(n,n)); d=(x+x.T)/2
        np.fill_diagonal(d,0)
        out=operator(d)
        assert np.max(np.abs(out-operator_direct(d)))<1e-12
        assert is_pseudometric(out)

@pytest.mark.parametrize('n',[3,4,5,7,12])
def test_monotone_metric_iterates(n):
    d=random_metric(n,seed=n)
    for curr,next_ in zip(trajectory(d,20)[:-1],trajectory(d,20)[1:]):
        assert np.all(next_ <= curr+1e-10)
        assert is_pseudometric(next_)

@pytest.mark.parametrize('n',[3,4,6,11])
def test_numba_and_pdist_agree(n):
    d=random_metric(n,n+100)
    np.testing.assert_allclose(operator_numba(d),operator(d),atol=1e-13)

@pytest.mark.parametrize('n',[3,4,9])
def test_equilateral_collapses(n):
    d=np.ones((n,n))-np.eye(n)
    np.testing.assert_allclose(operator(d),np.zeros_like(d),atol=1e-12)

@pytest.mark.parametrize('n',[3,4,8])
def test_binary_pseudometric_fixed(n):
    for k in range(1,n):
        g=np.r_[np.zeros(k),np.ones(n-k)]
        d=(g[:,None]!=g[None,:]).astype(float)*3.75
        np.testing.assert_allclose(operator(d),d,atol=1e-12)

@pytest.mark.parametrize('n',[4,8,16])
def test_permutation_and_scaling(n):
    rng=np.random.default_rng(n)
    d=random_metric(n,n)
    perm=rng.permutation(n)
    assert np.allclose(operator(d[np.ix_(perm,perm)]),operator(d)[np.ix_(perm,perm)])
    assert np.allclose(operator(d*17.25),17.25*operator(d))

@pytest.mark.parametrize('n',[3,4,7,12])
def test_full_profile_identity_and_strict_metric(n):
    d=random_metric(n,n+8)
    p=full_profile(d)
    o=operator(d)
    np.testing.assert_allclose(p,((n-2)*o+2*d)/n,atol=1e-12)
    assert is_pseudometric(p)
    assert np.min(p[np.triu_indices(n,1)])>0
    assert np.all(p<=d+1e-12)

@pytest.mark.parametrize('n',[3,4,8,13])
def test_multiscale_strict_metric(n):
    d=random_metric(n,n)
    m=multiscale(d,weights=[.5,.3,.2])
    assert is_pseudometric(m)
    assert np.all(m>=.5*d-1e-12)
    assert np.all(m<=d+1e-12)

@pytest.mark.parametrize('lam',[0.0,0.05,0.15,0.30,0.45,0.49])
def test_anchored_bounds_contraction_and_residual(lam):
    d=random_metric(8,42)
    res,info=anchored(d,lam,tol=1e-9,max_iter=400,return_info=True)
    assert info['certificado']
    assert is_pseudometric(res)
    assert np.all(res >= (1-lam)*d-1e-12)
    assert np.all(res <= d+1e-12)
    assert np.max(np.abs(res-((1-lam)*d+lam*operator(res)))) <= info['cota_error_sup'] + 1e-10


def test_anchored_perturbation_bound():
    a=random_metric(8,100); b=random_metric(8,101)
    lam=.3
    ra=anchored(a,lam); rb=anchored(b,lam)
    assert np.max(np.abs(ra-rb)) <= (1-lam)/(1-2*lam)*np.max(np.abs(a-b))+1e-8


def test_2plus2_instability_irrational_numeric():
    eps=1/100
    def r4(a,b,c):
        return np.array([[0,a,b,c],[a,0,c,b],[b,c,0,a],[c,b,a,0]],float)
    d=r4(eps,1,1+eps/math.sqrt(2))
    traj=trajectory(d,3000)
    assert np.all(np.diff([x[0,2] for x in traj])<=1e-10)
    assert is_pseudometric(d)
    assert np.max(traj[-1])<.03  # empirical finite-step behavior, not exact limit proof


def test_collinear_two_step_formula_1000():
    rng=np.random.default_rng(17)
    for _ in range(1000):
        u,w=rng.uniform(.01,2,2)
        v=rng.uniform(max(u,w),max(u,w)+2)
        x=np.array([0,u,u+v,u+v+w])
        d=np.abs(x[:,None]-x[None,:])
        z=trajectory(d,2)[2]
        g=np.array([0,0,1,1])
        target=(g[:,None]!=g[None,:]).astype(float)*(v-(u+w)/2)
        np.testing.assert_allclose(z,target,rtol=1e-12,atol=1e-12)


def test_3plus1_analytic_extremes():
    # Group B=indices 1,2,3; singleton=0.
    for sign in (-1,+1):
        t,h=20,1
        x=np.array([t+sign*h,t,t],float)
        d=np.zeros((4,4),float)
        d[0,1:]=x;d[1:,0]=x
        d[1,2]=d[2,1]=h;d[1,3]=d[3,1]=h
        ys=[]
        for dd in trajectory(d,3):
            ys.append(dd[1,2]+dd[1,3]+dd[2,3])
        assert np.allclose(ys[0],ys[1])
        assert np.isclose(ys[3],ys[0]/2)


def test_divisorial_metric_and_prime_extension():
    assert math.isclose(divisor_jaccard(6,10,0),2/3)
    assert math.isclose(divisor_jaccard(2,3,1),5/11)
    for n,p in [(2,3),(4,7),(12,17)]:
        for s in (0.,.5,1.,2.):
            assert math.isclose(divisor_jaccard(n,n*p,s),1/(p**s+1),rel_tol=1e-11)
    for m in range(1,50):
        for n in range(1,50):
            assert math.isclose(divisor_jaccard(m,n,1),divisor_jaccard(n,m,1),abs_tol=1e-12)


@pytest.mark.parametrize('bad',[np.ones((2,2)),np.ones((2,3)),np.array([[0,1,2],[1,0,np.nan],[2,np.nan,0]]),np.array([[0,-1,2],[-1,0,2],[2,2,0]]),np.array([[0,1,2],[1,0,3],[5,3,0]])])
def test_invalid_matrices(bad):
    with pytest.raises(ValueError): operator(bad)

@pytest.mark.parametrize('n',[3,4,8,20])
def test_global_offdiagonal_shift_invariance(n):
    rng=np.random.default_rng(n)
    for _ in range(30):
        b=rng.uniform(0,4,(n,n));b=(b+b.T)/2;np.fill_diagonal(b,0)
        d=b+1000*(np.ones_like(b)-np.eye(n))
        np.testing.assert_allclose(operator(b),operator(d),rtol=2e-11,atol=5e-12)


@pytest.mark.parametrize('r,s',[(2,2),(3,1),(4,7),(20,10)])
def test_two_block_exact_collapse_after_one_step(r,s):
    # Within-class distances homogeneous; cross block constant.
    rng=np.random.default_rng(801+r+s)
    a=float(rng.uniform(.1,1.));b=float(rng.uniform(.1,1.));c=3.
    n=r+s;d=np.full((n,n),c)
    d[:r,:r]=a;d[r:,r:]=b;np.fill_diagonal(d,0)
    if n>=3:
        o=operator(d)
        assert np.max(o[:r,:r])<1e-12
        assert np.max(o[r:,r:])<1e-12
        expected=((r-1)*(c-a)+(s-1)*(c-b))/(n-2)
        np.testing.assert_allclose(o[:r,r:],expected,atol=1e-12)
        np.testing.assert_allclose(operator(o),o,atol=1e-12)


def test_duplication_is_not_invariant():
    x=np.array([[0.,0.],[1.,0.],[0.,2.],[3.,1.],[5.,0.]])
    d=squareform(pdist(x));aug=squareform(pdist(np.r_[x,x[:1]]))
    assert np.max(np.abs(operator(d)-operator(aug)[:len(x),:len(x)]))>1e-3


def test_exact_3plus1_certificate_and_corruption():
    from experiments.verificar_certificado_exacto import verify_one
    import json
    from pathlib import Path
    data=json.loads((Path(__file__).resolve().parents[1]/'resultados'/'certificado_q_mitad.json').read_text())
    subset=data['hojas'][::177]
    for leaf in subset:
        assert verify_one(leaf['path'],leaf['dual'])<=1
    leaf=next(leaf for leaf in subset if leaf['dual'])
    with pytest.raises(AssertionError):
        verify_one(leaf['path'],leaf['dual'][1:])

@pytest.mark.parametrize('magnitude',[1e-300,1e-220,1e200,1e307])
def test_extreme_scales_without_overflow(magnitude):
    base=random_metric(40,30)
    actual=operator(base*magnitude)
    assert np.isfinite(actual).all()
    np.testing.assert_allclose(actual/magnitude,operator(base),atol=5e-14,rtol=5e-14)
    direct_numba=operator_numba(base*magnitude)
    assert np.isfinite(direct_numba).all()
    np.testing.assert_allclose(direct_numba/magnitude,operator(base),atol=5e-14,rtol=5e-14)
    assert np.isfinite(full_profile(base*magnitude)).all()
