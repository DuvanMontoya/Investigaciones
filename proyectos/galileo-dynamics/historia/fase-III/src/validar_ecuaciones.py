#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprobaciones analíticas y numéricas, independientes del ajuste de datos.
No reemplazan verificación experimental; verifican derivación/inversión/condiciones límite.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import lambertw

ROOT=Path(__file__).resolve().parents[1]

def lin_s(t,a,b):
    return a/b**2*(b*t+np.expm1(-b*t))

def lin_inv(x,a,b):
    X=1+(b*b/a)*x
    return (X+lambertw(-np.exp(-X),0).real)/b

def quad_s(t,a,c):
    return np.log(np.cosh(np.sqrt(a*c)*t))/c

def quad_inv(x,a,c):
    return np.arccosh(np.exp(c*x))/np.sqrt(a*c)

rng=np.random.default_rng(20261027)
t=np.linspace(.08,2.5,150); a=.91;b=.35;c=.17
sl=lin_s(t,a,b);sq=quad_s(t,a,c)
tlin=lin_inv(sl,a,b);tquad=quad_inv(sq,a,c)
rel_lin=np.max(abs(tlin-t)); rel_quad=np.max(abs(tquad-t))
assert rel_lin <1e-11,rel_lin
assert rel_quad<1e-11,rel_quad
vlin=a/b*(1-np.exp(-b*t));dvlin=a*np.exp(-b*t)
vquad=np.sqrt(a/c)*np.tanh(np.sqrt(a*c)*t);dvquad=a/np.cosh(np.sqrt(a*c)*t)**2
assert np.max(abs(dvlin-(a-b*vlin)))<1e-12
assert np.max(abs(dvquad-(a-c*vquad*vquad)))<1e-12

# Galileo as a limiting law; relative error is controlled by b*t, c*s.
sm=np.linspace(.1,2.0,50)
bl=1e-5;cl=1e-5
quad0=.5*a*sm**2
errlimlin=np.max(abs(lin_s(sm,a,bl)-quad0)/quad0)
errlimquad=np.max(abs(quad_s(sm,a,cl)-quad0)/quad0)
assert errlimlin < 2e-5,errlimlin
assert errlimquad < 2e-5,errlimquad

# Historical dataset checks.
dat=pd.read_csv(ROOT/'datos/sharma_2026_149_mediciones.csv')
n_all=len(dat)
dat=dat[(dat.x_m>0)&dat.t_s.notna()]
assert n_all==159 and len(dat)==149
assert dat.groupby(['type','trial']).ngroups==10
bad=0
for _,g in dat.groupby(['type','trial']):
    bad += int((g.sort_values('x_m').t_s.diff().dropna()<0).sum())
assert bad==8,bad

checks={
    'n_filas_con_origen_y_nulos':n_all,'n_pares_positivos':len(dat),'n_recorridos':10,
    'tiempos_disminuyentes':bad,'prueba_lambert_inversa_error_max_s':float(rel_lin),
    'prueba_logcosh_inversa_error_max_s':float(rel_quad),
    'limite_lineal_error_rel_max':float(errlimlin),
    'limite_cuadratico_error_rel_max':float(errlimquad),
    'las_ecuaciones_satisfacen_su_ODE':True,
    'interpretacion':'Control de consistencia numerica; no demuestra una nueva ley fisica.'
}
(ROOT/'tablas/verificaciones_ecuaciones.json').write_text(json.dumps(checks,indent=2,ensure_ascii=False),encoding='utf8')
print(json.dumps(checks,indent=2,ensure_ascii=False))
