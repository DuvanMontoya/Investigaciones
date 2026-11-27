from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import sys
import numpy as np

base = Path(__file__).resolve().parents[1]
source = next((base/"originales").rglob("diffusion_fv.py"))
spec = spec_from_file_location("flujo_archivado",source)
module = module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
for n in (4,8,17):
    for lam in (.1,.25):
        for cutoff in (.12,.83):
            L,D = 2.,.7
            out = module.solve_diffusion_fv(L=L,D=D,nx=n,cfl=lam,t_max=cutoff,survival_tol=0.)
            h = out.dx
            b = out.x*(2*L-out.x)/(2*D)+h*h/(8*D)
            mass = h*out.c
            tail = b@mass-out.dt*mass.sum()/2
            completed = out.mean_fpt_from_survival+tail
            assert abs(completed-(L**2/(2*D)-out.dt/2)) < 1e-12
            uniform = module.analytic_mean_for_uniform_last_cell(L,D,h)
            assert abs(completed-uniform-(h*h/(6*D)-out.dt/2)) < 1e-12
            assert tail>=0 and out.max_mass_error<1e-12
assert 1-3*.34 < 0
print("Doce ejecuciones del solucionador verifican exactamente la corrección de la cola.")
