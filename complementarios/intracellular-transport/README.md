# Transporte intracelular: difusión y procesos estocásticos

Física matemática · Difusión en un intervalo · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/difusion.pdf) · [Fuente LaTeX](revision/difusion.tex) · [Verificador](revision/verificar_difusion.py)

## Qué está demostrado

- En volúmenes finitos, el límite exacto de positividad es 1/3. La cola de supervivencia se recupera del último estado. Con el paso histórico, el exceso de la integral completa sobre la media continua de la última celda vale h²/(15D).
- En la simulación browniana, se distinguen el redondeo de la fecha de llegada y los cruces omitidos por el puente. Para los parámetros archivados, fechar al final del paso añade aproximadamente 0,01 s. La corrección por cruces omitidos está acotada por 4,1 × 10⁻⁵⁴⁰ s en el modelo matemático sin censura.

## Qué se comprobó

Doce ejecuciones del solucionador reproducen la corrección de cola con tolerancia absoluta de 10⁻¹². Para el browniano se cotejaron por separado las probabilidades de un paso y la media redondeada. En 10 000 trayectorias reproducidas, el error estándar muestral fue 0,41131 s, frente al sesgo temporal de aproximadamente 0,01 s.

## Qué sigue abierto

Falta contrastar el modelo homogéneo con trayectorias observadas y validar la geometría y las fronteras del modelo. La cota de cruces omitidos se refiere a la simulación sin censura.

## Material de trabajo

- [Abrir material](originales/reproducible/transporte_intracelular_fase00_01/00_random_walk/brownian_fpt.py)

- [Convergencia Monte Carlo](originales/reproducible/transporte_intracelular_fase00_01/00_random_walk/convergence_mc.py)
- [Convergencia de la discretización](originales/reproducible/transporte_intracelular_fase00_01/01_pde_1d/convergence_pde.py)
- [Programa de validación](originales/reproducible/transporte_intracelular_fase00_01/run_validation.py)

## Versión conservada

2026-08-07 fases 00–01

Material experimental/técnico original, no LaTeX localizado.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
