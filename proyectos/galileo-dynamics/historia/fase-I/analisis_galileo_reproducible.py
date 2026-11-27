#!/usr/bin/env python3
"""Investigacion reproducible basada en observaciones publicadas; sin datos simulados.
Fuentes: https://github.com/devangel77b/427bdemairo-lab1/tree/main/figures
         https://jse.amstat.org/v3n1/datasets.dickey.html
Modelo estimado en dominio t(x), porque x es marca experimental fija.
"""
from io import StringIO
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.special import lambertw

OUT=Path(__file__).resolve().parent
INCH=.0254
RAW_BASEBALL='''Distance (in),Trial 1 (s),Trial 2 (s),Trial 3 (s),Trial 4 (s),Trial 5 (s)
0,0.0,0.0,0.0,0.0,0.0
6,0.738,0.673,0.667,0.741,0.665
12,0.929,0.926,0.909,0.924,0.948
18,0.939,0.974,0.943,0.928,0.985
24,1.125,1.068,1.049,1.121,1.024
30,1.228,1.215,1.203,1.244,1.251
36,1.392,1.361,1.332,1.387,1.452
42,1.553,1.497,1.481,1.562,1.561
48,1.681,1.628,1.642,1.703,1.672
54,1.783,1.745,1.761,1.789,1.787
60,1.875,1.846,1.823,1.901,1.89
66,1.951,1.926,1.938,1.974,1.964
72,2.035,2.006,2.018,2.061,2.055
78,2.119,2.091,2.102,2.141,2.139
84,2.192,2.161,2.174,2.226,2.208
90,2.251,2.217,2.231,2.272,2.258
'''
RAW_PONG='''Distance (in),Trial 1 (s),Trial 2 (s),Trial 3 (s),Trial 4 (s),Trial 5 (s)
0,0.0,0.0,0.0,0.0,0.0
6,0.46,0.66,0.56,0.84,1.12
12,0.85,0.93,0.97,1.03,1.22
18,0.97,0.9,1.0,1.19,1.34
24,1.13,1.12,1.28,1.28,1.22
30,1.15,1.28,1.44,1.44,1.5
36,1.34,1.5,1.47,1.56,1.69
42,1.62,1.56,1.69,1.65,1.69
48,1.87,1.75,1.72,1.81,1.88
54,1.78,1.75,1.84,1.88,2.0
60,1.87,1.84,1.75,1.88,2.0
66,1.97,2.03,1.97,2.03,2.19
72,2.16,2.06,1.97,2.15,2.15
78,2.0,2.16,2.22,2.13,2.31
84,2.19,2.25,2.28,2.38,2.47
90,,2.28,2.31,2.47,2.41
'''

def melt_csv(txt, kind):
    df=pd.read_csv(StringIO(txt))
    df=df.melt(id_vars=['Distance (in)'],var_name='trial',value_name='t_s').dropna()
    df['trial']=df['trial'].str.extract(r'(\d+)').astype(int)
    df['x_in']=df['Distance (in)']
    df['x_m']=df['x_in']*INCH
    df['type']=kind
    return df[['type','trial','x_in','x_m','t_s']]

all_data=pd.concat([melt_csv(RAW_BASEBALL,'beisbol'),melt_csv(RAW_PONG,'pingpong')],ignore_index=True)
all_data.to_csv(OUT/'galileo_2026_datos_originales_transcritos.csv',index=False,float_format='%.6f')
data=all_data[all_data.x_m>0].copy()

# Detectar incumplimientos de t(x) monotono por trayectoria
anomalies=[]
for (typ,trial),g in all_data.groupby(['type','trial']):
    g=g.sort_values('x_m')
    for idx in range(1,len(g)):
        a,b=g.iloc[idx-1],g.iloc[idx]
        if b.t_s<a.t_s:
            anomalies.append({'tipo':typ,'ensayo':int(trial),'desde_pulg':float(a.x_in),'hasta_pulg':float(b.x_in),'t_inicial_s':float(a.t_s),'t_final_s':float(b.t_s),'retroceso_s':float(a.t_s-b.t_s)})
pd.DataFrame(anomalies).to_csv(OUT/'galileo_2026_auditoria_inconsistencias.csv',index=False)

# Tiempo invertido de la solucion de aceleracion con arrastre lineal.
def t_drag(s,a,lam):
    s=np.asarray(s,dtype=float)
    if lam<1e-4:
        q=np.sqrt(2*s/a)
        return q + lam*q*q/6 # expansion de orden 1
    w=1.+lam**2*s/a
    z=w+np.real(lambertw(-np.exp(-w),k=0))
    return np.maximum(0.,z/lam)

def t_cosh(s,a,k):
    s=np.asarray(s,dtype=float)
    if k < 1e-4: return np.sqrt(2*s/a)
    return np.arccosh(1+k*k*s/a)/k

