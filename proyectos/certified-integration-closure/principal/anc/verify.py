#!/usr/bin/env python3
"""Exact regression tests accompanying 'Certified closure in integration by parts'.

Run: python anc/verify.py --output anc/verification.json
No call to a symbolic antiderivative routine is used. Universal theorems and
non-elementarity proofs are in the paper; these tests are not a proof assistant.
"""
from __future__ import annotations

import argparse
import json
import platform
import random
from collections import Counter
from pathlib import Path

import sympy as sp

X = sp.Symbol("x", real=True)
RESULTS: list[dict[str, object]] = []


def check(name: str, condition: bool, group: str) -> None:
    if not bool(condition):
        raise AssertionError(f"FAILED [{group}]: {name}")
    RESULTS.append({"group": group, "name": name, "passed": True})


def zero(name: str, expr: sp.Expr, group: str, trig: bool = False) -> None:
    value = sp.trigsimp(expr) if trig else expr
    value = sp.simplify(value) if trig else sp.cancel(sp.expand(value))
    if value != 0:
        value = sp.simplify(value)
    check(name, value == 0, group)


def matrix_zero(name: str, mat: sp.MatrixBase, group: str) -> None:
    check(name, all(sp.cancel(sp.expand(v)) == 0 for v in mat), group)


def primitive_poly(expr: sp.Expr) -> sp.Expr:
    """Polynomial integration with zero constant term, not sp.integrate."""
    p = sp.Poly(expr, X, domain=sp.QQ)
    return sum((a * X ** (k[0] + 1) / (k[0] + 1) for k, a in p.terms()), sp.S.Zero)


def j_vector(v: sp.MatrixBase) -> sp.Matrix:
    return sp.Matrix([primitive_poly(t) for t in v])


def reduce_exp_polynomial(P: sp.Expr, W: sp.Expr, x: sp.Symbol = X
                          ) -> tuple[sp.Expr, sp.Expr]:
    """Unique W = Q' + P'Q + R over QQ[x], deg R < deg P - 1."""
    Pp = sp.Poly(P, x, domain=sp.QQ)
    R = sp.Poly(W, x, domain=sp.QQ)
    if Pp.degree() < 1:
        raise ValueError("P must be a nonconstant polynomial over QQ")
    derivative = Pp.diff()
    degree = derivative.degree()
    leading = derivative.LC()
    Q = sp.Poly(0, x, domain=sp.QQ)
    while not R.is_zero and R.degree() >= degree:
        monomial = sp.Poly((R.LC()/leading)*x**(R.degree()-degree), x, domain=sp.QQ)
        Q += monomial
        R -= monomial.diff() + derivative * monomial
    return Q.as_expr(), R.as_expr()


def invertible_solution(B: sp.MatrixBase, p: sp.MatrixBase) -> sp.Matrix:
    if B.rows != B.cols or p.shape != (B.rows, 1):
        raise ValueError("Incompatible matrix or vector dimensions")
    if B.det() == 0:
        raise ValueError("The matrix must be invertible")
    n = max([0] + [int(sp.degree(v, X)) for v in p if v != 0])
    inv = B.inv()
    ans = sp.zeros(B.rows, 1)
    for k in range(n + 1):
        ans += (-1)**k * inv**(k+1) * p.diff(X, k)
    return ans.applyfunc(sp.expand)


def nilpotent_solution(N: sp.MatrixBase, p: sp.MatrixBase) -> tuple[sp.Matrix, int]:
    if N.rows != N.cols or p.shape != (N.rows, 1):
        raise ValueError("Incompatible matrix or vector dimensions")
    s = next((k for k in range(1, N.rows + 1) if N**k == sp.zeros(N.rows)), None)
    if s is None:
        raise ValueError("The matrix is not nilpotent")
    ans = sp.zeros(N.rows, 1)
    integrated = sp.Matrix(p)
    for j in range(s):
        integrated = j_vector(integrated)
        ans += (-1)**j * N**j * integrated
    return ans.applyfunc(sp.expand), s


def fitting_solution(B: sp.MatrixBase, p: sp.MatrixBase) -> sp.Matrix:
    """Use exact nullspace/columnspace bases for the Fitting decomposition."""
    c = B.rows
    if B.cols != c or p.shape != (c, 1) or c == 0:
        raise ValueError("A nonempty square matrix and matching column are required")
    power = B**c
    null = power.nullspace()
    image = power.columnspace()
    S = sp.Matrix.hstack(*(null + image))
    if S.det() == 0:
        raise AssertionError("Fitting bases unexpectedly failed to span")
    transformed = S.inv() * B * S
    coeffs = S.inv() * p
    d0 = len(null)
    parts: list[sp.Matrix] = []
    if d0:
        q0, _ = nilpotent_solution(transformed[:d0, :d0], coeffs[:d0, :])
        parts.append(q0)
    if d0 < c:
        parts.append(invertible_solution(transformed[d0:, d0:], coeffs[d0:, :]))
    return (S * sp.Matrix.vstack(*parts)).applyfunc(sp.expand)


