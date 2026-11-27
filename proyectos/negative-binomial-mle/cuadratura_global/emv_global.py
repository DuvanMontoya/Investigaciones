"""EMV binomial negativa por una cuadratura global explícita.

Requiere Python >= 3.10 y mpmath. No se usa una raíz del score ni de su
numerador derivado para construir el contorno. Bisección sólo como contraste.
Los errores numéricos informados no son intervalos certificados.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from collections.abc import Mapping
from numbers import Integral
import mpmath

@dataclass(frozen=True)
class Data:
    counts: dict[int, int]
    n: int
    a: tuple[Fraction, ...]
    mu: Fraction
    delta: Fraction
    c2: Fraction
    lo: Fraction
    hi: Fraction

    @classmethod
    def from_counts(cls, counts: Mapping[int, int]) -> 'Data':
        cleaned = {}
        for x, f in counts.items():
            if isinstance(x, bool) or isinstance(f, bool) or not isinstance(x, Integral) or not isinstance(f, Integral):
                raise ValueError('Valores y frecuencias deben ser enteros.')
            if x < 0 or f < 0:
                raise ValueError('Valores y frecuencias deben ser no negativos.')
            if f:
                cleaned[int(x)] = int(f)
        n = sum(cleaned.values())
        if not n:
            raise ValueError('La muestra está vacía.')
        mu = Fraction(sum(x*f for x, f in cleaned.items()), n)
        if not mu:
            raise ValueError('Todos los datos son cero: r no es identificable en la frontera degenerada.')
        k = max(cleaned)
        a = tuple(Fraction(sum(f for x, f in cleaned.items() if x > j), n) for j in range(k))
        delta = sum((j*aj for j, aj in enumerate(a)), Fraction(0)) - mu*mu/2
        if delta <= 0:
            raise ValueError('No hay EMV finito: varianza de divisor n <= media; frontera Poisson.')
        c2 = sum((j*j*aj for j, aj in enumerate(a)), Fraction(0))
        lo, hi = a[0]*a[0]/(4*mu), 2*c2/delta
        return cls(cleaned, n, a, mu, delta, c2, lo, hi)

class GlobalContour:
    def __init__(self, data: Data, dps: int = 50):
        if dps < 20:
            raise ValueError('Use al menos 20 dígitos de precisión interna.')
        self.data = data
        self.m = mpmath.mp.clone()
        self.m.dps = dps
        def convert(f):
            return self.m.mpf(f.numerator)/f.denominator
        self.a = tuple(convert(aj) for aj in data.a)
        self.mu, self.delta, self.c2 = map(convert, (data.mu,data.delta,data.c2))
        self.lo, self.hi = map(convert, (data.lo,data.hi))
        self.logratio = self.m.log(self.hi/self.lo)

    def score(self, z):
        return self.m.fsum(aj/(z+j) for j,aj in enumerate(self.a))-self.m.log1p(self.mu/z)

    def deriv(self, z):
        return -self.m.fsum(aj/(z+j)**2 for j,aj in enumerate(self.a)) + self.mu/(z*(z+self.mu))

    def second(self, z):
        return 2*self.m.fsum(aj/(z+j)**3 for j,aj in enumerate(self.a))-1/z**2+1/(z+self.mu)**2

    def bound(self, x):
        b0 = 2*self.m.fsum(aj/(x+j)**3 for j,aj in enumerate(self.a))+1/x**2-1/(x+self.mu)**2
        b0p = -6*self.m.fsum(aj/(x+j)**4 for j,aj in enumerate(self.a))-2/x**3+2/(x+self.mu)**3
        c = self.c2+self.mu**3/3
        b2 = 6*self.delta/x**4+12*c/x**5
        b2p = -24*self.delta/x**5-60*c/x**6
        b = 2*b0*b2/(b0+b2)
        bp = b*(b0p/b0+b2p/b2-(b0p+b2p)/(b0+b2))
        return b,bp

    def geometry(self, x):
        """Retorna h,h' con la ventana logarítmica; no depende de una raíz."""
        s, d, e = self.score(x), self.deriv(x), self.second(x)
        b,bp = self.bound(x)
        a = self.m.sqrt(s*s+x*x*d*d)
        ap = (s*d+x*d*d+x*x*d*e)/a
        t = self.m.log(x/self.lo)/self.logratio
        w = 4*t*(1-t)
        wp = 4*(1-2*t)/(x*self.logratio)
        den = a+x*x*b
        denp = ap+2*x*b+x*x*bp
        g, gp = a/den, (ap*den-a*denp)/(den*den)
        return x*w*g, (w+x*wp)*g+x*w*gp

    def integral(self, panels: int = 64, maxdegree: int = 8):
        """Una integral compleja codifica momentos reales I0 e I1.

        Partición fija uniforme en log(x); no se usa localización de la raíz.
        maxdegree es el control de refinamiento de mpmath, no una garantía.
        """
        if panels < 1:
            raise ValueError('panels debe ser positivo.')
        m = self.m
        def f(t):
            x = self.lo*m.exp(self.logratio*t)
            h,hp = self.geometry(x)
            z = m.mpc(x,h)
            dz = m.mpc(1,hp)
            v = self.deriv(z)/self.score(z)*dz*x*self.logratio
            # Real part integrates I0; imaginary part integrates I1.
            return m.mpc(-v.imag/m.pi, -(z*v).imag/m.pi)
        nodes = [m.mpf(k)/panels for k in range(panels+1)]
        ans = m.quad(f, nodes, method='gauss-legendre', maxdegree=maxdegree)
        return ans.real, ans.imag

    def bisect_reference(self, iterations: int | None = None):
        """Verificador separado, no participa en la construcción ni cuadratura."""
        m=self.m
        left,right=self.lo,self.hi
        if not (self.score(left)>0 and self.score(right)<0):
            raise ArithmeticError('El intervalo no encierra un cambio de signo.')
        if iterations is None:
            iterations=int((m.dps+10)*3.322)+20
        for _ in range(iterations):
            mid=(left+right)/2
            if mid==left or mid==right:
                break
            if self.score(mid)>0:
                left=mid
            else:
                right=mid
        return (left+right)/2

