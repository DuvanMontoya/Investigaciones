from pathlib import Path
import sympy as z
x,s=z.symbols('x s')
result_path=Path(__file__).with_name('resultantes_m4_m5.txt')
result_path.write_text('', encoding='utf-8')
for m,counts in [(2,(3,1,5)),(3,(4,3,2,1)),(4,(2,3,1,4,5)),(4,(3,1,2,5,4)),(5,(2,3,1,4,5,2)),(5,(3,1,2,5,4,3))]:
 N=sum(counts)
 Dx=z.prod(x+j for j in range(m));Ds=z.prod(s+j for j in range(m));Hs=z.diff(Ds,s)
 Ax=sum(sum(counts[j+1:])*z.cancel(Dx/(x+j)) for j in range(m))
 Ay=sum(sum(counts[:m-j])*z.cancel(Dx/(x+j)) for j in range(m))
 F=z.Poly(Ax*Ds-N*Hs*Dx,x).as_expr()
 G=z.Poly((Ay*Ds-N*Hs*Dx).subs(x,s-x),x).as_expr()
 R=z.resultant(F,G,x)
 fac=z.factor_list(R,s)
 print('m',m,'counts',counts,'degree',z.degree(R,s),'factor degrees/multiplicities',[(z.degree(f,s),k) for f,k in fac[1]],flush=True)
 print('Factors',fac,flush=True)
 with result_path.open('a', encoding='utf-8') as out: out.write(str((m,counts,fac))+'\n')
