# Laboratorio de Transporte Intracelular — Fases 00 y 01

Objetivo: construir desde cero dos descripciones del mismo fenómeno:

1. **Microscópica:** una partícula browniana en \(0\le x\le L\), absorbida en \(x=0\) y reflejada en \(x=L\).
2. **Macroscópica:** la ecuación de difusión
   \[
   \partial_t c = D\,\partial_{xx}c
   \]
   con las condiciones de frontera correspondientes.

No se introduce todavía advección. La Fase 02 la añadirá después de que difusión pura haya pasado todas las validaciones.

## Problema de referencia

- Dominio: \(0\le x\le L\)
- Núcleo/objetivo: \(x=0\), absorbente
- Membrana: \(x=L\), reflectante
- Difusividad: \(D\)
- Posición inicial: \(X_0=L\)

El tiempo medio de primera llegada \(T(x)\) satisface

\[
D T''(x)=-1,\qquad T(0)=0,\qquad T'(L)=0.
\]

Por tanto

\[
T(x)=\frac{x(2L-x)}{2D},
\qquad
T(L)=\frac{L^2}{2D}.
\]

Para \(L=10\,\mu m\), \(D=1\,\mu m^2/s\):

\[
T(L)=50\,s.
\]

## Por qué este repositorio corrige el prototipo HTML

El prototipo interactivo es útil visualmente, pero para validación científica debemos separar:

- error estadístico de Monte Carlo;
- error por discretización temporal;
- error espacial de la EDP;
- conservación de masa;
- coincidencia exacta de condiciones iniciales y de frontera.

Además, cuando en una fase posterior aparezca advección, la condición reflectante correcta ya no será simplemente \(c_x(L)=0\): deberá imponerse **flujo total nulo**.

## Estructura

```text
00_random_walk/
    brownian_fpt.py
    convergence_mc.py
01_pde_1d/
    diffusion_fv.py
    convergence_pde.py
figures/
run_validation.py
requirements.txt
```

## Ejecución

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python 00_random_walk/convergence_mc.py
python 01_pde_1d/convergence_pde.py
python run_validation.py
```

## Estándar de validación

1. Derivación matemática.
2. Unidades.
3. Conservación.
4. Convergencia en \(\Delta t\) y \(\Delta x\).
5. Comparación con solución analítica.
6. Micro ↔ macro.

