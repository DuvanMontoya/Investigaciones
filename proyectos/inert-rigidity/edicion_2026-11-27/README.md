# Rigidez inerte y espectros parabólicos

Para un radio entero R, el espectro recoge los enteros λ estrictamente entre 0 y 2R para los que λ(2R − λ) es un cuadrado. Su cardinal C(R) se relaciona con los puntos de coordenadas enteras del círculo de radio R.

[Leer la monografía revisada (PDF)](revision/rigidez_inerte.pdf) · [Fuente LaTeX](revision/rigidez_inerte.tex)

## Qué está demostrado en la revisión

- El máximo común divisor de todos los parámetros λ recupera exactamente la parte formada por el factor 2 y los primos 3 módulo 4 del radio, con sus multiplicidades. Dos radios tienen el mismo espectro normalizado exactamente cuando coinciden sus partes formadas por primos 1 módulo 4. El denominador común mínimo permite recuperar esa parte.
- Para la suma de C(R) hasta X, la expansión con términos de orden X log X y X tiene un resto **O(X^{2/3} log(2X))**. La prueba elemental usa el método de la hipérbola. Una segunda prueba con los momentos de ζ y L mejora el resto a **O(√X (log(2X))⁹ᐟ²)**.

## Primos y casi primos en las salidas

Para la transformación T(n) = (n² + 1)/2, la criba superior demuestra **A(X) ≪ X/(log X)³ᐟ²**, donde A(X) cuenta las salidas primas con entrada en el semigrupo inerte. Al restringir las entradas a primos q ≡ 3 módulo 4, Bombieri–Vinogradov y la criba lineal inferior garantizan al menos un múltiplo positivo de X/(log X)² entradas hasta X cuyas salidas tienen **a lo sumo ocho factores primos**, contados con multiplicidad. La ficha distingue esta afirmación de la conjetura de primalidad. [Comprobación de pesos y congruencias](revision/verificar_criba_parabolica.py)

## Cálculos contrastados

Se comprobaron directamente los espectros de los primeros 1500 radios. Una criba independiente reproduce las siete filas de las dos tablas hasta 20 millones. En el último corte, la suma de C(R) es 216 596 388. Entre 2 431 863 entradas del semigrupo inerte se cuentan 176 143 salidas primas. [Verificador con opción de cálculo completo](revision/verificar_rigidez.py)

## Qué sigue abierto

El recuento finito no demuestra la conjetura sobre la frecuencia asintótica de salidas primas en el semigrupo. Siguen abiertos la infinitud de salidas primas, el equivalente con la constante propuesta y el verdadero orden de las fluctuaciones de la suma de complejidades. Se verificaron simbólicamente la circunferencia, su tangencia, el incentro, el ortocentro y el centro de los nueve puntos. Para la norma x² + dy² se demuestra la valoración en primos impares inertes y ramificados, y se clasifican los casos del primo 2, incluidos todos los órdenes posibles para d ≡ 7 módulo 8. El verificador contrasta 10 374 normas y los levantamientos hasta el orden 24. La construcción de espectros y constantes de criba en los demás campos sigue abierta. [Verificador geométrico y aritmético](revision/verificar_normas.py)

[Auditoría de agosto](notas/Auditoria_2026-08-01.md) · [Continuación de agosto](notas/Continuacion_2026-08-03.md) · [Procedencia](VERSION.md)