def check_primitives() -> None:
    x = X
    pairs = [
        ("x^3 exp(2x)", x**3*sp.exp(2*x), sp.exp(2*x)*(x**3/2-3*x**2/4+3*x/4-sp.Rational(3,8))),
        ("exp(2x) sin(3x)", sp.exp(2*x)*sp.sin(3*x), sp.exp(2*x)*(2*sp.sin(3*x)-3*sp.cos(3*x))/13),
        ("mixed quadratic", x*x*sp.exp(x)*sp.sin(x), sp.exp(x)*((x*x-1)*sp.sin(x)-(x-1)**2*sp.cos(x))/2),
        # This branch of log is used on (-pi/2, pi/2), where sec(x)+tan(x)>0.
        ("sec cubed local branch", sp.sec(x)**3, (sp.sec(x)*sp.tan(x)+sp.log(sp.sec(x)+sp.tan(x)))/2),
        ("exp(x) log(x), x>0", sp.exp(x)*sp.log(x), sp.exp(x)*sp.log(x)-sp.Ei(x)),
        ("Gaussian positive", sp.exp(x*x), sp.sqrt(sp.pi)*sp.erfi(x)/2),
        ("weighted Gaussian", x*x*sp.exp(x*x), x*sp.exp(x*x)/2-sp.sqrt(sp.pi)*sp.erfi(x)/4),
        ("elementary pole-growth partner", sp.exp(x)*(1/x-1/x**2), sp.exp(x)/x),
        ("Ei rational weight", sp.exp(x)/x**2, sp.Ei(x)-sp.exp(x)/x),
        ("sine integral, x!=0", sp.sin(x)/x, sp.Si(x)),
        ("Gaussian cosine representation", sp.exp(x*x)*sp.cos(2*x), sp.E*sp.sqrt(sp.pi)*(sp.erfi(x+sp.I)+sp.erfi(x-sp.I))/4),
    ]
    for name, f, F in pairs:
        residual = sp.diff(F, x) - f
        if name == "Gaussian cosine representation":
            # Reduce the two exponentials algebraically, not by numerical samples.
            residual = sp.expand(residual).rewrite(sp.exp)
            residual = sp.expand(residual)
        zero(name, residual, "explicit_primitives", trig=True)


