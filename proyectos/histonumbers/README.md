# Histonúmeros: aritmética genealógica

Aritmética numérica · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/linajes.pdf) · [Fuente LaTeX](revision/linajes.tex) · [Verificador](revision/verificar_linajes.py)

## Qué está demostrado

Los árboles almacenados representan el polinomio x²−1 en toda la recta real. La división polinómica exacta verifica cada operación y comprueba que los denominadores carecen de raíces reales. Sobre las mismas entradas, la diferencia entre el error RMS y la distancia al árbol de referencia queda acotada por el propio error de ese árbol.

## Qué se reprodujo

Entre 30 000 registros hay 27 793 expresiones distintas y 572 aparecen en las tres semillas. Sobre 88 entradas de prueba por semilla, los 10 000 árboles producen respectivamente 322, 235 y 231 vectores distintos bit a bit. Al reevaluar todas las salidas frente a una referencia racional, la mayor diferencia relativa con los errores RMS archivados fue del 0,0181 %. [Correlaciones por familia](revision/correlaciones.csv) · [Reevaluador numérico, requiere NumPy](revision/recalcular_errores.py)

## Qué sigue abierto

El poder predictivo se comprobó para una función y cinco familias generadoras. Quedan abiertas la transferencia a otras funciones y distribuciones de entradas, y la comparación de la fragilidad de primer orden con cotas rigurosas de redondeo.

## Material de trabajo

- [Abrir material](originales/reproducible/histonumeros_lab/README.md)

- [Informe experimental](originales/reproducible/histonumeros_lab/informe_resultados.md)
- [Pruebas de la implementación](originales/reproducible/histonumeros_lab/test_histonumeros.py)

## Versión conservada

2026-10-12

Laboratorio computacional, sin fuente LaTeX localizada.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
