# Rigidez inerte y espectros parabólicos

Para un radio entero R, el espectro recoge los enteros λ estrictamente entre 0 y 2R para los que λ(2R − λ) es un cuadrado. Su cardinal C(R) se relaciona con los puntos de coordenadas enteras del círculo de radio R.

[Leer la monografía revisada (PDF)](revision/rigidez_inerte.pdf) · [Fuente LaTeX](revision/rigidez_inerte.tex)

## Qué está demostrado en la revisión

- El máximo común divisor de todos los parámetros λ recupera exactamente la parte formada por el factor 2 y los primos 3 módulo 4 del radio, con sus multiplicidades. Dos radios tienen el mismo espectro normalizado exactamente cuando coinciden sus partes formadas por primos 1 módulo 4. El denominador común mínimo permite recuperar esa parte.
- Para la suma de C(R) hasta X, la expansión con términos de orden X log X y X tiene un resto **O(X^{2/3} log(2X))**. La prueba por el método de la hipérbola da un exponente explícito para la pregunta planteada en agosto.

## Cálculos contrastados

Se comprobaron directamente los espectros de los primeros 1500 radios. Una criba independiente reproduce las siete filas de las dos tablas hasta 20 millones. En el último corte, la suma de C(R) es 216 596 388. Entre 2 431 863 entradas del semigrupo inerte se cuentan 176 143 salidas primas. [Verificador con opción de cálculo completo](revision/verificar_rigidez.py)

## Qué sigue abierto

El recuento finito no demuestra la conjetura sobre la frecuencia asintótica de salidas primas en el semigrupo. Siguen abiertas una cota de criba del orden conjeturado y la mejora del exponente 2/3. La revisión de noviembre se concentra en los capítulos del espectro, su complejidad media y las tablas. La geometría inicial y las extensiones a otros campos aún requieren auditoría detallada.

[Auditoría de agosto](notas/Auditoria_2026-08-01.md) · [Continuación de agosto](notas/Continuacion_2026-08-03.md) · [Procedencia](VERSION.md)
