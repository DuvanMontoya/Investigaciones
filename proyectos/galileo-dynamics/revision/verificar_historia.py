import csv
from collections import defaultdict
from math import sqrt, isclose
from pathlib import Path
import sympy as sp

project = Path(__file__).resolve().parents[1]
def rows(path):
    with (project/path).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

data = rows("principal/datos/sharma_2026_original_transcripcion.csv")
for rel in ["historia/fase-I/galileo_2026_datos_originales_transcritos.csv","historia/fase-II/galileo_2026_datos_originales_transcritos.csv","historia/fase-III/datos/sharma_2026_149_mediciones.csv"]:
    assert data == rows(rel)
keys = {(v["type"],int(v["trial"]),int(v["x_in"])):(float(v["x_m"]),float(v["t_s"])) for v in data if float(v["x_m"])>0}
assert len(keys)==149
def check_table(rel,time,estimate,resid,expected):
    table = rows(rel)
    assert len(table)==expected
    groups = defaultdict(list)
    for row in table:
        obj,b,x = row["objeto"],int(row["ensayo"]),round(float(row["x_in"]))
        distance, observed = keys[obj,b,x]
        assert abs(float(row[time])-observed)<1e-12
        pred = float(row[estimate])
        assert abs(observed-pred-float(row[resid]))<1e-10
        if row["modelo"].lower()=="galileo":
            train = [v for (o,tr,_),v in keys.items() if o==obj and tr!=b]
            coef = sum(t*sqrt(d) for d,t in train)/sum(d for d,t in train)
            assert abs(coef*sqrt(distance)-pred)<1e-10
            groups[obj,b].append((pred-observed)**2)
    for obj,expect in [("beisbol",(62.2610,62.2610)),("pingpong",(136.5479,136.5049))]:
        trials = [groups[obj,b] for b in range(1,6)]
        by_mark = sqrt(sum(map(sum,trials))/sum(map(len,trials)))*1000
        by_trial = sqrt(sum(sum(v)/len(v) for v in trials)/5)*1000
        assert (round(by_mark,4),round(by_trial,4)) == expect
check_table("historia/fase-II/galileo_fase2_predicciones.csv","t_observado","t_cv","residuo_cv",596)
check_table("historia/fase-III/tablas/predicciones_todas.csv","t_obs_s","t_prediccion_ensayo_fuera_s","residuo_cv_s",745)
u,e,eta,a = sp.symbols("u e eta a", nonzero=True)
t = u-e*u**2+(2*e**2-eta)*u**3
assert sp.series(t+e*t**2+eta*t**3-u,u,0,4).removeO().expand()==0
clock = a*t**2/2
drag = a*(6*e*u-1+sp.exp(-6*e*u))/(6*e)**2
assert sp.simplify(sp.series(clock-drag,u,0,5).removeO()-a*(e**2-eta)*u**4)==0
historical = rows("historia/fase-I/galileo_datos_historicos_12_puntos.csv")
models = rows("historia/fase-I/galileo_historico_comparacion_modelos.csv")
for group, label in [("plataforma_horizontal","plataforma"),("rampa_sin_plataforma","sin_plataforma")]:
    points = [(int(r["H_punti"]), int(r["D_punti"])) for r in historical if r["configuracion"]==group]
    total = sum(h for h,d in points)
    cross = sum(sqrt(h)*d for h,d in points)
    squares = []
    for h,d in points:
        deleted = d - sqrt(h)*(cross-sqrt(h)*d)/(total-h)
        leverage_formula = (d-sqrt(h)*cross/total)/(1-h/total)
        assert isclose(deleted,leverage_formula,abs_tol=1e-10)
        squares.append(deleted**2)
    reported = next(r for r in models if r["configuracion"]==label and r["modelo"]=="Raiz de altura")
    assert isclose(sqrt(sum(squares)/len(squares)),float(reported["rmse_cv_LOO_punti"]),abs_tol=1e-10)
for r in rows("historia/fase-I/galileo_rome_tre_2026_medias_publicadas.csv"):
    assert isclose(2*float(r["s_m"])/float(r["t_promedio_s"])**2,float(r["a_implicita_desde_reposo_m_s2"]))
print("Cuatro transcripciones, 1341 residuos, doce alturas históricas y tres medias verificadas.")
