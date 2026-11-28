# Máxima verosimilitud beta-binomial

**Edición para revisión externa · 28 de noviembre de 2026**

El manuscrito estudia grupos independientes con el mismo número conocido de ensayos y dos parámetros beta-binomiales positivos. Con tres ensayos responde cuándo existe un máximo interior y cómo recuperarlo exactamente. La segunda parte cuenta las soluciones críticas complejas para un número arbitrario de ensayos. [Manuscrito revisado en PDF](revision/beta_binomial_m3_investigacion.pdf) · [Fuente LaTeX](revision/beta_binomial_m3_investigacion.tex)

## Qué aporta y qué antecedentes se solapan

| Cuestión | Resultado evaluable en el manuscrito | Antecedente o límite |
| --- | --- | --- |
| Existencia y unicidad, tres ensayos | Si hay alguna observación de uno o dos éxitos, el máximo interior existe y es único exactamente cuando la varianza empírica con divisor N supera la varianza binomial ajustada. La demostración usa el signo de la Hessiana en los extremos de cada segmento de frecuencias estacionarias y la curvatura del perfil en la igualdad. | Bertoli-Barsotti y Paroli estudiaron la estimación y Bertoli-Barsotti trató expresamente la existencia. Queda pendiente confrontar sus hipótesis y sus afirmaciones de unicidad con las de este artículo. [Trabajo de 1991](https://aisberg.unibg.it/handle/10446/29124) · [Comunicación de 1994](https://aisberg.unibg.it/handle/10446/29156) · [Informe técnico 61 en el currículo del autor](https://www.unibg.it/sites/default/files/cv/27-12-2020/curriculum_per_sito_2020.pdf) |
| Ecuaciones de grado nueve | Se construye una ecuación en la concentración y se dan fórmulas racionales para los dos parámetros. En el dominio de máximo interior, su única raíz positiva da el máximo global. | Berend, Chernyavsky y Sapir ya muestran la eliminación directa en cada parámetro, seleccionan los dos factores de grado nueve y comprueban ejemplos racionales que se solapan. El manuscrito anunciado por los autores no pudo cotejarse en texto íntegro. [Código de los autores, versión del 22/10/2026](https://github.com/berend256/beta-binomial-MLE-nov25/blob/e15b66709b6d273c7d66953f306ea18bdff0f130/resultant_computation_n_is_3.py) |
| Imposibilidad de una fórmula por radicales | Para los conteos (3,1,2,5), se certifica S₉. Para (3,0,2,0), el factor mínimo del máximo tiene grupo S₅ aunque el eliminante completo conserva el grado nueve. Se demuestra por qué cada parámetro genera el cuerpo de la raíz. | Ver un factor de grado mayor que cuatro es insuficiente para deducir irresolubilidad. El argumento usa tipos de Frobenius y, para la afirmación geométrica S₉, un certificado adicional de discriminante. |
| Generalización a m ensayos | El grado genérico es m(5m−9)/2. La prueba cuenta las curvas de residuo cero, controla el rango de los scores y justifica el paso de parámetros a probabilidades. Se obtiene no resolubilidad para m ≥ 3 y grupo simétrico completo para m = 3, 4, 5, 6. | La técnica logarítmica de cálculo del grado tiene antecedentes generales. Lo específico aquí es la resolución de los residuos ligados de la beta-binomial y la deducción de los grupos. El grupo exacto para m ≥ 7 sigue abierto en el manuscrito. [Catanese et al.](https://arxiv.org/abs/math/0406533) · [Huh](https://doi.org/10.1112/S0010437X13007057) |
| Significación de la sobredispersión | Se obtiene una distribución condicional exacta para grupos de tres. Los dos ejemplos anteriores tienen máximo interior y sus colas condicionales respectivas son 5/3596 y 10/91. | El score estandarizado coincide con el estadístico de Tarone en este diseño. Las colas muestran que la existencia del máximo y la significación al 5 % responden preguntas distintas. [Tarone](https://doi.org/10.1093/biomet/66.3.585) |

## Qué conviene examinar en el dictamen

1. **¿La clasificación global cubre la frontera de igualdad y las categorías vacías?** Las pruebas de la sección sobre el máximo global reducen la negatividad de la Hessiana a dos caras representativas. El apéndice identifica los certificados de positividad. La prueba separa el caso de frecuencias únicamente en los extremos.
2. **¿El conteo complejo incluye todas y solo las ramas admisibles?** La prueba del grado explica por qué se añaden la recta del infinito y ciertas curvas excepcionales, comprueba el rango en esas curvas y determina que una fibra genérica no aporta ceros allí. La inversa por momentos factoriales justifica el grado para la imagen del modelo.
3. **¿Qué información da cada especialización modular?** Para m = 3 el discriminante separa el grupo geométrico del aritmético. Para m = 4, 5, 6 se comparan dos fibras sobre el mismo primo. En m = 18 la órbita de longitud 17 excluye un grupo geométrico resoluble y deja abierta su identificación exacta.
4. **¿Qué puede reivindicarse como novedad?** La comparación distingue lo que figura en el código público, los resultados contrastados con fuentes primarias y los antecedentes cuyo texto íntegro sigue pendiente. La datación del original conservado no acredita por sí sola prioridad pública.

## Reproducir los resultados

Desde la carpeta que contiene este archivo, con Python 3.10 o posterior, ejecute en un entorno con las siguientes versiones. La edición se verificó con Python 3.14, SymPy 1.14.0 y mpmath 1.3.0.

```sh
python -m pip install sympy==1.14.0 mpmath==1.3.0
python reproducir.py
```

La ejecución comprueba 17 huellas del paquete histórico, trabaja sobre copias temporales, regenera tres certificados JSON y ejecuta diez verificadores. En el control añadido, ambos eliminantes cartesianos coinciden exactamente con los obtenidos desde la concentración para (3,1,2,5). El recuento de Sturm cubre 450 tablas de frecuencias. Otra implementación, con aritmética de enteros de Python, reproduce los cinco perfiles de Frobenius impresos para S₉ y S₅. Los argumentos de dimensión, transversalidad y especialización se desarrollan en el texto y requieren juicio matemático. [Verificador añadido](revision/verificar_comparacion.py) · [Controlador completo](reproducir.py)

Para compilar, ejecute desde `revision` el siguiente comando hasta que el índice y las referencias se estabilicen. La bibliografía está incluida en el propio LaTeX.

```sh
pdflatex -halt-on-error -interaction=nonstopmode beta_binomial_m3_investigacion.tex
```

## Procedencia

La carpeta `revision` contiene el texto preparado para dictamen. La carpeta `principal` conserva la entrega del 20 de octubre, incluidas sus notas bibliográficas históricas y sus certificados. La huella SHA-256 del LaTeX histórico es `ba672e1a1bc55109e02c7c5134aedb8598128e27296d3fe1edd5cf53aed2617c` y coincide con el archivo entregado por separado. [Manifiesto histórico](principal/SHA256SUMS.txt) · [LaTeX original](principal/beta_binomial_m3_investigacion.tex)
