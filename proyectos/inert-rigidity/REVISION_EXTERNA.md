# Rigidez inerte y espectros parabólicos · Guía para el dictamen

[Manuscrito revisado](revision/rigidez_inerte.pdf) · [Fuente LaTeX](revision/rigidez_inerte.tex)

## Pregunta y respuesta

La versión anterior proponía que, para una entrada uniforme en el semigrupo inerte hasta X, el número de primos distintos en (n² + 1)/2 satisface una ley de Erdős–Kac. La sección 7.3 da una prueba incondicional de esa afirmación, extiende la ley al conteo con multiplicidad y aplica la misma estimación analítica a salidas sin divisores pequeños. La prueba y la tabla ocupan las **páginas impresas 35–38**, correspondientes a las páginas 42–45 del archivo PDF.

| Resultado | Punto decisivo para el dictamen |
| --- | --- |
| Lema 7.4, distribución en progresiones | El indicador pertenece a la clase F(4,1). Para módulos con todos sus primos congruentes con 1 módulo 4, toda entrada inerte es invertible. La referencia para cada clase reducida es exactamente I(X)/φ(d), incluso si el módulo contiene potencias. El promedio del máximo error por clase se obtiene del teorema 1.8 de Fouvry y Tenenbaum. |
| Teorema 7.5, factores distintos | Para cada orden de momento k se usa el corte X elevado a 1/(8k). Los productos de hasta 2k primos siguen dentro del intervalo de distribución. Se comparan momentos factoriales con indicadores independientes, y el número de factores omitidos está acotado en términos de k. |
| Teorema 7.5, multiplicidades | La contribución esperada de las repeticiones es acotada. El argumento trata por separado las potencias pequeñas, los primos grandes y las potencias altas de primos pequeños. Esto basta para obtener la misma ley límite. |
| Teorema 7.6, salidas sin factores pequeños | El nivel $X^{49/100}$ y el corte $X^{23/100}$ dejan un parámetro 49/23, mayor que dos, en la criba lineal. El orden X/(log X)³ᐟ² vale para el conjunto que satisface ese corte. De allí se obtiene una cota inferior para todas las salidas de a lo sumo ocho factores. |

## Dependencias y alcance

La distribución media en progresiones es un teorema publicado. Se usan la definición 1.1, la reducción (1.16) para módulos impares y el máximo del teorema 1.8. La transición a los momentos sigue el método de Granville y Soundararajan. La contribución del manuscrito está en verificar esas hipótesis para este semigrupo y esta transformación, controlar las potencias primas y distinguir los alcances de las dos cribas. La prioridad bibliográfica de esta especialización queda para evaluación independiente. [Artículo de Fouvry y Tenenbaum](https://doi.org/10.1090/tran/8442) · [Método de momentos de Granville y Soundararajan](https://dms.umontreal.ca/~andrew/PDF/ErdosKac.pdf)

El teorema para las entradas primas 3 módulo 4 se conserva con su cota inferior de orden X/(log X)². El resultado para todo el semigrupo admite entradas compuestas y por ello permite una familia más numerosa. La ley central prueba que el número típico de factores crece. La fórmula conjetural de la primalidad requiere controlar individualmente las salidas con un solo factor. También siguen abiertos el orden óptimo del resto en la media de complejidades y la extensión del espectro a otras formas cuadráticas.

## Controles

- Se enumeraron las clases de raíces en 5, 13, 17, 25, 125, 169 y módulos compuestos. Sobre las unidades módulo 1105 se cotejaron los seis primeros momentos con el modelo independiente mediante fracciones exactas.
- Se contrastaron las 6000 entradas impares menores que 12 000 con factorización directa. Una criba por clases de raíces generó cuatro cortes hasta un millón, con sumas de factores distintos, factores con multiplicidad, segundos momentos y conteos de salidas primas. [Tabla](revision/factores_inertes.csv) · [Código](revision/verificar_ley_inerte.py)
- Se repitieron las comprobaciones de los primeros 1500 espectros y la tabla histórica completa. Hasta veinte millones se cuentan 2 431 863 entradas inertes y 176 143 salidas primas. También se reprodujeron las identidades de la criba anterior y las comprobaciones en 10 374 normas. [Verificador del espectro](revision/verificar_rigidez.py) · [Verificador geométrico](revision/verificar_normas.py)

Con Python 3 y SymPy, ejecutar `python -B reproducir.py` desde la raíz del paquete. Para repetir también el corte histórico de veinte millones, ejecutar `python -B revision/verificar_rigidez.py --completo`. El LaTeX incluye sus figuras y su bibliografía. Para recompilar, copiar la fuente a un directorio de trabajo y ejecutar `pdflatex -interaction=nonstopmode -halt-on-error rigidez_inerte.tex` hasta estabilizar índice y referencias.

Se conservan los doce archivos de origen, incluidas las notas de agosto, el manuscrito original, su PDF y la edición que sirvió de base a esta revisión. [Fuentes originales](ORIGINALES.sha256) · [Edición anterior](edicion_2026-11-27/README.md) · [Procedencia](VERSION.md)
