# Transporte intracelular: difusión y procesos estocásticos

Física matemática · Difusión en un intervalo · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/difusion.pdf) · [Fuente LaTeX](revision/difusion.tex) · [Verificador](revision/verificar_difusion.py)

**Demostrado.** Para el esquema explícito, el límite exacto de positividad es 1/3. La cola de supervivencia omitida al detener la integración se recupera del último estado de la malla. Con el paso histórico, el exceso de la integral completa sobre la media continua de la última celda vale h²/(15D).

**Comprobado.** Doce ejecuciones del programa original reproducen la identidad con tolerancia absoluta de 10⁻¹².

**Abierto.** Falta contrastar el modelo homogéneo con trayectorias experimentales y cuantificar por separado el sesgo de la simulación browniana.

## Material de trabajo

- [Abrir material](originales/reproducible/transporte_intracelular_fase00_01/00_random_walk/brownian_fpt.py)

- [Convergencia Monte Carlo](originales/reproducible/transporte_intracelular_fase00_01/00_random_walk/convergence_mc.py)
- [Convergencia de la discretización](originales/reproducible/transporte_intracelular_fase00_01/01_pde_1d/convergence_pde.py)
- [Programa de validación](originales/reproducible/transporte_intracelular_fase00_01/run_validation.py)

## Versión conservada

2026-08-07 fases 00–01

Material experimental/técnico original, no LaTeX localizado.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
