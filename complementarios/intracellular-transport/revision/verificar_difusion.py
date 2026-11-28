from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import sys
import mpmath as mp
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



def spectral_survival(x, t, length, diffusion):
    rate = diffusion*t*(mp.pi/(2*length))**2
    return 4/mp.pi*mp.fsum(
        mp.sin(k*mp.pi*x/(2*length))*mp.exp(-rate*k*k)/k for k in range(1, 1800, 2)
    )


def check_omitted_crossings():
    with mp.workdps(80):
        length, diffusion = mp.mpf(1), mp.mpf("0.7")
        cdf = mp.ncdf
        for step in map(mp.mpf, ("0.07", "0.15", "0.4")):
            sigma = mp.sqrt(2*diffusion*step)
            upper_bound = 3*cdf(-length/sigma)
            for x in map(mp.mpf, ("0.1", "0.6", "1")):
                within = cdf((2*length-x)/sigma)-cdf(-x/sigma)
                left_bridge = cdf((length+x)/sigma)-cdf(x/sigma)
                archive = within-left_bridge
                exact = spectral_survival(x, step, length, diffusion)
                assert 0 <= archive-exact <= upper_bound


def check_timing_bias():
    with mp.workdps(105):
        for length, diffusion, step in ((1, 1, "0.15"), (2, 1, "0.3"), (10, 1, "0.02")):
            length, diffusion, step = map(mp.mpf, (length, diffusion, step))
            rate = diffusion*step*(mp.pi/(2*length))**2
            rounded = step*(1+4/mp.pi*mp.fsum(
                (-1)**j/(k*mp.expm1(rate*k*k)) for j, k in enumerate(range(1, 1800, 2))
            ))
            continuous = length**2/(2*diffusion)
            a = length*mp.sqrt(mp.pi/(diffusion*step))
            # La cola decrece como exp(-a*sqrt(k))/k.
            limit = int(mp.ceil((260/a)**2))
            correction = step/mp.pi*mp.fsum(
                mp.im(1/mp.cosh((1-1j)*a*mp.sqrt(k)))/k for k in range(1, limit+1)
            )
            assert abs(rounded-continuous-step/2-correction) < mp.mpf("1e-99")
            upper = 2*step*mp.exp(-a)*(1+2/a)/(mp.pi*(1-mp.exp(-2*a)))
            assert abs(rounded-continuous-step/2) < upper
            if length == 10:
                q = 3*mp.ncdf(-length/mp.sqrt(2*diffusion*step))
                maximum = continuous+step
                assert upper < mp.mpf("4.8e-57")
                assert maximum**2*q/(step-maximum*q) < mp.mpf("4.1e-540")


def check_archived_brownian():
    archive = next((base/"originales").rglob("brownian_fpt.py"))
    brownian_spec = spec_from_file_location("browniano_archivado", archive)
    brownian = module_from_spec(brownian_spec)
    brownian_spec.loader.exec_module(brownian)
    times = brownian.simulate_fpt(10000, L=10, D=1, dt=.02, seed=20260807)
    result = brownian.summarize(times, 10, 1)
    assert result["captured"] == 10000 and result["censored"] == 0
    np.testing.assert_allclose(result["mean"], 50.252132, atol=1e-10, rtol=0)
    np.testing.assert_allclose(result["stderr"], 0.4113123614, atol=1e-10, rtol=0)


check_omitted_crossings()
check_timing_bias()
check_archived_brownian()
print("Nueve pasos brownianos, tres sesgos temporales y 10 000 trayectorias archivadas comprobados.")