if __name__=='__main__':
    import argparse, json, time
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dps',type=int,default=65)
    parser.add_argument('--panels',type=int,default=64)
    parser.add_argument('--case',type=int,default=0,choices=range(8),help='0=todas; 1..7=un caso')
    parser.add_argument('--output',default='resultados.json')
    args=parser.parse_args()
    cases=[
        ('0,0,2',{0:2,2:1}),
        ('0,0,0,0,1,2',{0:4,1:1,2:1}),
        ('0,0,0,1,1,1,3',{0:3,1:3,3:1}),
        ('0,1,7',{0:1,1:1,7:1}),
        ('2,2,10',{2:2,10:1}),
        ('49 ceros y un 2',{0:49,2:1}),
        ('Cerca de equidispersion: n0=5801,n1=2398,n2=1801',{0:5801,1:2398,2:1801}),
    ]
    out=[]
    for index,(label,counts) in enumerate(cases,1):
        if args.case and index!=args.case:
            continue
        start=time.perf_counter()
        c=GlobalContour(Data.from_counts(counts),args.dps)
        i0,i1=c.integral(args.panels)
        ref=c.bisect_reference()
        m=c.m
        if abs(i0-1) > m.power(10,-min(30,args.dps//2)):
            import warnings
            warnings.warn('El momento I0 no está suficientemente próximo a 1. Refinar --panels; los decimales no están certificados.',RuntimeWarning)
        record={
            'case':label,'counts':counts,'dps':args.dps,'panels':args.panels,
            'L_exact':str(c.data.lo),'U_exact':str(c.data.hi),
            'mu_exact':str(c.data.mu),'delta_exact':str(c.data.delta),
            'I0':m.nstr(i0,args.dps),'r_integral':m.nstr(i1,args.dps),
            'r_bisection':m.nstr(ref,args.dps),'p_integral':m.nstr(i1/(i1+c.mu),args.dps),
            'I0_discrepancy':m.nstr(abs(i0-1),10),
            'r_scaled_discrepancy':m.nstr(abs(i1-ref)/max(1,abs(ref)),10),
            'elapsed_seconds':round(time.perf_counter()-start,3),
            'certified_interval':False,
        }
        print(json.dumps(record,ensure_ascii=False),flush=True)
        out.append(record)
        with open(args.output,'w',encoding='utf-8') as f:
            json.dump(out,f,ensure_ascii=False,indent=2)
