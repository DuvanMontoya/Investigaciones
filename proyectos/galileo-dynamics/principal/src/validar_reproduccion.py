#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificaciones independientes de los resultados tabulados de Galileo IV.
Ejecutar tras `python src/analisis_fase4.py`. Aborta ante discordancias.
"""
import json
import math
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'datos'/'sharma_2026_original_transcripcion.csv'
T=ROOT/'tablas'
r=pd.read_csv(D)
assert len(r)==159, 'Se esperaban 159 filas con datos válidos o de origen'
assert r.type.value_counts().to_dict()=={'beisbol':80,'pingpong':79}
assert len(r[(r.x_in>0)&r.t_s.notna()])==149
assert len(r[(r.x_in==0)&(r.t_s==0)])==10
assert sorted(r.trial.unique())==[1,2,3,4,5]
assert (r.query('type=="beisbol" and x_in==90').shape[0],r.query('type=="pingpong" and x_in==90').shape[0])==(5,4)
assert all(r.query('x_in==84').groupby('type').size().to_numpy()==5)
assert math.isclose(r.query('type=="beisbol" and x_in==84').t_s.mean(),2.1922,abs_tol=1e-10)
assert math.isclose(r.query('type=="pingpong" and x_in==84').t_s.mean(),2.314,abs_tol=1e-10)
ans=json.loads((T/'resultados.json').read_text())
assert ans['raw_n']==len(r) and ans['usable_n']==149
assert ans['decreasing_time_steps']==8
per=pd.read_csv(T/'residuos_por_recorrido.csv')
assert len(per)==10
cval=pd.read_csv(T/'cv_galileo_flexible_vs_ideal.csv')
assert len(cval)==10
for typ,p in ans['parameters'].items():
    sel=per[per.objeto==typ]
    assert len(sel)==5
    assert (sel.residuo_84_s>0).all()
    g=9.80665
    theta=math.radians(24)
    beta=p['kappa_cm']*(p['R_m']**2/(p['R_m']**2-.010**2))
    a=g*math.sin(theta)/(1+beta)
    assert math.isclose(a,p['a_ideal_m_s2'],rel_tol=1e-13)
    t=math.sqrt(2*(84*.0254)/a)
    assert math.isclose(t,p['t_84_pred_s'],rel_tol=1e-13)
    assert math.isclose(sel.residuo_84_s.mean(),p['t84_diff_mean_s'],abs_tol=1e-13)
    assert p['t84_diff_ci95percentile_s'][0] >0
    assert p['rmse_physico_s'] > p['rmse_galileo_cv_s']
    assert len(cval.query('objeto==@typ'))==5
cal=pd.read_csv(T/'plos2014_comprobacion_no_independiente.csv')
assert len(cal)==3
assert max(abs(cal.diferencia_de_redondeo)) <0.006
raw=pd.read_csv(T/'auditoria_tiempos.csv')
assert len(raw)==8
print('OK: 159 filas, 149 puntos útiles, diez liberaciones, una ausencia, ocho inversiones, formulas y predicciones.')
