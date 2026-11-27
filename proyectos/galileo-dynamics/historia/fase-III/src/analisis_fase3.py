#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fase III: unificación físicamente motivada y validación sin fugas por ensayo.
DATOS REALES (no sintéticos): Sharma et al. 2026 (CSV ya transcrito en Fase II)
y Settle 1961 (tabla secundaria en Harvard Project Physics).
Las formas matemáticas modeladas son deducciones analíticas, no experimentos nuevos.
"""
from pathlib import Path
import json, sys
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar, least_squares
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator

HERE=Path(__file__).resolve().parents[1]
DATA=HERE/'datos'; FIG=HERE/'figuras'; TAB=HERE/'tablas';FIG.mkdir(exist_ok=True);TAB.mkdir(exist_ok=True)
SOURCE=DATA/'sharma_2026_149_mediciones.csv'
SETTLE=DATA/'settle1961_project_physics_tabla.csv'
for p in [SOURCE,SETTLE]:
    if not p.exists():raise FileNotFoundError(str(p))
raw=pd.read_csv(SOURCE)
assert set(['type','trial','x_in','x_m','t_s']).issubset(raw.columns)
d=raw[(raw.x_m>0)&(~raw.t_s.isna())].copy()
assert len(d)==149

# Valores analíticos: t=C sqrt(s) Q(eta s); eta=0 => Galileo exacto
# Drag lineal: y - 1 + exp(-y) = eta*s, y=bt, C=sqrt(2/a0), eta=b^2/a0.
# Drag cuadrático: y=arccosh(exp(eta*s)); y=t sqrt(a0*eta), eta=c2.
def q_lin(z):
    z=np.asarray(z,float)
    out=np.ones_like(z)
    mask=z>1e-12
    zz=z[mask]
    if zz.size:
        u=np.sqrt(2*zz)+zz/3
        for _ in range(30):
            eu=-np.expm1(-u)  # 1-exp(-u)
            h=u-eu-zz
            update=h/np.maximum(eu,1e-14)
            u=np.maximum(1e-14,u-update)
            if np.max(abs(update))<1e-12: break
        out[mask]=u/np.sqrt(2*zz)
    # Numerical precision near 0; asymptotic q=1+sqrt(z/2)/3+O(z)
    small=(z>0)&(z<=1e-12)
    out[small]=1+np.sqrt(z[small]/2)/3
    return out

def q_quad(z):
    z=np.asarray(z,float)
    out=np.ones_like(z)
    mask=z>1e-8
    zz=z[mask]
    out[mask]=np.arccosh(np.exp(zz))/np.sqrt(2*zz)
    if np.any(~mask):
        zz=z[~mask]
        out[~mask]=1 + zz/6 + zz**2/120
    return out

def eval_basis(kind,x,eta=0):
    x=np.asarray(x,float)
    if kind in ('galileo','reloj'):
        return np.sqrt(x)
    if kind=='lineal':return np.sqrt(x)*q_lin(eta*x)
    if kind=='cuadratico':return np.sqrt(x)*q_quad(eta*x)
    if kind=='potencia':return x**eta
    raise ValueError(kind)

MODELS=['galileo','reloj','potencia','lineal','cuadratico']
LAB={'galileo':'Galileo (1 parámetro)','reloj':'Galileo + desfase','potencia':'Potencia libre','lineal':'Arrastre lineal (Lambert W)','cuadratico':'Arrastre cuadrático (log cosh)'}

def fit(kind,x,y):
    x=np.asarray(x,float); y=np.asarray(y,float)
    if kind=='reloj':
        A=np.column_stack([np.sqrt(x),np.ones(len(x))]); c,t0=np.linalg.lstsq(A,y,rcond=None)[0]
        return {'C':float(c),'t0':float(t0),'a0':float(2/c**2)},lambda z: c*np.sqrt(np.asarray(z))+t0
    if kind=='galileo':
        f=np.sqrt(x);c=float(f@y/(f@f))
        return {'C':c,'a0':float(2/c**2)},lambda z: c*np.sqrt(np.asarray(z))
    if kind in ['lineal','cuadratico','potencia']:
        bound=(0,3.0) if kind in ['lineal','cuadratico'] else (0.3,0.8)
        def fval(eta, need=False):
            phi=eval_basis(kind,x,eta)
            c=float(phi@y/(phi@phi));return np.sum((y-c*phi)**2) if not need else (c,phi)
        r=minimize_scalar(fval,method='bounded',bounds=bound,options={'xatol':1e-8})
        candidates=[(float(z),fval(float(z))) for z in [bound[0],float(r.x),bound[1]]]
        eta=min(candidates,key=lambda x:x[1])[0]
        c,_=fval(eta,True)
        if kind=='potencia':
            pars={'C':c,'q_in_t_x':eta,'p_in_x_t':1/eta}
        else:
            a=2/c**2
            pars={'C':c,'eta_1_per_m':eta,'a0':a}
            if kind=='lineal':pars['b_1_per_s']=float(np.sqrt(a*eta))
            else:pars['c_1_per_m']=eta
        return pars,lambda z:c*eval_basis(kind,np.asarray(z),eta)
    raise ValueError(kind)

rows=[];cvpred=[];outcomes=[]; param_by_trial=[]
for obj,g in d.groupby('type'):
    x=g.x_m.to_numpy();y=g.t_s.to_numpy();run=g.trial.to_numpy()
    for model in MODELS:
        par,predict=fit(model,x,y)
        yp=predict(x)
        cv=np.full(len(y),np.nan)
        for runid in sorted(np.unique(run)):
            p,fp=fit(model,x[run!=runid],y[run!=runid]); cv[run==runid]=fp(x[run==runid]);
            ix=run==runid
            r=y[ix]-cv[ix]
            outcomes.append({'objeto':obj,'modelo':model,'ensayo':int(runid),'n':int(ix.sum()),'rmse_cv_ms':1000*np.sqrt(np.mean(r**2)),'mse_cv_s2':np.mean(r*r),'sesgo_ms':1000*np.mean(r)})
        train=g.x_in.to_numpy()<=60
        _,ff=fit(model,x[train],y[train])
        extrap=ff(x[~train]);res=y[~train]-extrap
        rows.append({'objeto':obj,'modelo':model,'n_mediciones':len(y),'n_ensayos':len(np.unique(run)),'rmse_ajuste_ms':1000*np.sqrt(np.mean((y-yp)**2)),'rmse_cv_ensayos_ms':1000*np.sqrt(np.mean((y-cv)**2)),'rmse_ultima_tercera_parte_ms':1000*np.sqrt(np.mean(res**2)),'parametros_json':json.dumps(par,ensure_ascii=False)})
        for i in range(len(x)):
            cvpred.append({'objeto':obj,'ensayo':int(run[i]),'x_m':x[i],'x_in':x[i]/.0254,'t_obs_s':y[i],'modelo':model,'t_ajuste_s':yp[i],'t_prediccion_ensayo_fuera_s':cv[i],'residuo_cv_s':y[i]-cv[i]})
    for runid,sub in g.groupby('trial'):
        for m in ['galileo','potencia','lineal','cuadratico']:
            par,_=fit(m,sub.x_m,sub.t_s)
            param_by_trial.append({'objeto':obj,'ensayo':runid,'modelo':m,**par})

results=pd.DataFrame(rows);results.to_csv(TAB/'modelos_validacion.csv',index=False)
cvp=pd.DataFrame(cvpred);cvp.to_csv(TAB/'predicciones_todas.csv',index=False)
outcome=pd.DataFrame(outcomes);outcome.to_csv(TAB/'errores_por_ensayo.csv',index=False)
pd.DataFrame(param_by_trial).to_csv(TAB/'parametros_ensayo_individual.csv',index=False)

# Comparación incertidumbre sobre 5 ensayos completos: bootstrap pareado de reducción RMSE (exploratorio)
rng=np.random.default_rng(20261027)
uncert=[]
for obj in sorted(d.type.unique()):
    base=outcome[(outcome.objeto==obj)&(outcome.modelo=='galileo')].sort_values('ensayo').mse_cv_s2.to_numpy()
    for m in MODELS[1:]:
        alt=outcome[(outcome.objeto==obj)&(outcome.modelo==m)].sort_values('ensayo').mse_cv_s2.to_numpy()
        B=10000
        ix=rng.integers(0,5,size=(B,5))
        delta=1000*(np.sqrt(np.mean(base[ix],axis=1))-np.sqrt(np.mean(alt[ix],axis=1)))
        uncert.append({'objeto':obj,'modelo':m,'mejora_RMSE_ms':1000*(np.sqrt(np.mean(base))-np.sqrt(np.mean(alt))),'IC95_exploratorio_low':np.quantile(delta,.025),'IC95_exploratorio_high':np.quantile(delta,.975),'ensayos_gana':int(sum(alt<base)),'ensayos_pierde':int(sum(alt>base))})
pd.DataFrame(uncert).to_csv(TAB/'bootstrap_pareado_ensayos.csv',index=False)

# Distancia en pies; volumen agua mL proporcional al tiempo, si caudal aproximadamente constante.
h=pd.read_csv(SETTLE);hx=h.distance_ft.to_numpy(float);hy=h.water_ml.to_numpy(float)
shapes={'galileo':(lambda x,z: z[0]*np.sqrt(x),[23.]),'potencia':(lambda x,z:z[0]*x**z[1],[23.,.5]),'correccion':(lambda x,z:z[0]*np.sqrt(x)+z[1]*x,[23.,0.])}
hist=[];hist_preds=[]
for k,(f,p0) in shapes.items():
    def solve(xx,yy):
        pp=least_squares(lambda p:f(xx,p)-yy,p0,max_nfev=1000).x
        return pp
    p=solve(hx,hy)
    yo=f(hx,p); loo=np.zeros(len(hx))
    for i in range(len(hx)):
        keep=np.arange(len(hx))!=i;loo[i]=f(hx[i],solve(hx[keep],hy[keep]))
    hist.append({'modelo':k,'rmse_ajuste_ml':np.sqrt(np.mean((hy-yo)**2)),'rmse_loocv_ml':np.sqrt(np.mean((hy-loo)**2)),'parametros_json':json.dumps(p.tolist()),'expo_d_vs_V':float(1/p[1]) if k=='potencia' else 2. if k=='galileo' else None})
    for i in range(len(hx)):
        hist_preds.append({'modelo':k,'distancia_ft':hx[i],'agua_ml':hy[i],'pred_ajuste_ml':yo[i],'pred_loocv_ml':loo[i]})
pd.DataFrame(hist).to_csv(TAB/'settle_resultados.csv',index=False);pd.DataFrame(hist_preds).to_csv(TAB/'settle_predicciones.csv',index=False)

# Datos en papel Satta et al. - son resúmenes marginales; NO pares de marcas de tiempo.
satta=pd.DataFrame({'posicion_reportada_m':[.33,.55,.77], 'tiempo_promedio_reportado_s':[.579,.600,.606], 'dispersion_disponible':['no','no','no']})
satta['interpretable_como_tiempos_acumulados']='no confirmado'
satta.to_csv(DATA/'satta2026_solo_medias_publicadas.csv',index=False)

# Revisión no monótona por grupo de la fuente 2026.
issues=[]
for (obj,runid),g in d.groupby(['type','trial']):
    gg=g.sort_values('x_m')
    tim=gg.t_s.to_numpy();xxx=gg.x_in.to_numpy()
    for idx in np.where(np.diff(tim)<0)[0]:
        issues.append({'objeto':obj,'ensayo':int(runid),'x_antes_pulg':xxx[idx],'x_despues_pulg':xxx[idx+1], 't_antes_s':tim[idx],'t_despues_s':tim[idx+1], 'decrecimiento_ms':1000*(tim[idx]-tim[idx+1])})
pd.DataFrame(issues).to_csv(TAB/'auditoria_monotonicidad.csv',index=False)

# Pequeño control: param no identificable desde una sola a: familias mu_eq(theta).
g0=9.81;ks={'beisbol':(0.4,.073/2.),'pingpong':(2/3,.04/2.)};w=.02
ridges=[]
for obj in ['beisbol','pingpong']:
    am=next(z['a0'] for z in [fit('galileo',d[d.type==obj].x_m,d[d.type==obj].t_s)[0]])
    kk,R=ks[obj];beta=kk/(1-(w/(2*R))**2)
    for deg in np.linspace(5,40,351):
        th=np.deg2rad(deg)
        mu=(np.sin(th) - am*(1+beta)/g0)/np.cos(th)
        ridges.append({'objeto':obj,'theta_deg':deg,'mu_eq':mu,'a_datos':am,'beta_geometria_supuesta':beta})
pd.DataFrame(ridges).to_csv(TAB/'equivalencia_angulo_perdidas.csv',index=False)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':14,'axes.labelsize':10,'figure.dpi':150,'savefig.dpi':210,'axes.spines.top':False,'axes.spines.right':False})
navy='#17304B';teal='#148A91';gold='#D18835';gray='#747F89';red='#A43F47'
# Fig1 4 exact analytic families: physically motivated normalized; mathematical predictions, not measured
T=np.linspace(0,3,600); a0=1;b=.6;c=.5
xx_g=.5*a0*T*T
xx_l=a0/b**2*(b*T+np.expm1(-b*T))
# precise near 0 anyway
xx_q=np.log(np.cosh(np.sqrt(a0*c)*T))/c
fig,ax=plt.subplots(figsize=(8.5,4.2));ax.plot(T,xx_g,lw=2.6,c=navy,label='Galileo: sin arrastre');ax.plot(T,xx_l,lw=2.4,c=teal,label='Arrastre lineal: exponencial');ax.plot(T,xx_q,lw=2.4,c=gold,label='Arrastre cuadrático: log cosh');ax.set_xlabel('Tiempo $t$ (s)');ax.set_ylabel('Distancia $s$ (m)');ax.set_title('Tres leyes anidadas, un mismo límite inicial');ax.legend(frameon=False,loc='upper left');ax.grid(alpha=.13);fig.tight_layout();fig.savefig(FIG/'01_familias_teoricas.png');plt.close(fig)
# Fig2 primary CV traces a time-distance each
fig,ax=plt.subplots(figsize=(8.5,4.5));
for obj,color,mrk in [('beisbol',navy,'o'),('pingpong',teal,'^')]:
    g=d[d.type==obj]; ax.scatter(g.x_m,g.t_s,s=15,c=color,marker=mrk,alpha=.45,label=f'{obj.capitalize()}, observaciones')
    pr,pfun=fit('galileo',g.x_m,g.t_s); grid=np.linspace(0,g.x_m.max(),180);ax.plot(grid,pfun(grid),color=color,lw=2,label=f'{obj.capitalize()}, parábola ajustada')
ax.set_xlabel('Distancia nominal $s$ (m)');ax.set_ylabel('Tiempo observado $t$ (s)');ax.set_title('149 mediciones publicadas · 10 recorridos independientes');ax.legend(ncol=2,frameon=False,fontsize=8);ax.grid(alpha=.13);fig.tight_layout();fig.savefig(FIG/'02_datos_2026.png');plt.close(fig)
# Fig3 CV group bar: show results base vs drag
fig,axs=plt.subplots(1,2,figsize=(9,3.9),sharey=False)
for ax,obj in zip(axs,['beisbol','pingpong']):
    g=results[results.objeto==obj].set_index('modelo');seq=['galileo','reloj','potencia','lineal','cuadratico'];values=[g.loc[m,'rmse_cv_ensayos_ms'] for m in seq]
    bar=ax.bar(np.arange(len(seq)),values,color=[navy,gray,gray,teal,gold],width=.69)
    ax.set_title(obj.capitalize());ax.set_xticks(np.arange(len(seq)),['Galileo','Reloj','Potencia','Lineal','Cuadr.'],rotation=25,ha='right',fontsize=8);ax.set_ylabel('RMSE predicción (ms)');ax.set_ylim(0,max(values)*1.26)
    for rect,value in zip(bar,values):ax.text(rect.get_x()+rect.get_width()/2,value+max(values)*.02,f'{value:.1f}',ha='center',fontsize=8)
fig.suptitle('Validación dejando fuera un recorrido completo',fontsize=13);fig.tight_layout();fig.savefig(FIG/'03_validacion.png');plt.close(fig)
# Fig4 historical Settle
fig,ax=plt.subplots(figsize=(8.1,4.1));
order=np.argsort(hx);ax.scatter(hx,hy,c=navy,s=45,label='Settle 1961, tabla publicada',zorder=3)
for m,c,style in [('galileo',teal,'-'),('potencia',gold,'--')]:
    p=np.array(json.loads([h for h in hist if h['modelo']==m][0]['parametros_json']))
    f=shapes[m][0];grid=np.linspace(0,15,200);ax.plot(grid,f(grid,p),c=c,lw=2,ls=style,label=('Galileo' if m=='galileo' else 'Exponente libre'))
ax.set_xlabel('Distancia (pies)');ax.set_ylabel('Agua recogida (mL) · reloj de caudal');ax.set_title('Comprobación histórica independiente: siete puntos');ax.legend(frameon=False);ax.grid(alpha=.13);fig.tight_layout();fig.savefig(FIG/'04_settle_1961.png');plt.close(fig)
# Fig5 identifiability ridges
fig,ax=plt.subplots(figsize=(8,4.3));
for obj,color in [('beisbol',navy),('pingpong',teal)]:
    g=pd.DataFrame(ridges);g=g[(g.objeto==obj)&(g.mu_eq>=0)&(g.mu_eq<=.6)]
    ax.plot(g.theta_deg,g.mu_eq,lw=2.5,color=color,label=obj.capitalize());
ax.axvline(24,color=gray,ls='--',lw=1.5,label='Ángulo declarado de 24°');ax.set_xlabel('Inclinación real desconocida, $\\theta$ (°)');ax.set_ylabel('Pérdida equivalente $\\mu_{eq}$ (no medida)');ax.set_ylim(0,.5);ax.set_xlim(5,35);ax.set_title('Muchos ángulos y pérdidas dan la misma aceleración');ax.legend(frameon=False);ax.grid(alpha=.13);fig.tight_layout();fig.savefig(FIG/'05_no_identificabilidad.png');plt.close(fig)
# Fig6 Satta means as independent summaries, no regression claiming law
fig,ax=plt.subplots(figsize=(7.8,4.0));ax.scatter(satta.posicion_reportada_m,satta.tiempo_promedio_reportado_s,s=70,c=red,zorder=3)
ax.set_xlabel('Distancia de intervalo reportada (m)');ax.set_ylabel('Tiempo medio reportado (s)');ax.set_title('Satta et al. (2026): medias, NO marcas sincronizadas');ax.set_ylim(.55,.64);ax.grid(alpha=.13);fig.tight_layout();fig.savefig(FIG/'06_satta_medias.png');plt.close(fig)
# figures/tables summary JSON with no fake precision claims
objlist={z:results[results.objeto==z].set_index('modelo')[['rmse_cv_ensayos_ms','rmse_ultima_tercera_parte_ms']].to_dict('index') for z in ['beisbol','pingpong']}
summary={'fuentes':{'primario_2026':'https://doi.org/10.64804/yzsmqz88','setttle_tabla_harvard':'https://files.eric.ed.gov/fulltext/ED071886.pdf#page=61','satta_medias':'https://doi.org/10.21014/actaimeko.v15i3.2316','PNAS_2025':'https://doi.org/10.1073/pnas.2417161122'},'n_primario_mediciones':len(d),'n_primario_recorridos':int(d.groupby(['type','trial']).ngroups),'n_monotonicidad_fallida':len(issues),'modelos':results.to_dict('records'),'historico':hist,'incertidumbre':uncert,'cv_por_objeto':objlist}
(TAB/'resumen_resultados.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf8')
print('2026 MODELOS:\n',results[['objeto','modelo','rmse_cv_ensayos_ms','rmse_ultima_tercera_parte_ms','parametros_json']].to_string(index=False))
print('\n1961 MODELOS:\n',pd.DataFrame(hist).to_string(index=False));print('\nbootstrap:\n',pd.DataFrame(uncert).to_string(index=False));print('\nissues',len(issues))
