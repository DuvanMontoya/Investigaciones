# De la semicircunferencia al espacio de fases de las medias

La obra comienza con la construcción geométrica de las medias aritmética, geométrica y armónica de dos cantidades positivas. Estudia después qué propiedades de una media simétrica y homogénea pueden leerse en su perfil logarítmico η.

[Leer la edición revisada (PDF)](revision/geometria_medias.pdf) · [Fuente LaTeX](revision/geometria_medias.tex)

## Qué está demostrado en la revisión

- La monotonía en cada argumento equivale a que el perfil η sea 1-Lipschitz. La equivalencia cubre perfiles con vértices, como el de la media máximo, y prescinde de hipótesis de diferenciabilidad.
- Para las medias de Gini, la condición clásica exacta de monotonía es **pq ≤ 0**, incluida la diagonal. Para la parametrización de Lehmer del manuscrito es **0 ≤ r ≤ 1**. La obra incluye la prueba y la referencia al resultado clásico.
- Se corrige una afirmación de la edición original: el perfil normalizado y su logaritmo tienen la misma segunda derivada en la igualdad. Sus coeficientes de cuarto orden pueden diferir.
- En la familia de medias definida por una distribución simétrica en [0,1], la curvatura en la igualdad es una varianza y el límite con un dato tendiendo a cero recupera la masa en el extremo 1. La media cuadrática queda fuera de esta familia porque su curvatura es 2.

## Convergencia de las iteraciones y cotas globales

Para dos medias continuas, simétricas, homogéneas e internas, todas las órbitas llegan a un límite común exactamente cuando la separación logarítmica disminuye estrictamente en toda pareja desigual. La demostración recupera la media invariante y da un intervalo de error en cada paso.

Para medias operatoriales simétricas, las derivadas de orden dos y cuatro fijan dos momentos de la medida de representación. Dos distribuciones explícitas producen las cotas inferior y superior en **todas** las parejas de entradas. Si ambas derivadas son cero, la fracción de la entrada mayor que sobrevive al llevar la menor a cero puede ser cualquier valor entre 0 y 1/6.

## Qué sigue abierto en esta obra

Los dos momentos determinan extremos, pero en general varias medias tienen los mismos datos locales. Identificar una media concreta de esa clase requiere información adicional sobre su perfil. La dinámica demostrada aquí se limita a dos entradas y a perfiles continuos.

## Verificación y alcance

El programa contrasta simbólicamente las derivadas de Gini, la expansión de cuarto orden y tres distribuciones discretas simétricas. El capítulo de operadores caracteriza la extensión de η mediante los momentos de Hausdorff de una transformación explícita de su perfil. Da las dos cotas óptimas de la cuarta derivada para cualquier curvatura admisible. El perfil η(u) = tanh⁴(u)/5 es una media escalar monótona con curvatura cero y queda excluido por su cuarta derivada. [Verificación del criterio y sus extremos](revision/verificar_momentos.py). [Verificador](revision/verificar_medias.py) · [Versión y procedencia](VERSION.md)