def check_tabular_and_reductions() -> None:
    x = X
    for degree in range(0, 7):
        u = sum(sp.Integer(k+1)*x**k for k in range(degree+1))
        for n in range(1, degree+3):
            explicit = sum((-1)**k * sp.diff(u, x, k) * sp.exp(2*x)/2**(k+1) for k in range(n))
            remainder = (-1)**n * sp.diff(u, x, n) * sp.exp(2*x)/2**n
            zero(f"degree {degree}; steps {n}", sp.diff(explicit,x)+remainder-u*sp.exp(2*x), "tabular_identity")
    for n in range(2, 9):
        zero(f"tan exponent {n}", sp.diff(sp.tan(x)**(n-1)/(n-1),x)-sp.tan(x)**(n-2)-sp.tan(x)**n, "classical_reductions", trig=True)
        # Polynomial substitution t=tan(x), sec^2(x)=1+t^2 proves the sec identity.
        t = sp.Symbol("t")
        zero(f"sec exponent {n}, coefficient identity", (n-2)*t*t+(1+t*t)+(n-2)-(n-1)*(1+t*t), "classical_reductions")
        check(f"tan step count {n}", len(list(range(n,1,-2))) == n//2, "classical_reductions")
    for n in range(4):
        for m in range(1, 5):
            F = x**(n+1)*sp.log(x)**m/sp.Integer(n+1)
            rem = -sp.Rational(m,n+1)*x**n*sp.log(x)**(m-1)
            zero(f"log reduction n={n},m={m}", sp.diff(F,x)+rem-x**n*sp.log(x)**m, "classical_reductions")


def check_relation_sets(rng: random.Random) -> None:
    x = X
    f = sp.Matrix([sp.exp(x)+1/x, 1/x])
    B = sp.Matrix([[1,-1],[0,0]])
    b = sp.Matrix([sp.exp(x),0])
    for k, value in enumerate(B*f-b.diff(x)):
        zero(f"singular example row {k}", value, "relation_certificates")
    y = sp.Matrix([[1,0]])
    matrix_zero("singular target difference", y*B-sp.Matrix([[1,-1]]), "relation_certificates")
    witness = sp.Matrix([1,1])
    matrix_zero("singular null witness", B*witness, "relation_certificates")
    check("singular witness separates f1", (sp.Matrix([[1,0]])*witness)[0] != 0, "relation_certificates")
    augmented = B.col_join(sp.Matrix([[0,1]]))
    check("base row closes augmented matrix", augmented.rank()==2, "relation_certificates")
    for case in range(16):
        m,n = 2+case%4, 3+case%3
        B = sp.Matrix(m,n,lambda i,j: rng.randint(-3,3))
        yy = sp.Matrix(1,m,lambda i,j: rng.randint(-3,3))
        target = yy*B
        solution, params = B.T.gauss_jordan_solve(target.T)
        solution = solution.subs({t:0 for t in params})
        matrix_zero(f"random row membership {case}", solution.T*B-target, "relation_certificates")
        functions = sp.Matrix([x**j for j in range(n)])
        explicit = (B*functions).applyfunc(primitive_poly)
        matrix_zero(f"random checked identities {case}", B*functions-explicit.diff(x), "relation_certificates")
        zero(f"random reconstructed primitive {case}", sp.diff((solution.T*explicit)[0],x)-(target*functions)[0], "relation_certificates")
    z = sp.Symbol("z")
    T = sp.Matrix([[0,1,0],[0,0,1],[-2,0,0]])
    matrix_zero("annihilator T^3+2I", T**3+2*sp.eye(3), "cyclic_polynomial")
    matrix_zero("divided-difference inverse", (sp.eye(3)-T)*(T**2+T+sp.eye(3))-3*sp.eye(3), "cyclic_polynomial")
    T = sp.diag(1,0)
    check("eigenvalue-one singular target", (sp.eye(2)-T).row_join(sp.Matrix([1,0])).rank() > (sp.eye(2)-T).rank(), "cyclic_polynomial")
    matrix_zero("nonresonant target in singular operator", (sp.eye(2)-T)*sp.Matrix([0,1])-sp.Matrix([0,1]), "cyclic_polynomial")


def check_matrix_formulas(rng: random.Random) -> None:
    x = X
    for c in range(1,6):
        for n in range(0,5):
            B = sp.diag(*[sp.Integer(j+2) for j in range(c)])
            for j in range(c-1):
                B[j,j+1] = 1
            p = sp.Matrix([sum(sp.Integer(rng.randint(-3,3))*x**k for k in range(n+1)) for _ in range(c)])
            q = invertible_solution(B,p)
            matrix_zero(f"invertible c={c},degree<={n}", q.diff(x)+B*q-p, "matrix_kernel")
            N = sp.zeros(c)
            for j in range(c-1):
                N[j,j+1] = 1
            q0,s = nilpotent_solution(N,p)
            matrix_zero(f"nilpotent c={c},degree<={n}", q0.diff(x)+N*q0-p, "matrix_kernel")
            p_sharp = sp.zeros(c,1)
            p_sharp[c-1] = x**n
            sharp,_ = nilpotent_solution(N,p_sharp)
            check(f"sharp degree c={c},n={n}", sp.degree(sharp[0],x)==n+c, "matrix_degree_bound")
            zero(f"sharp leading coefficient c={c},n={n}", sp.Poly(sharp[0],x).LC()-(-1)**(c-1)*sp.factorial(n)/sp.factorial(n+c), "matrix_degree_bound")
    for nil_size in range(1,5):
        c = nil_size+2
        N = sp.zeros(nil_size)
        for j in range(nil_size-1):
            N[j,j+1]=1
        block = sp.diag(N,sp.Integer(2),sp.Integer(-1))
        S = sp.eye(c)
        for i in range(c):
            for j in range(i):
                S[i,j]=rng.randint(-2,2)
        B = S*block*S.inv()
        p = sp.Matrix([x**3+(j+1)*x+1 for j in range(c)])
        q = fitting_solution(B,p)
        matrix_zero(f"conjugated mixed Fitting block {nil_size}", q.diff(x)+B*q-p, "matrix_kernel")


def check_exponential_reduction(rng: random.Random) -> None:
    x = X
    for d in range(1,7):
        for n in range(0,10):
            for trial in range(2):
                P = sp.Integer(rng.choice([-3,-2,-1,1,2,3]))*x**d + sum(sp.Integer(rng.randint(-3,3))*x**k for k in range(d))
                W = sum(sp.Integer(rng.randint(-4,4))*x**k for k in range(n+1))
                Q,R = reduce_exp_polynomial(P,W)
                label = f"Pdegree={d},Wdegree<={n},trial={trial}"
                zero(label+" identity", W-sp.diff(Q,x)-sp.diff(P,x)*Q-R, "exponential_normal_form")
                check(label+" remainder bound", R==0 or sp.degree(R,x)<d-1, "exponential_normal_form")
                QQ,RR = reduce_exp_polynomial(P,R)
                check(label+" idempotence", QQ==0 and sp.expand(RR-R)==0, "exponential_normal_form")
                QQ,RR = reduce_exp_polynomial(P,sp.diff(Q,x)+sp.diff(P,x)*Q)
                check(label+" image and uniqueness", RR==0 and sp.expand(QQ-Q)==0, "exponential_normal_form")
    for P,W,Qexpected,Rexpected in [(x*x,1,0,1),(x*x,2*x,1,0),(x*x,x*x,x/2,-sp.Rational(1,2)),(x*x,x*x+sp.Rational(1,2),x/2,0)]:
        Q,R = reduce_exp_polynomial(P,W)
        check(f"illustrated reduction {W}", sp.expand(Q-Qexpected)==0 and sp.expand(R-Rexpected)==0, "exponential_examples")
    for P in [x,x*x,x**6+x]:
        check(f"zero input, P={P}", reduce_exp_polynomial(P,sp.S.Zero)==(0,0), "input_validation")
    for P in [sp.S.Zero,sp.Integer(3)]:
        try:
            reduce_exp_polynomial(P,x)
        except ValueError:
            check(f"reject constant P={P}",True,"input_validation")
        else:
            raise AssertionError("Constant P must be rejected")


def check_profile_pair() -> None:
    x = X
    uE,uN=1/x-1/x**2,1/x**2
    for n in range(13):
        dE=(-1)**n*(sp.factorial(n)/x**(n+1)-sp.factorial(n+1)/x**(n+2))
        dN=(-1)**n*sp.factorial(n+1)/x**(n+2)
        zero(f"elementary partner derivative n={n}",sp.diff(uE,x,n)-dE,"profile_counterexample")
        zero(f"non-elementary partner derivative n={n}",sp.diff(uN,x,n)-dN,"profile_counterexample")
        for tag,expr in [("E",dE),("N",dN)]:
            num,den=sp.fraction(sp.cancel(expr))
            check(f"{tag} pole order n={n}",sp.degree(den,x)==n+2 and num.subs(x,0)!=0,"profile_counterexample")
            check(f"{tag} zero polynomial part n={n}",sp.degree(num,x)<sp.degree(den,x),"profile_counterexample")
    for m in range(1,7):
        uE = x**(-m)-m*x**(-m-1)
        uN = x**(-m-1)
        zero(f"parametric elementary primitive m={m}",
             sp.diff(sp.exp(x)/x**m,x)-sp.exp(x)*uE,
             "parametric_profile_counterexample")
        zero(f"non-elementary reduction identity m={m}",
             sp.exp(x)/x**m-sp.diff(sp.exp(x)/x**m,x)-m*sp.exp(x)/x**(m+1),
             "parametric_profile_counterexample")
        for n in range(0,9):
            for tag,u in [("E",uE),("N",uN)]:
                num,den = sp.fraction(sp.cancel(sp.diff(u,x,n)))
                check(f"parametric {tag} pole m={m},n={n}",
                      sp.degree(den,x)==m+n+1 and num.subs(x,0)!=0,
                      "parametric_profile_counterexample")
                check(f"parametric {tag} proper m={m},n={n}",
                      sp.degree(num,x)<sp.degree(den,x),
                      "parametric_profile_counterexample")
    zero("forced simple-pole substitution",sp.diff(-1/x,x)-1/x-(1/x**2-1/x),"profile_counterexample")


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("verification.json"))
    args=parser.parse_args()
    rng=random.Random(20260915)
    check_primitives()
    check_tabular_and_reductions()
    check_relation_sets(rng)
    check_matrix_formulas(rng)
    check_exponential_reduction(rng)
    check_profile_pair()
    counts=dict(sorted(Counter(str(t["group"]) for t in RESULTS).items()))
    report={"status":"PASS","python":platform.python_version(),"sympy":sp.__version__,"seed":20260915,
            "assertions":len(RESULTS),"groups":counts,"tests":RESULTS,
            "scope":"Exact finite regression checks; not a proof-assistant formalization or a proof of general non-elementarity.",
            "symbolic_antiderivative_calls":0}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k!="tests"},indent=2))


if __name__=="__main__":
    main()
