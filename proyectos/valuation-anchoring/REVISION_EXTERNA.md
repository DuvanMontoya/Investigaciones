# Anclaje de valuaciones en la familia R² − c²

Edición de trabajo para dictamen del 28 de noviembre de 2026 · Robert Duan Montoya Cardona

[Manuscrito revisado](revision/anclaje_valuaciones.pdf) · [Fuente LaTeX](revision/anclaje_valuaciones.tex) · [Edición v5 original](principal/Articulo_Anclaje_Valuaciones_Global_v5.pdf)

## Pregunta matemática

Para un radio entero R, el artículo cuenta los enteros c entre 1 y R − 1 para los que R² − c² es norma de un ideal entero del campo cuadrático de discriminante Δ. Cada c cuenta una vez aunque haya varias representaciones. En los nueve campos imaginarios de número de clase uno, este criterio también describe las normas positivas de elementos enteros. El factor local H recoge cómo cambia la densidad local cuando cambia la factorización de R.

## Qué cambia en esta edición

| Afirmación | Alcance | Cómo se obtiene |
| --- | --- | --- |
| Existe el primer momento del conteo restringido a los múltiplos de Q | Para cada módulo Q fijo en los nueve campos estudiados | Se restringe el radio antes de contar cada núcleo inerte. El triángulo resultante tiene dos formas lineales independientes. La cota cuadrática de la cola permite recuperar la suma completa. |
| El conteo ponderado por H tiene un término principal positivo | Los nueve campos, con Δ fijo | El coeficiente J es una serie absolutamente convergente de primeros momentos en múltiplos. La inversión de Möbius y la estimación uniforme por Cauchy–Schwarz justifican la suma. |
| El error cuadrático centrado tiene coeficiente W ≥ 0 | Misma hipótesis, a escala X³/log² X | Se combinan el segundo momento del conteo, el segundo momento del modelo y el momento mixto. Una discrepancia en un solo módulo fijo daría una cota estrictamente positiva para W. |
| El primo ramificado aporta un factor separable a J | Ocho campos con descenso exacto. Se excluye Δ = −8 de esta afirmación | En Δ = −4 el factor es 6/7. La serie que queda depende de los demás módulos. |

El aporte de esta edición es el paso desde correlaciones a módulo fijo hasta el momento con el factor local completo. El resultado de correlación para funciones multiplicativas frobenianas se debe a Loughran y Matthiesen. Su teorema 1.9, pp. 4783–4784, permite tratar las dos formas de coeficientes (0, 1) y (α, −1) en una región convexa. El marco general de correlaciones y la aritmética de las normas tienen antecedentes independientes. La prioridad de los enunciados específicos de esta familia queda sujeta a evaluación bibliográfica externa. [Loughran y Matthiesen](https://doi.org/10.4171/JEMS/1374) · [Matthiesen](https://doi.org/10.1112/plms.12309)

## Qué sigue abierto

1. Determinar si W se anula. Esa igualdad implicaría que el modelo local predice el conteo con error relativo tendente a cero en un conjunto de radios de densidad natural uno. Las dos sucesiones gaussianas excepcionales del artículo descartan extender esa conclusión a todos los radios.
2. Evaluar las constantes con un error numérico certificado. La cota de la cola de la serie de J controla el truncamiento en los módulos. La velocidad a la que cada primer momento en un módulo fijo se aproxima a su límite requiere un argumento adicional.
3. Determinar el soporte de las normas principales en grupos de clases no triviales y obtener estimaciones uniformes al variar Δ.

## Puntos concretos para el dictamen

- En la subsección 12.10, **El momento mixto en los nueve campos de clase uno** (pp. 39–41, lema 12.18 a corolario 12.21), verificar la equivalencia entre las restricciones en R y el múltiplo de mcm(Q, d/mcd(d, 2)). La desigualdad estricta en la variable a excluye la diagonal.
- Revisar los dos pasos al límite. Para cada Q se eliminan primero los núcleos grandes en la escala del primer momento. Después se eliminan los módulos grandes con la suma de los coeficientes absolutos de Möbius divididos por la raíz del módulo.
- Contrastar los coeficientes 2/3 y 1/3 de la sumación parcial y el signo del término cruzado en W. El corolario de la constante centrada da una prueba necesaria independiente en cada módulo.
- Examinar la identificación de la contribución ramificada y la excepción de Δ = −8. Los controles finitos contrastan estas identidades mediante una enumeración de normas de elementos.

## Reproducción y procedencia

Desde la raíz de este paquete, con Python, NumPy y SymPy instalados, ejecutar `python -B reproducir.py`. El control nuevo usa únicamente la biblioteca estándar. Contrasta 240 radios y 240 módulos por campo con aritmética exacta. Los cinco programas de la v5 se ejecutan a través del verificador de tablas en un directorio temporal. Este comprueba las once tablas, celda por celda, con tolerancia para salidas de punto flotante. También se ejecutan los controles de la edición de julio, del descenso ramificado y de la discrepancia entre conteo discreto y densidad de Haar. [Programa del momento mixto](revision/verificar_momento_mixto.py) · [Tablas](revision/resultados/README.md)

Para compilar en una copia de trabajo, ejecutar en `revision/` los comandos `pdflatex anclaje_valuaciones.tex`, `biber anclaje_valuaciones` y dos pasadas adicionales de pdfLaTeX. La fuente usa la bibliografía de `principal/`, las fuentes NewTX y los símbolos de TX Fonts.

Las 87 huellas corresponden a los 87 archivos de la carpeta de procedencia. El PDF, la fuente y la ficha de la revisión del 27 de noviembre se guardan en `edicion_2026-11-27/`. La v5 y los materiales de las auditorías anteriores conservan sus propios enunciados y fechas. [Huellas de los originales](ORIGINALES.sha256) · [Ficha de procedencia](VERSION.md)
