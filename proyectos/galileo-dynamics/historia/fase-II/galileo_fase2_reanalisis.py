#!/usr/bin/env python3
"""Fase II: auditoria cientifica de registros REALES, sin generar datos experimentales.

Fuente: Sharma, DeMairo y Liddawi (2026), DOI 10.64804/yzsmqz88
CSV originales transcritos en galileo_2026_datos_originales_transcritos.csv
Paper Rome Tre: Satta et al. (2026), DOI 10.21014/actaimeko.v15i3.2316
- los 3 registros Rome Tre solo son medias PUBLICADAS; no se conocen eventos ni CSV individuales.
- 5 recorridos por pelota. Las filas por distancia de un recorrido NO son independientes.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.stats import t as student_t
import json

OUT=Path(__file__).resolve().parent
RAW=OUT/'galileo_2026_datos_originales_transcritos.csv'
if not RAW.exists():
    raise FileNotFoundError('Se necesita el CSV de fuente; no se fabrican datos.')
df=pd.read_csv(RAW)
assert set(df.columns)=={'type','trial','x_in','x_m','t_s'}
df=df[df.x_m>0].dropna(subset=['t_s']).copy()
assert len(df)==149 and set(df['type'])=={'beisbol','pingpong'}

# Ajuste en el tiempo observado, a posicion nominal en la rampa. No usar OLS x~t^2
# si la incertidumbre dominante es de tiempo en lugar de espacio.
def fit(name,x,y):
    root=np.sqrt(x)
    if name=='Galileo':
        c=(root@y)/(root@root)
        return {'coef':float(c),'a':float(2/c**2)},lambda z: c*np.sqrt(z)
    if name=='Correccion_curvatura':
        A=np.array([root,x]).T
        c,d=np.linalg.lstsq(A,y,rcond=None)[0]
        return {'coef':float(c),'coef_cuadratico_t':float(d),'a_local':float(2/c**2)},lambda z:c*np.sqrt(z)+d*z
    if name=='Calibracion_espacial':
        # Modelo diagnostico: t = c sqrt(x) + d x^(3/2). Puede representar
        # error de escala no uniforme. No prueba que haya ocurrido.
        A=np.array([root,x*root]).T
        c,d=np.linalg.lstsq(A,y,rcond=None)[0]
        return {'coef':float(c),'coef_escala':float(d)},lambda z:c*np.sqrt(z)+d*z**1.5
    if name=='Velocidad_inicial':
        c=(root@y)/(root@root);a0=2/c**2
        def f(par,s):
            a,v=par
            return 2*s/(v+np.sqrt(v*v+2*a*s))
        res=least_squares(lambda p:f(p,x)-y,x0=[a0,.03],bounds=([1e-4,0],[25,2.]),max_nfev=3000)
        a,v=map(float,res.x)
        return {'a':a,'v0':v},lambda z:f([a,v],np.asarray(z))
    raise ValueError(name)

names=['Galileo','Correccion_curvatura','Calibracion_espacial','Velocidad_inicial']
rows=[]; trial_rows=[]; predictions=[]
for obj,g in df.groupby('type'):
    x=g.x_m.to_numpy(); y=g.t_s.to_numpy(); grp=g.trial.to_numpy()
    for name in names:
        pars,pred=fit(name,x,y)
        yh=pred(x); cv=np.full(len(y),np.nan)
        for tr in sorted(np.unique(grp)):
            pars_t, func=fit(name,x[grp!=tr],y[grp!=tr])
            cv[grp==tr]=func(x[grp==tr])
        # Extrapolar desde primeras 60in a ultimas 30in (complemento espacial)
        train=g.x_in.to_numpy()<=60
        pars_p, func_p=fit(name,x[train],y[train])
        extrap_rmse=np.sqrt(np.mean((y[~train]-func_p(x[~train]))**2))
        rows.append({'objeto':obj,'modelo':name,'n':len(y),'rmse_ajuste_ms':float(np.sqrt(np.mean((y-yh)**2))*1000),'rmse_cv_ensayos_ms':float(np.sqrt(np.mean((y-cv)**2))*1000),'rmse_extrapolacion_ultimas_30in_ms':float(extrap_rmse*1000),'parametros':json.dumps(pars,ensure_ascii=False)})
        for tr in sorted(np.unique(grp)):
            ind=grp==tr
            trial_rows.append({'objeto':obj,'modelo':name,'ensayo':int(tr),'rmse_test_ms':float(np.sqrt(np.mean((y[ind]-cv[ind])**2))*1000),'error_medio_test_ms':float(np.mean(y[ind]-cv[ind])*1000)})
        for j,k in enumerate(g.index):
            predictions.append({'objeto':obj,'ensayo':int(grp[j]),'x_in':float(g.loc[k,'x_in']),'t_observado':float(y[j]),'modelo':name,'t_ajustado':float(yh[j]),'t_cv':float(cv[j]),'residuo_cv':float(y[j]-cv[j])})

# Sensibilidad del exponente de la potencia con tramo inicial excluido
power_rows=[]
for obj,g in df.groupby('type'):
    for start in [0,6,12,18,24,30]:
        h=g[g.x_in>start]
        x=h.x_m.to_numpy();y=h.t_s.to_numpy()
        ref=fit('Galileo',x,y)[0]
        q=least_squares(lambda z:z[0]*x**z[1]-y,[float(np.mean(y/np.sqrt(x))),.5],bounds=([1e-5,.1],[10,1.5])).x
        power_rows.append({'objeto':obj,'excluidos_hasta_pulg':start,'n':len(h),'exponente_s_vs_t':float(1/q[1]),'a_galileo_m_s2':ref['a']})

# Por grupo experimental, no por miles de filas pseudoindependientes.
pertrial=[]
for (obj,tr),g in df.groupby(['type','trial']):
    x=g.x_m.to_numpy();y=g.t_s.to_numpy()
    pa,_=fit('Galileo',x,y)
    pc,_=fit('Correccion_curvatura',x,y)
    pertrial.append({'objeto':obj,'ensayo':int(tr),'n':len(g),'aceleracion_galileo_m_s2':pa['a'],'coef_no_cuadratico_d_s_por_m':pc['coef_cuadratico_t'],'observado_90in_s':float(g[g.x_in==90].t_s.iloc[0]) if any(g.x_in==90) else None})

# Reproducibilidad forma: signo y cambio CV vs modelo base por trayectoria
summary=[]
for obj in ['beisbol','pingpong']:
    a=pd.DataFrame(trial_rows); a=a[a.objeto==obj]
    wide=a.pivot(index='ensayo',columns='modelo',values='rmse_test_ms')
    delta=(wide['Correccion_curvatura']-wide['Galileo']).to_numpy()
    # intervalo aproximado con solo 5 trayectorias; informativo, NO una prueba definitiva
    mu=np.mean(delta);se=np.std(delta,ddof=1)/np.sqrt(len(delta))
    tcrit=student_t.ppf(.975,df=len(delta)-1)
    summary.append({'objeto':obj,'n_ensayos':len(delta),'mejora_media_rmse_test_ms':float(-mu),'IC95_media_mejora_ms':list(map(float,(-mu-tcrit*se,-mu+tcrit*se))),'ensayos_mejora':int(sum(delta<0)),'ensayos_empeora':int(sum(delta>0))})

# Modelo mecanico: incertidumbre de geometria: sobre plano plano vs sobre dos bordes.
# Para el caso de dos bordes separados w: radio efectivo de rodadura r_c=sqrt(R^2-(w/2)^2).
# Usar kappa=I/(m R^2). Ping-pong es aproximadamente cascaron hueco (2/3), no macizo (2/5).
g=9.81;theta=24;w=.02
geometry=[]
for obj,rad,kappa,desc in [('beisbol',.073/2,.4,'aproximacion esfera maciza'),('pingpong',.04/2,2/3,'aproximacion cáscara delgada')]:
    acc=float(pd.DataFrame(pertrial).query('objeto==@obj').aceleracion_galileo_m_s2.mean())
    # Preferir el ajuste conjunto para comparar con resultados previos (no media ensayo), se recalcula.
    h=df[df.type==obj]; acc=fit('Galileo',h.x_m.to_numpy(),h.t_s.to_numpy())[0]['a']
    for track in ['contacto_plano','dos_bordes_hipoteticos']:
        rc=rad if track=='contacto_plano' else np.sqrt(rad*rad-(w/2)**2)
        betae=kappa*rad*rad/(rc*rc)
        atheory=g*np.sin(np.deg2rad(theta))/(1+betae)
        mu_equiv=(g*np.sin(np.deg2rad(theta))-(1+betae)*acc)/(g*np.cos(np.deg2rad(theta)))
        effangle=np.rad2deg(np.arcsin(np.clip(acc*(1+betae)/g,-1,1)))
        geometry.append({'objeto':obj,'supuesto':track,'kappa':kappa,'radio_m':rad,'radio_contacto_efectivo_m':rc,'beta_efectiva':betae,'a_teorica_sin_perdidas_m_s2':atheory,'a_observada_m_s2':acc,'ratio_observada_esperada':acc/atheory,'angulo_equiv_sin_perdidas_grados':effangle,'perdida_equivalente_mu':mu_equiv,'aclaracion':'Parametros inferidos condicionales, no mediciones de rozamiento ni de angulo'})

# Auditoria externa: tres medias publicadas por Satta et al. 2026;
# SOLO si representan tiempos acumulados con el mismo origen.
rome_s=np.array([.33,.55,.77]);rome_t=np.array([.579,.600,.606]);
rome_vel=np.diff(rome_s)/np.diff(rome_t)
a_needed=(rome_vel[1]-rome_vel[0])/((rome_t[2]-rome_t[0])/2)
coef=np.polyfit(rome_t**2,rome_s,1)
r2=1-np.sum((rome_s-np.polyval(coef,rome_t**2))**2)/np.sum((rome_s-np.mean(rome_s))**2)
rome={'posiciones_m':rome_s.tolist(),'medias_s':rome_t.tolist(),'velocidades_promedio_tramos_m_s':rome_vel.tolist(),'a_requerida_para_interpolar_ambos_tramos_m_s2':float(a_needed),'relacion_a_g':float(a_needed/g),'ajuste_libre_s_vs_t2_pendiente':float(coef[0]),'intercepto_m':float(coef[1]),'r2':float(r2),'supuesto_critico':'Que los 3 tiempos sean marcas de un mismo reloj con origen comun en la liberacion. No verificado; no es contraste mecanico si son tiempos de intervalos separados.'}

results=pd.DataFrame(rows);trials=pd.DataFrame(trial_rows);predict=pd.DataFrame(predictions)
results.to_csv(OUT/'galileo_fase2_modelos.csv',index=False)
trials.to_csv(OUT/'galileo_fase2_errores_por_ensayo.csv',index=False)
predict.to_csv(OUT/'galileo_fase2_predicciones.csv',index=False)
pd.DataFrame(power_rows).to_csv(OUT/'galileo_fase2_sensibilidad_exponente.csv',index=False)
pd.DataFrame(pertrial).to_csv(OUT/'galileo_fase2_aceleracion_por_ensayo.csv',index=False)
pd.DataFrame(geometry).to_csv(OUT/'galileo_fase2_mecanica_canaleta.csv',index=False)
all_summary={'modelos':results.to_dict('records'),'comparacion_dos_modelos':summary,'rome':rome,'por_ensayo':pertrial,'geometria':geometry,'sensibilidad':power_rows}
(OUT/'galileo_fase2_resultados.json').write_text(json.dumps(all_summary,ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__':
    print('MODELOS');print(results[['objeto','modelo','rmse_cv_ensayos_ms','rmse_extrapolacion_ultimas_30in_ms','parametros']].to_string(index=False));print('POR TRAYECTORIA');print(pd.DataFrame(pertrial).to_string(index=False));print('DELTA');print(summary);print('GEOMETRIA');print(pd.DataFrame(geometry).to_string(index=False));print('SENSIBILIDAD');print(pd.DataFrame(power_rows).to_string(index=False));print('ROME');print(rome)