def fit_model(name,x,y):
    sq=np.sqrt(x)
    beta=max(np.dot(y,sq)/np.dot(sq,sq),0.01)
    a0=2/(beta*beta)
    if name=='Galileo':
        return dict(param={'a_m_s2':float(a0)},predict=lambda z:np.sqrt(2*z/a0),k=1)
    if name=='Galileo + desfase':
        Z=np.column_stack([np.ones_like(x),sq]); b=np.linalg.lstsq(Z,y,rcond=None)[0]
        tau,c=map(float,b)
        c=max(c,0.01)
        return dict(param={'tau_s':tau,'a_m_s2':2/(c*c)},predict=lambda z:tau+c*np.sqrt(z),k=2)
    if name=='Potencia libre':
        res=least_squares(lambda p:p[0]*x**p[1]-y,[beta,.5],bounds=([1e-6,.15],[100,1.5]),max_nfev=1000)
        b,q=map(float,res.x)
        return dict(param={'coef_c':b,'exponente_t_s':q,'exponente_s_t':1/q},predict=lambda z:b*z**q,k=2)
    if name=='Arrastre lineal':
        res=least_squares(lambda p:t_drag(x,*p)-y,[a0,.05],bounds=([1e-3,0],[25,8]),max_nfev=1000,xtol=1e-11)
        a,lam=map(float,res.x)
        return dict(param={'a0_m_s2':a,'lambda_s_inv':lam},predict=lambda z:t_drag(z,a,lam),k=2)
    if name=='Cosh':
        res=least_squares(lambda p:t_cosh(x,*p)-y,[a0,.05],bounds=([1e-3,0],[25,8]),max_nfev=1000)
        a,k=map(float,res.x)
        return dict(param={'a0_m_s2':a,'k_s_inv':k},predict=lambda z:t_cosh(z,a,k),k=2)
    if name=='Arrastre + desfase':
        res=least_squares(lambda p:p[0]+t_drag(x,p[1],p[2])-y,[0,a0,.05],bounds=([-1,1e-3,0],[1,25,8]),max_nfev=1000)
        tau,a,lam=map(float,res.x)
        return dict(param={'tau_s':tau,'a0_m_s2':a,'lambda_s_inv':lam},predict=lambda z:tau+t_drag(z,a,lam),k=3)
    raise ValueError(name)

models=['Galileo','Galileo + desfase','Potencia libre','Arrastre lineal','Cosh','Arrastre + desfase']
results=[]
preds=[]
for typ,g in data.groupby('type'):
    x=g.x_m.to_numpy(float); y=g.t_s.to_numpy(float)
    for name in models:
        fit=fit_model(name,x,y)
        yh=fit['predict'](x)
        rmse=float(np.sqrt(np.mean((y-yh)**2)))
        residual=float(np.sqrt(np.sum((y-yh)**2)))
        # LOO por trayectoria: se retiene ensayo completo
        cvpred=np.full(len(g),np.nan)
        for trial in sorted(g.trial.unique()):
            te=g.trial.to_numpy()==trial; tr=~te
            fitted=fit_model(name,x[tr],y[tr])
            cvpred[te]=fitted['predict'](x[te])
        cv_rmse=float(np.sqrt(np.mean((y-cvpred)**2)))
        # extrapolacion por espacio, 60 in max en entrenamiento
        tr=g.x_in.to_numpy()<=60
        te=~tr
        fitted=fit_model(name,x[tr],y[tr])
        extrap_rmse=float(np.sqrt(np.mean((y[te]-fitted['predict'](x[te]))**2)))
        results.append({'tipo':typ,'modelo':name,'n_obs':len(g),'parametros':json.dumps(fit['param'],ensure_ascii=False), 'rmse_ajuste_s':rmse,'rmse_cv_ensayos_s':cv_rmse,'rmse_extrap_66_90_in_s':extrap_rmse,'numero_parametros':fit['k']})
        for j,(_,row) in enumerate(g.iterrows()):
            preds.append({'tipo':typ,'modelo':name,'ensayo':int(row.trial),'distancia_m':float(row.x_m),'tiempo_observado_s':float(row.t_s),'tiempo_estimado_s':float(yh[j]),'tiempo_cv_s':float(cvpred[j])})
results=pd.DataFrame(results)
results.to_csv(OUT/'galileo_2026_comparacion_modelos.csv',index=False)
pd.DataFrame(preds).to_csv(OUT/'galileo_2026_predicciones_ajuste_y_cv.csv',index=False)

