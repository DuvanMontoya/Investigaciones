#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Predicción de rodadura sin ajuste a la trayectoria de prueba, Galileo IV.
Datos: Sharma, DeMairo, Liddawi (2026), https://doi.org/10.64804/yzsmqz88;
transcripción validada mediante su CSV GitHub.
"""
import json, math
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'tablas'; FIG=ROOT/'figuras'
OUT.mkdir(exist_ok=True);FIG.mkdir(exist_ok=True)
G=9.80665
THETA=24.
W=.020
ANG=np.deg2rad(THETA)
PAR={
  'beisbol':dict(m_kg=.143,R_m=.073/2,kappa_cm=.4,kappa_model='esfera maciza (HIPÓTESIS)'),
  'pingpong':dict(m_kg=.0018,R_m=.040/2,kappa_cm=2/3,kappa_model='cáscara delgada (HIPÓTESIS)'),
}
def accel(theta_deg,kappa,mu=0):
 th=np.deg2rad(theta_deg)
 return G*(np.sin(th)-mu*np.cos(th))/(1+kappa)
for name,p in PAR.items():
 R=p['R_m']; rcontact=np.sqrt(R**2-(W/2)**2)
 p['rcontact_m']=rcontact
 p['kappa_rail']=p['kappa_cm']*(R/rcontact)**2
 p['a_ideal_m_s2']=accel(THETA,p['kappa_rail'])
 p['a_flat_m_s2']=accel(THETA,p['kappa_cm'])
 p['a_theta22_m_s2']=accel(22.,p['kappa_rail'])
 p['a_theta26_m_s2']=accel(26.,p['kappa_rail'])
 p['mu_min_static']=p['kappa_rail']/(1+p['kappa_rail'])*np.tan(ANG)
 p['t_90_pred_s']=np.sqrt(2*2.286/p['a_ideal_m_s2'])
 p['t_84_pred_s']=np.sqrt(2*(84*.0254)/p['a_ideal_m_s2'])

raw=pd.read_csv(ROOT/'datos/sharma_2026_original_transcripcion.csv')
assert len(raw)==159, len(raw)
assert set(raw.type.unique()) == set(PAR)
valid=raw[(raw.x_in>0)&raw.t_s.notna()].copy()
assert len(valid)==149, len(valid)
valid['a_geometrica_m_s2']=valid.type.map({n:p['a_ideal_m_s2'] for n,p in PAR.items()})
valid['t_fisico_pred_s']=np.sqrt(2*valid.x_m/valid.a_geometrica_m_s2)
valid['error_fisico_s']=valid.t_s-valid.t_fisico_pred_s
pred_rows=[]; summary=[]; pertrial=[]; bootstrap=[]; folds=[]
for name,p in PAR.items():
 d=valid[valid.type==name].copy()
 pred_m0=d.t_fisico_pred_s.to_numpy(); obs=d.t_s.to_numpy()
 rmse_m0=float(np.sqrt(np.mean((obs-pred_m0)**2)))
 folds_pred=[]; folds_err=[]
 for trial in sorted(d.trial.unique()):
  train=d[d.trial!=trial]; test=d[d.trial==trial]
  # Comparador flexible en C sqrt(s) ajustado SOLO a otros ensayos, NO es una predicción externa
  b_train=np.sqrt(train.x_m.to_numpy()); t_train=train.t_s.to_numpy()
  C=np.dot(b_train,t_train)/np.dot(b_train,b_train)
  t_hat=C*np.sqrt(test.x_m.to_numpy())
  cv_rmse=np.sqrt(np.mean((test.t_s.to_numpy()-t_hat)**2))
  rms_phys=np.sqrt(np.mean((test.t_s.to_numpy()-test.t_fisico_pred_s.to_numpy())**2))
  folds.append(dict(objeto=name,ensayo=int(trial),n=int(len(test)),rmse_fisico_s=float(rms_phys),rmse_galileo_C_calibrado_s=float(cv_rmse),C_calibrado_s_sqrt_m=float(C)))
  folds_pred.extend(zip(test.index.to_numpy().tolist(),t_hat.tolist()))
  t90=test[test.x_in==90]
  t84=test[test.x_in==84]
  pertrial.append(dict(objeto=name,ensayo=int(trial),n_puntos=int(len(test)),tiempo_84_s=float(t84.t_s.iloc[0]),prediccion_84_s=float(p['t_84_pred_s']),residuo_84_s=float(t84.t_s.iloc[0]-p['t_84_pred_s']),tiempo_90_s=float(t90.t_s.iloc[0]) if len(t90) else None,prediccion_90_s=float(p['t_90_pred_s']),residuo_90_s=float(t90.t_s.iloc[0]-p['t_90_pred_s']) if len(t90) else None))
  # parámetro de aceleración ajustado con toda la trayectoria, SOLO diagnóstico
  zz=np.sqrt(test.x_m.to_numpy()); C_ind=np.dot(zz,test.t_s.to_numpy())/np.dot(zz,zz)
  pertrial[-1]['a_ajustada_m_s2']=2/C_ind**2
  pertrial[-1]['mu_equiv_ajustado_a24']=(np.sin(ANG)- (1+p['kappa_rail'])*pertrial[-1]['a_ajustada_m_s2']/G)/np.cos(ANG)
 tmp=dict(folds_pred)
 d['t_galileo_cv_s']=d.index.map(tmp)
 d['error_galileo_cv_s']=d.t_s-d.t_galileo_cv_s
 cv_rmse=float(np.sqrt(np.mean(d.error_galileo_cv_s**2)))
 p['rmse_physico_s']=rmse_m0;p['rmse_galileo_cv_s']=cv_rmse
 p['a_obs_m_s2']=2/(np.dot(np.sqrt(d.x_m),d.t_s)/np.dot(np.sqrt(d.x_m),np.sqrt(d.x_m)))**2
 p['ratio_a_obs_vs_pred']=p['a_obs_m_s2']/p['a_ideal_m_s2']
 p['mu_equiv_24']=(np.sin(ANG)-(1+p['kappa_rail'])*p['a_obs_m_s2']/G)/np.cos(ANG)
 p['theta_equiv_sin_resistencia_cero_deg']=np.rad2deg(np.arcsin((1+p['kappa_rail'])*p['a_obs_m_s2']/G))
 d.to_csv(OUT/f'predicciones_{name}.csv',index=False)
 for xpos in [6,12,30,60,84,90]:
  z=d[d.x_in==xpos]
  if len(z)==0:continue
  pred_rows.append(dict(objeto=name,distancia_in=xpos,n=len(z),media_t_s=float(z.t_s.mean()),sd_t_s=float(z.t_s.std(ddof=1)) if len(z)>1 else np.nan,prediccion_no_fit_s=float(z.t_fisico_pred_s.iloc[0]),residuo_medio_s=float(z.error_fisico_s.mean()),error_modelo_s=float(np.sqrt(np.mean(z.error_fisico_s**2)))))
 # bootstrap agrupado en ensayo para RMSE ratio y media 84
 r_trial=np.array([u for u in pertrial if u['objeto']==name])
 dt84=np.array([r['residuo_84_s'] for r in pertrial if r['objeto']==name]); n=5
 rng=np.random.default_rng(20261027 if name=='beisbol' else 20261028)
 bs=rng.choice(dt84,size=(20000,len(dt84)),replace=True).mean(axis=1)
 p['t84_diff_mean_s']=float(dt84.mean())
 p['t84_diff_ci95percentile_s']=[float(x) for x in np.quantile(bs,[.025,.975])]
 p['t84_ratio_observed_expected']=float((p['t_84_pred_s']+dt84.mean())/p['t_84_pred_s'])
 p['n_90']=int(d[d.x_in==90].shape[0])
 p['media_90_obs_s']=float(d[d.x_in==90].t_s.mean())
 # t-student interval (n=5, conditional on setup fixed), not physical prediction interval
 from scipy.stats import t as tdist
 sem=float(dt84.std(ddof=1)/np.sqrt(len(dt84)))
 p['t84_diff_ci95_t_s']=[float(dt84.mean()+sgn*tdist.ppf(.975,df=4)*sem) for sgn in [-1,1]]
 summary.append(dict(objeto=name,registros=int(len(d)),ensayos=int(d.trial.nunique()),a_geometria_m_s2=p['a_ideal_m_s2'],a_observada_ajuste_m_s2=p['a_obs_m_s2'],rmse_fisico_milisegundos=1000*rmse_m0,rmse_calibrado_CV_milisegundos=1000*cv_rmse,media_t_84_s=float(p['t_84_pred_s']+dt84.mean()),pred_t_84_s=float(p['t_84_pred_s']),delta_84_s=float(dt84.mean()),intervalo_bootstrap_95_s=str(p['t84_diff_ci95percentile_s']),mu_equiv_a24=p['mu_equiv_24']))

pd.DataFrame(summary).to_csv(OUT/'resumen_modelos.csv',index=False)
pd.DataFrame(pertrial).to_csv(OUT/'residuos_por_recorrido.csv',index=False)
pd.DataFrame(pred_rows).to_csv(OUT/'resumen_por_distancia.csv',index=False)
pd.DataFrame(folds).to_csv(OUT/'cv_galileo_flexible_vs_ideal.csv',index=False)
# Sensibilidad HÍPOTESIS, no incertidumbre estimada experimentalmente
sensitivity=[]
for name,p in PAR.items():
 for th in [6,7,8,9,10,15,20,22,24,26,30]:
  a=accel(th,p['kappa_rail']);
  sensitivity.append(dict(objeto=name,angulo_hipotetico_deg=th,a_m_s2=a,tiempo_predicho_84_s=float(np.sqrt(2*.0254*84/a))))
 for k in [.4,2/3,p['kappa_rail']]:
  sensitivity.append(dict(objeto=name,angulo_hipotetico_deg=24,a_m_s2=accel(24,k),tiempo_predicho_84_s=float(np.sqrt(2*.0254*84/accel(24,k))),kappa_hipotetica=k))
pd.DataFrame(sensitivity).to_csv(OUT/'sensibilidad_geometria_angulo.csv',index=False)

# Cruce 2 objetos: calibrar theta efectivo en beisbol y verificar pingpong (no es externo)
abre=PAR['beisbol']['a_obs_m_s2']; areal=PAR['pingpong']['a_obs_m_s2']
sinth=abre*(1+PAR['beisbol']['kappa_rail'])/G
across=G*sinth/(1+PAR['pingpong']['kappa_rail'])
comparison=dict(theta_calibrado_con_beisbol_deg=float(np.rad2deg(np.arcsin(sinth))),a_predicho_ping_sin_ajustar_ping=float(across),a_ping_observado=float(areal),t84_ping_cruzado_s=float(np.sqrt(2*84*.0254/across)),t84_ping_observado_s=float(pd.DataFrame(pertrial).query('objeto == "pingpong"').tiempo_84_s.mean()),interpretacion='Comparador exploratorio; θ ajustado con otra pelota, no medición externa')
(OUT/'prediccion_cruzada.json').write_text(json.dumps(comparison,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# PLOS 2014: parametros obtenidos de 36 videos a 45 grados; valores angulares publicados derivados del modelo, NO VALIDACION INDEPENDIENTE.
p_m=.0302; p_R=.045; p_beta=1.77e-5; p_mu=2.2e-3; p_k=5/7
lam=p_k*p_beta/p_m
plos=[]
for deg,rep in [(30,3.21),(45,4.71),(60,5.90)]:
 theta=np.deg2rad(deg)
 a0=p_k*G*(np.sin(theta)-p_mu/p_R*np.cos(theta))
 def sx(t):
  z=lam*t
  # serie estable
  return a0*t*t*(.5-z/6+z*z/24-z**3/120+z**4/720) if abs(z)<1e-2 else a0/lam**2*(z+np.expm1(-z))
 t2=brentq(lambda x: sx(x)-2.1,.05,10)
 plos.append(dict(angulo_deg=deg,a_inicial_calculada_m_s2=float(a0),a_reportada_paper_m_s2=rep,diferencia_de_redondeo=float(a0-rep),beta_calibrada_45_kg_por_s=p_beta,mu_longitud_calibrada_45_m=p_mu,tiempo_modelado_2p1m_s=t2,origen_comparador='Aceleración del artículo calculada a partir del modelo; no observación independiente'))
pd.DataFrame(plos).to_csv(OUT/'plos2014_comprobacion_no_independiente.csv',index=False)
# Chequeos de ecuaciones y datos
assert all(r['residuo_84_s']>.55 for r in pertrial)
assert all(r['t84_diff_ci95percentile_s'][0]>.55 for r in PAR.values())
assert all(r['rmse_physico_s']>r['rmse_galileo_cv_s'] for r in PAR.values())
assert 10==len(pertrial)
assert PAR['pingpong']['n_90']==4
assert PAR['beisbol']['n_90']==5
# Datos: monotonicidad incompleta, medidas faltantes, validaciones
bad=[]
for (name,tr),r in raw.groupby(['type','trial']):
 r=r.sort_values('x_in');dif=r.t_s.diff()
 for ix in r.index[(dif<0)&dif.notna()]:
  bad.append(dict(objeto=name,ensayo=int(tr),x_in=int(r.loc[ix,'x_in']),tiempo_s=float(r.loc[ix,'t_s']),diferencia_con_anterior_s=float(dif.loc[ix])))
pd.DataFrame(bad).to_csv(OUT/'auditoria_tiempos.csv',index=False)
with open(OUT/'resultados.json','w',encoding='utf-8') as f: json.dump({'parameters':PAR,'summary':summary,'cross_object':comparison,'raw_n':int(len(raw)),'usable_n':int(len(valid)),'decreasing_time_steps':len(bad),'note':'Ningún parámetro de la predicción ideal se ajustó a tiempos de prueba. Los valores I/mR2 son hipótesis físicas, no mediciones independientes. Modelos de comparación sí calibran la aceleración.'},f,ensure_ascii=False,indent=2)
print('Parámetros y resultados:')
for nam,pa in PAR.items(): print(nam, json.dumps({k:pa[k] for k in ['a_ideal_m_s2','a_obs_m_s2','t_84_pred_s','t84_diff_mean_s','t84_diff_ci95percentile_s','rmse_physico_s','rmse_galileo_cv_s','mu_equiv_24','theta_equiv_sin_resistencia_cero_deg','n_90','media_90_obs_s']},ensure_ascii=False))
print('plos',plos)
print('auditoria',len(bad))
print('comparacion',comparison)
# FIGURAS DE AUTORIA Y RESPALDO EN DATOS
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10.2,'axes.spines.right':False,'axes.spines.top':False,'savefig.dpi':210})
for typ,label in [('beisbol','Béisbol'),('pingpong','Ping-pong')]:
 d=valid[valid.type==typ]
 means=d.groupby('x_m').t_s.agg(['mean','std','count']).reset_index()
 p=PAR[typ]
 plt.figure(figsize=(7.4,4.0));plt.errorbar(means.x_m,means['mean'],yerr=means['std'],fmt='o',ms=4,capsize=2,label='Media y desvío entre recorridos')
 XX=np.linspace(0,2.286,400)
 plt.plot(XX,np.sqrt(2*XX/p['a_ideal_m_s2']),lw=2,label='Predicción geométrica sin ajuste')
 plt.plot(XX,np.sqrt(2*XX/p['a_obs_m_s2']),ls='--',lw=1.8,label='Parábola ajustada a los mismos datos (diagnóstico)')
 plt.xlabel('Distancia a lo largo de la rampa (m)');plt.ylabel('Tiempo desde liberación (s)');plt.title(f'{label}: predicción física frente a mediciones publicadas');plt.legend(frameon=False,fontsize=8.3);plt.tight_layout();plt.savefig(FIG/f'01_trayectoria_{typ}.pdf');plt.savefig(FIG/f'01_trayectoria_{typ}.png');plt.close()
plt.figure(figsize=(7.5,3.9))
for typ,label in [('beisbol','Béisbol'),('pingpong','Ping-pong')]:
 d=valid[valid.type==typ].copy()
 means=d.groupby('x_m').error_fisico_s.agg(['mean','std']).reset_index()
 plt.errorbar(means.x_m,means['mean'],yerr=means['std'],fmt='o-',ms=3,lw=1.4,capsize=1.5,label=label)
plt.axhline(0,color='gray',lw=1,ls='--');plt.xlabel('Distancia por rampa (m)');plt.ylabel('t observado − t geométrico (s)');plt.title('El desfase acumulado no es constante en el recorrido');plt.legend(frameon=False);plt.tight_layout();plt.savefig(FIG/'02_residuos_por_distancia.pdf');plt.savefig(FIG/'02_residuos_por_distancia.png');plt.close()

dd=pd.DataFrame(folds)
plt.figure(figsize=(7.7,4.0))
xx=np.arange(len(dd)); bar_w=.35
plt.bar(xx-bar_w/2,1000*dd.rmse_fisico_s,width=bar_w,label='Ideal geométrico, sin ajuste')
plt.bar(xx+bar_w/2,1000*dd.rmse_galileo_C_calibrado_s,width=bar_w,label='Galileo, constante ajustada en otros 4 recorridos')
plt.xticks(xx,[r.objeto[:1].upper()+str(r.ensayo) for _,r in dd.iterrows()]);plt.ylabel('RMSE en ensayo independiente (ms)');plt.title('Diez liberaciones: coste del desajuste de escala');plt.legend(frameon=False,fontsize=8.3);plt.tight_layout();plt.savefig(FIG/'03_errores_ensayo.pdf');plt.savefig(FIG/'03_errores_ensayo.png');plt.close()
plt.figure(figsize=(7.5,4.0))
anglegrid=np.linspace(6,30,240)
for typ,label in [('beisbol','Béisbol'),('pingpong','Ping-pong')]:
 p=PAR[typ]; mu=(np.sin(np.deg2rad(anglegrid))-(1+p['kappa_rail'])*p['a_obs_m_s2']/G)/np.cos(np.deg2rad(anglegrid))
 plt.plot(anglegrid,mu,label=label)
plt.axvline(24,ls='--',lw=1.2,color='gray',label='Ángulo publicado (24°)')
plt.axhline(0,color='gray',lw=.8)
plt.xlim(6,30);plt.ylim(-.06,.40);plt.xlabel('Ángulo supuesto (grados)');plt.ylabel(r'Resistencia equivalente $F_\ell/(mg\cos\theta)$');plt.title('Infinitas combinaciones de ángulo y pérdidas explican la escala');plt.legend(frameon=False);plt.tight_layout();plt.savefig(FIG/'04_no_identificabilidad.pdf');plt.savefig(FIG/'04_no_identificabilidad.png');plt.close()
plt.figure(figsize=(6.8,4.0))
pp=pd.DataFrame(plos)
plt.plot(np.linspace(28,62,150),[p_k*G*(np.sin(np.deg2rad(deg))-p_mu/p_R*np.cos(np.deg2rad(deg))) for deg in np.linspace(28,62,150)],label='Ecuación con coeficientes calibrados a 45°')
plt.plot(pp.angulo_deg,pp.a_reportada_paper_m_s2,'x',markersize=8,label='Aceleraciones publicadas derivadas del modelo')
plt.xlabel('Ángulo de rampa (grados)');plt.ylabel('Aceleración inicial (m/s²)');plt.title('Auditoría de circularidad: La Scaleia y col. (2014)');plt.legend(frameon=False,fontsize=7.9);plt.tight_layout();plt.savefig(FIG/'05_calibracion_2014.pdf');plt.savefig(FIG/'05_calibracion_2014.png');plt.close()
