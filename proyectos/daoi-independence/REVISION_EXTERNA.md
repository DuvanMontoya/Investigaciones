# DAOI · Guía para el dictamen externo

[Leer el manuscrito](revision/desigualdad_independencia.pdf) · [Fuente de la edición](revision/desigualdad_independencia.tex)

## Qué problema resuelve

Se busca el supremo de la probabilidad de que |U + V| alcance un umbral bajo independencia. Se fijan el segundo momento de U y un momento absoluto de orden p de V, con 0 < p ≤ 1. El umbral se normaliza a uno. La desigualdad triangular permite trabajar con sumandos no negativos, que además realizan el peor caso. Las marginales extremas pueden elegirse con dos átomos cada una.

## Resultados para dictaminar

| Resultado | Hipótesis y estatus |
| --- | --- |
| Lista de candidatos para el supremo | La edición anterior prueba que bastan dos bordes y, cuando es admisible, la primera raíz de una ecuación escalar. Los candidatos son realizables con leyes explícitas. |
| Clasificación por radicales | Para p = a/b reducido, la rama interior tiene grado a+b y monodromía simétrica. En el intervalo permitido hay solución por radicales y comparaciones para 1, 1/2 y 1/3. |
| Serie y error de truncamiento | El teorema 9.1 proporciona los coeficientes, el radio de convergencia y un intervalo determinista para el valor óptimo. Se aplica a todo exponente real en (0, 1]. La comparación con los dos bordes se conserva al acotar el valor interior. |
| Clasificación diferencial | El teorema 9.2 prueba una ecuación diferencial algebraica de primer orden y caracteriza exactamente los exponentes para los que la rama interior satisface una ecuación diferencial lineal con coeficientes polinómicos. El parámetro p y el momento A se mantienen fijos, con 0 < A < 1 para el valor interior sin normalizar. |

## Cómo revisar las dos pruebas

Los teoremas 9.1 y 9.2 y los ejemplos de comprobación ocupan las páginas 13–15 del PDF.

1. **Existencia de la serie.** La ecuación estacionaria se escribe x = Bφ(x). En el disco cuyo radio en x es 1/(p+2), Rouché da una única raíz simple para |B| menor que el nivel crítico. La identidad de la derivada del valor estacionario permite aplicar inversión de Lagrange antes de integrar.
2. **El coeficiente que sobrevive.** En el primer punto crítico la solución x tiene un término de raíz cuadrada. En el valor óptimo normalizado se cancela ese término y queda uno de orden 3/2. Su coeficiente contiene una derivada estrictamente positiva. La positividad de los coeficientes de Taylor y el valor explícito en el borde dan la cota del resto.
3. **El caso irracional.** En la coordenada w = log(1−x), trasladar w por 2πi multiplica el nivel B por exp(2πip). Los valores críticos rotados son infinitos y distintos. La prueba construye un camino para alcanzar cada pliegue y descarta que el término 3/2 desaparezca en el valor estacionario. Esto contradice la finitud del conjunto de posibles singularidades de una EDO lineal con coeficientes polinómicos. La prueba describe continuaciones en distintas hojas. Una frontera natural para la rama principal sería una conclusión diferente.
4. **Qué significa óptimo.** Con p = 1, A = 1/9 y B = 4/27, el supremo es exactamente 1/4. Lo realizan átomos superiores de masas 1/10 y 1/6. Con esas mismas marginales y acoplamiento libre, el intervalo de Fréchet para el evento es [1/6, 4/15]. Si se cambian las restricciones por primeros momentos, una pareja independiente alcanza 9/23. Estas comparaciones permiten distinguir los tres problemas.

## Relación con resultados publicados

- Owhadi y colaboradores desarrollan reducciones finito-dimensionales para medidas producto sujetas a condiciones de momentos. El argumento de dos átomos del manuscrito es una especialización de ese principio. [Optimal Uncertainty Quantification](https://doi.org/10.1137/10080782X)
- Samuels estudia colas de sumas independientes para primeros momentos dados. Łuczak, Mieczkowska y Šileikis estudian sumandos no negativos independientes e idénticamente distribuidos con media común. Aquí se fijan órdenes 2 y p en marginales que pueden ser distintas. [Samuels](https://doi.org/10.1214/aoms/1177699614) · [Łuczak y colaboradores](https://doi.org/10.1016/j.spl.2017.04.024)
- La inversión de Lagrange y el criterio de singularidades para ecuaciones diferenciales lineales son herramientas establecidas. En esta edición el cálculo específico identifica el pliegue, la cota de truncamiento y la persistencia de la ramificación en el valor estacionario. [Fórmula de inversión](https://doi.org/10.1016/j.jcta.2016.06.018) · [Criterio analítico](https://algo.inria.fr/flajolet/Publications/FlGeSa05.pdf)

La prioridad histórica de la envolvente exacta con estos momentos y la posibilidad de representaciones útiles mediante otras funciones especiales para p irracional permanecen abiertas.

## Reproducción y originales

Desde la raíz del paquete, ejecutar `python -B reproducir.py` con Python, SymPy y mpmath. El verificador nuevo calcula los coeficientes con fracciones exactas para cinco exponentes racionales. También contrasta la ecuación diferencial, el caso exacto de probabilidad 1/4 y el intervalo de orden 18 para 1/√2. Este último usa dos racionales que encierran el exponente. Los otros dos programas reproducen la tabla histórica, las tres ramas extremales, 160 rectángulos y cinco cubiertas racionales. [Código de la serie](revision/verificar_serie.py) · [Controles de los candidatos](revision/verificar_optimo.py)

Para compilar en una copia, ejecutar `pdflatex -interaction=nonstopmode -halt-on-error desigualdad_independencia.tex` en `revision/` hasta estabilizar las referencias. El LaTeX contiene su bibliografía y sus figuras. El original de noviembre y su PDF se conservan en `principal/`. La ficha y el par LaTeX/PDF previos a esta revisión se guardan en `edicion_2026-11-27/`. [Ocho huellas de origen](ORIGINALES.sha256)
