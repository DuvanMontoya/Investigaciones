# Desigualdad algebraica bajo independencia

Edición para revisión externa del 28 de noviembre de 2026

[PDF revisado, 17 páginas](revision/desigualdad_independencia.pdf) · [Fuente LaTeX](revision/desigualdad_independencia.tex) · [Guía para el dictamen](REVISION_EXTERNA.md)

Si dos variables independientes U y V tienen, respectivamente, un segundo momento A y un momento absoluto B de orden p, ¿cuál es la mayor probabilidad de que el valor absoluto de su suma alcance uno? Un cambio de escala permite usar cualquier umbral positivo. Se supone 0 < p ≤ 1 y las dos distribuciones pueden ser distintas.

## Resultado principal

El óptimo se obtiene al comparar dos valores de borde y, cuando es admisible, un solo valor interior. La edición del 28 de noviembre da una serie de coeficientes positivos para calcular ese valor interior. Determina su radio exacto de convergencia y una cota del error tras cualquier número de términos. Con A = 1/4, B = 1/10 y p = 1/√2, los primeros 18 términos y una cota racional del resto encierran la probabilidad óptima entre **0,3261217481 y 0,3261219415**.

Con 0 < A < 1 fijo, el valor de la rama interior satisface, para cada p, una ecuación diferencial algebraica de primer orden. Admite una ecuación diferencial **lineal** con coeficientes polinómicos en B exactamente cuando p es racional. Para p irracional, la prueba identifica infinitos valores de ramificación en las continuaciones complejas de esa misma rama. Los resultados están en los teoremas 9.1 y 9.2.

## Qué está demostrado

- El peor caso se alcanza con dos marginales de a lo sumo dos puntos. La demostración incluye leyes continuas y permite calcular el supremo mediante una maximización sobre un rectángulo.
- Bajo las condiciones de la ecuación (3.4), el máximo se reduce a una variable. Para **p = 1**, el corolario 4.1 obtiene el valor exacto por una raíz cuadrada y una comparación con el extremo del intervalo.
- Para A fijo y B tendiendo a cero, el teorema 5.1 identifica el término principal de la brecha de la cota explícita. Es de cuarto orden para 0 < p < 1. Para p = 1 el umbral exacto es A = 1/3. Por debajo domina la rama interior con brecha de cuarto orden. En el umbral y por encima, el óptimo para B pequeño es A/(1 − B)².

## Óptimo global y fórmulas por radicales

El teorema de la lista global elimina las restricciones técnicas de la mayorante. Para cualquier 0 < p ≤ 1 se comparan dos valores de borde y, cuando existe, un solo punto crítico interior identificado en un intervalo de monotonía estricta. Cada candidato corresponde a marginales explícitas.

Si p = a/b es racional en términos reducidos, el candidato interior y el valor del óptimo en esa región tienen grado a+b y grupo de Galois geométrico Sₐ₊ᵦ. La clasificación da fórmulas por radicales y comparaciones para **p = 1, 1/2 y 1/3**. Para los demás exponentes racionales hay una obstrucción genérica en la rama interior. [Verificación de las tres ramas y de las cubiertas racionales](revision/verificar_optimo.py)

## Cálculos reproducibles

El verificador reproduce las dos filas de valores exactos y de cotas para A = B = 0,01, compara la raíz por radicales con la solución numérica y contrasta simbólicamente el coeficiente de cuarto orden. [Ejecutar o consultar el verificador](revision/verificar_daoi.py)

## Qué sigue abierto

Queda por establecer la prioridad bibliográfica de la fórmula exacta bajo estas dos restricciones de momentos. Para los exponentes irracionales también queda abierta la identificación con otras funciones especiales que permitan aprovechar sus métodos de evaluación. El teorema diferencial se refiere al candidato interior con p fijo. En el óptimo global puede dominar un candidato de borde.

[Reproducir los controles](reproducir.py) · [PDF original de noviembre](principal/DAOI_Desigualdad_Algebraica_Independencia.pdf) · [Edición del 27 de noviembre](edicion_2026-11-27/desigualdad_independencia.pdf) · [Huellas de los ocho archivos de origen](ORIGINALES.sha256)

[Procedencia](VERSION.md) · [Volver al catálogo](../../docs/catalogo.html#p30)
