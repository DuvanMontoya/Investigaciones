"""Genera coordenadas reproducibles para las figuras vectoriales del manuscrito.
Requiere Python 3, NumPy y SciPy. No contiene datos observacionales reales.
"""
from pathlib import Path
import numpy as np
from scipy.special import gammaln, lambertw
from scipy.optimize import brentq

BASE=Path(__file__).resolve().parent

def coords(x,y):
    return ' '.join(f'({a:.10g},{b:.10g})' for a,b in zip(x,y) if np.isfinite(a) and np.isfinite(b))

def S(x, data):
    a=np.array([np.mean(np.asarray(data)>j) for j in range(max(data))]);mu=np.mean(data)
    x=np.asarray(x)
    return sum(aj/(x+j) for j,aj in enumerate(a))-np.log1p(mu/x)

def ell(r,data):
    mu=np.mean(data); data=np.asarray(data)
    return np.array([np.sum(gammaln(t+data)-gammaln(t)-gammaln(data+1)+t*np.log(t/(t+mu))+data*np.log(mu/(t+mu))) for t in r])

out=['% Coordenadas calculadas por generar_datos.py. Todas las figuras son vectoriales.']
def put(name,x,y):out.append(r'\expandafter\def\csname '+name+r'\endcsname{'+coords(x,y)+'}')
xx=np.arange(0,17)
for r,name in [(0.5,'pmfa'),(2,'pmfb'),(10,'pmfc')]:
    p=r/(r+3);yy=np.exp(gammaln(r+xx)-gammaln(r)-gammaln(xx+1)+r*np.log(p)+xx*np.log(1-p));put(name,xx,yy)
r=np.geomspace(.04,20,260); yy=ell(r,[0,0,0,0,1,2]);put('perfil',r,yy-max(yy))
r=np.linspace(.13,3.5,280);put('scorebasic',r,S(r,[0,0,2]))
r=np.linspace(.03,3,240);mu=2/3;c=1/3;F=mu*(r+1)-c-r*(r+1)*np.log1p(mu/r);put('stieltjes',r,F)
u=np.r_[0,np.linspace(.00001,.99999,300),1];t=mu*u
A=np.zeros_like(t);A[1:-1]=mu*(1-t[1:-1])-c+t[1:-1]*(1-t[1:-1])*np.log((mu-t[1:-1])/t[1:-1])
theta=np.r_[0,np.arctan2(np.pi*t[1:-1]*(1-t[1:-1]),A[1:-1])/np.pi,1]
put('phase',u,theta)
for role in ['lower','upper']:
    q=np.linspace(0,1,9);tt=q*mu
    th=[0]+[np.arctan2(np.pi*z*(1-z),mu*(1-z)-c+z*(1-z)*np.log((mu-z)/z))/np.pi for z in tt[1:-1]]+[1]
    vals=th if role=='lower' else th[1:]+[1]
    put('riemann'+role,q,vals)
y=np.linspace(-.36787944117,-.015,230);put('wa',y,np.real(lambertw(y,0)));put('wb',y,np.real(lambertw(y,-1)))
muarr=np.geomspace(.008,.4,48);z=-1-2*lambertw(-.5*np.exp(-.5),-1).real;D=.5-1/(1+z)
e1=[];e2=[]
for mu in muarr:
    c=mu/2
    fun=lambda r:(mu-c)/r+c/(r+1)-np.log1p(mu/r)
    rt=brentq(fun,mu/100,100,xtol=2e-14)
    a1=mu/z;a2=a1+.5*mu**2/(z*z*D)
    e1.append(abs(a1/rt-1));e2.append(abs(a2/rt-1))
put('errorwa',muarr,e1);put('errorwb',muarr,e2)
r=np.linspace(.13,3.7,230);put('scoregeneral',r,S(r,[0,1,7]))
# Contorno efectivo para (0,1,7); la escala vertical se informa en la figura.
mu=8/3;aa=[2/3]+[1/3]*6
Ds=lambda x:-sum(aj/(x+j)**2 for j,aj in enumerate(aa))+1/x-1/(x+mu)
a=1/24;b=brentq(Ds,.8,2)
x=np.linspace(a,b,250)
B=lambda x:2*sum(aj/(x+j)**3 for j,aj in enumerate(aa))+1/x**2-1/(x+mu)**2
h=np.array([abs(Ds(q))*4*(q-a)*(b-q)/(b-a)**2/(2*B(q)) for q in x])
put('lensupper',x,h);put('lenslower',x,-h)
# Curvas de las dos muestras con iguales primeros dos momentos.
r=np.linspace(.3,12,250);A=[0,0,0,0,2,2,2];B=[0,0,0,1,1,1,3]
put('scoremomentA',r,S(r,A));put('scoremomentB',r,S(r,B))
(BASE/'coordenadas.tex').write_text('\n'.join(out)+'\n',encoding='utf-8')
print('Coordenadas generadas:',BASE/'coordenadas.tex')

# Opción para actualizar el bloque autocontenido del archivo principal.
if '--actualizar-latex' in __import__('sys').argv:
    main = BASE/'binomial_negativa_investigacion.tex'
    texto = main.read_text(encoding='utf-8')
    inicio = texto.index('% Coordenadas calculadas por generar_datos.py.')
    final = texto.index('\\begin{document}', inicio)
    texto = texto[:inicio] + '\n'.join(out) + '\n' + texto[final:]
    main.write_text(texto, encoding='utf-8')
    print('Bloque de coordenadas actualizado en', main)