# Galileo historico (fuente editorial de NC State), s/rampa y c/plataforma.
shelf=pd.DataFrame({'H_punti':[1000,828,800,600,300],'D_punti':[1500,1340,1328,1172,800]})
ramp=pd.DataFrame({'H_punti':[1000,800,600,450,300,200,100],'D_punti':[573,534,495,451,395,337,253]})
shelf['configuracion']='plataforma_horizontal'
ramp['configuracion']='rampa_sin_plataforma'
historic=pd.concat([shelf,ramp],ignore_index=True)
historic.to_csv(OUT/'galileo_datos_historicos_12_puntos.csv',index=False)

def fit_hist(name,H,D):
    if name=='Raiz de altura':
        z=np.sqrt(H); c=np.dot(D,z)/np.dot(z,z);return [c],lambda H:c*np.sqrt(H)
    if name=='Raiz + intercepto':
        b=np.linalg.lstsq(np.column_stack([np.sqrt(H),np.ones_like(H)]),D,rcond=None)[0]
        return b.tolist(),lambda H:b[0]*np.sqrt(H)+b[1]
    if name=='Potencia libre':
        r=least_squares(lambda p:p[0]*H**p[1]-D,[45,.5],bounds=([1e-8,.05],[10000,2]),max_nfev=3000)
        c,q=r.x; return r.x.tolist(),lambda H:c*H**q
    if name=='Rampa geometrica':
        def pred(H,A,B):
            return 2*H/(np.sqrt(B*B*H*H+4*A*H)+B*H)
        r=least_squares(lambda p:pred(H,*p)-D,[.001,.001],bounds=([1e-10,0],[10,.004]),max_nfev=3000)
        A,B=r.x; return r.x.tolist(),lambda H:pred(H,A,B)
    raise ValueError(name)

hresults=[]
for label,ds in [('plataforma',shelf),('sin_plataforma',ramp)]:
    H=ds.H_punti.to_numpy(float); D=ds.D_punti.to_numpy(float)
    choices=['Raiz de altura','Raiz + intercepto','Potencia libre'] + (['Rampa geometrica'] if label=='sin_plataforma' else [])
    for name in choices:
        params,pred=fit_hist(name,H,D)
        rmse=float(np.sqrt(np.mean((D-pred(H))**2)))
        loo=[]
        for i in range(len(H)):
            tr=np.arange(len(H))!=i; fitted=fit_hist(name,H[tr],D[tr])[1];loo.append(D[i]-fitted(np.array([H[i]]))[0])
        hresults.append({'configuracion':label,'modelo':name,'parametros':str(params),'rmse_punti':rmse,'rmse_cv_LOO_punti':float(np.sqrt(np.mean(np.square(loo))))})
hresults=pd.DataFrame(hresults)
hresults.to_csv(OUT/'galileo_historico_comparacion_modelos.csv',index=False)

# Auditoria estatistica adicional 2026 Rome Tre resumen publicado
rome=pd.DataFrame({'s_m':[.33,.55,.77],'t_promedio_s':[.579,.600,.606],'error_t_publicado_s':[.001,.001,.001]})
rome['a_implicita_desde_reposo_m_s2']=2*rome.s_m/rome.t_promedio_s**2
rome['s_div_t2']=rome.s_m/rome.t_promedio_s**2
rome.to_csv(OUT/'galileo_rome_tre_2026_medias_publicadas.csv',index=False)

# Aspectos fisicos del experimento moderno: aceleracion esperada 24 grados
expected=5/7*9.81*np.sin(np.deg2rad(24))

summary={'n_moderno_total_con_ceros':len(all_data),'n_moderno_no_cero':len(data),'inconsistencias_monotonia':len(anomalies),'inconsistencias_detalle':anomalies,'aceleracion_ideal_esfera_maciza_24_grados_m_s2':float(expected), 'tiempos_90_pulg_por_objeto':all_data[all_data.x_in==90].groupby('type').t_s.agg(['mean','count','std']).to_dict('index'), 'modern_models':results.to_dict('records'),'historic_models':hresults.to_dict('records'),'rome_s_div_t2':rome['s_div_t2'].tolist()}
with open(OUT/'galileo_resultados_resumen.json','w',encoding='utf8') as f:json.dump(summary,f,ensure_ascii=False,indent=2)

if __name__=='__main__':
    print('DATOS',len(all_data),'sin cero',len(data),'anomalias',len(anomalies))
    print(pd.DataFrame(anomalies).to_string(index=False))
    print('MODELOS modernos \n',results[['tipo','modelo','rmse_ajuste_s','rmse_cv_ensayos_s','rmse_extrap_66_90_in_s','parametros']].to_string(index=False))
    print('MODELOS historicos \n',hresults.to_string(index=False))
    print('ROMA \n',rome.to_string(index=False))
    print('ESP 24',expected)
    print('TIEMPOS 90 \n',all_data[all_data.x_in==90].groupby('type').t_s.agg(['mean','count','std']))
