# Rigidez inerte y espectros parabólicos

Edición para revisión externa del 28 de noviembre de 2026

[PDF revisado, 59 páginas](revision/rigidez_inerte.pdf) · [LaTeX de la monografía](revision/rigidez_inerte.tex) · [Guía para el dictamen](REVISION_EXTERNA.md)

## Ley de Erdős–Kac para los factores primos

Se elige uniformemente un entero positivo hasta X formado sólo por primos congruentes con 3 módulo 4. Para la salida T(n) = (n² + 1)/2, el número de factores primos, centrado en log log X y dividido por su raíz cuadrada, converge en distribución a la normal estándar. Se prueba tanto para factores distintos como al contarlos con multiplicidad. Por ejemplo, n = 7 da T(n) = 25, que contribuye uno al primer conteo y dos al segundo.

El **teorema 7.5** resuelve la conjetura de distribución central de la edición anterior. La prueba aplica el teorema 1.8 de Fouvry y Tenenbaum al indicador del semigrupo. En módulos compuestos de primos escindidos, la probabilidad límite de divisibilidad es exactamente el número de raíces de −1 dividido por el número de clases invertibles. La estimación publicada controla el error agregado necesario para pasar de esas probabilidades a los momentos. [Fouvry y Tenenbaum](https://doi.org/10.1090/tran/8442)

El **teorema 7.6** da el orden X/(log X)³ᐟ² para las salidas sin factor primo menor que $X^{23/100}$. Todas tienen como máximo ocho factores, contados con multiplicidad. Esta cota se obtiene al usar todo el semigrupo. La edición conserva la prueba anterior para el subconjunto de entradas que ya son primas y los resultados geométricos sobre la recuperación del espectro.

## Qué se calculó y qué sigue abierto

Hasta un millón hay 135 124 entradas inertes, 12 146 salidas primas y 49 333 salidas sin factor primo menor que el umbral indicado. La última cifra incluye T(1) = 1. Los conteos históricos hasta veinte millones también se reprodujeron. [Tabla exacta](revision/factores_inertes.csv) · [Verificador de los factores](revision/verificar_ley_inerte.py)

Siguen abiertas la infinitud de salidas primas, la constante propuesta para su frecuencia y el verdadero orden de las fluctuaciones de la suma de complejidades. La ley normal controla el centro de la distribución. La primalidad exacta pregunta por una cola extrema. Queda por documentar la prioridad de esta aplicación concreta de los teoremas publicados.

[Reproducir los cuatro controles](reproducir.py) · [PDF original de agosto](principal/Rigidez_inerte_y_espectros_parabolicos.pdf) · [Edición del 27 de noviembre](edicion_2026-11-27/rigidez_inerte.pdf) · [Doce huellas de origen](ORIGINALES.sha256)

## Resultados sobre el espectro y la suma de complejidades

- El máximo común divisor de todos los parámetros λ recupera exactamente la parte formada por el factor 2 y los primos 3 módulo 4 del radio, con sus multiplicidades. Dos radios tienen el mismo espectro normalizado exactamente cuando coinciden sus partes formadas por primos 1 módulo 4. El denominador común mínimo permite recuperar esa parte.
- Para la suma de C(R) hasta X, la expansión con términos de orden X log X y X tiene un resto **O(X^{2/3} log(2X))**. La prueba elemental usa el método de la hipérbola. Una segunda prueba con los momentos de ζ y L mejora el resto a **O(√X (log(2X))⁹ᐟ²)**.

[Auditoría de agosto](notas/Auditoria_2026-08-01.md) · [Procedencia](VERSION.md) · [Volver al catálogo](../../docs/catalogo.html#p02)
