# Anclaje de valuaciones en R²−c²

Teoría de números · Manuscrito v5

¿Cuándo puede R² − c² representarse como norma en un campo cuadrático? El artículo distingue las condiciones locales, la estructura del grupo de clases y el problema de contar soluciones globales.

## Resultados demostrados y comprobados

El artículo formula el primer y el segundo momento del número de normas de ideales para un discriminante fundamental fijo. La revisión desarrolla una consecuencia más fuerte del primer momento. Si su constante es AΔ y la del segundo momento es VΔ, entonces **VΔ ≥ 4AΔ²/3**. La prueba aplica sumación parcial al peso R antes de usar Cauchy–Schwarz. El factor 4/3 mejora la cota anterior AΔ².

Se revisaron el paso de los truncamientos al segundo momento y las hipótesis del resultado de Loughran y Matthiesen que interviene en las correlaciones. Se ejecutaron los cinco programas de auditoría de la v5. Las once tablas regeneradas distinguen identidades simbólicas, conteos finitos y aproximaciones a densidades locales.

[Artículo revisado](revision/anclaje_valuaciones.pdf) · [Fuente LaTeX](revision/anclaje_valuaciones.tex) · [Tablas de la nueva ejecución](revision/resultados/README.md)

## Descenso en los primos ramificados

En ocho de los nueve discriminantes de Heegner, multiplicar el radio por el primo ramificado multiplica por ese mismo primo cada corte admisible. La prueba da una identidad exacta de conjuntos. En el caso gaussiano, el número de cortes vale cero en cada radio 2ᵏ y dos en cada radio 5·2ᵏ. Incluso con el corrector local completo, el cociente normalizado vale cero en la primera familia y (2/5) log R en la segunda. Esto refuta la ley puntual histórica.

El descenso determina la fracción de cada momento que proviene de los radios con una valuación dada. Para Δ = −4 se obtiene **V₋₄ ≥ 12A₋₄²/7**. Para los otros siete campos, el artículo da la cota en función del primo ramificado. La cuestión abierta es la concentración para casi todo radio. Un programa independiente enumera normas mediante las ocho formas cuadráticas y contrasta cortes y momentos hasta R = 1024. [Prueba y fórmulas](revision/anclaje_valuaciones.pdf) · [Verificación](revision/verificar_descenso_ramificado.py)

## Edición del 25 de julio

La revisión identifica la ley global promediada de esta edición con el teorema de primer momento de la v5. Para el factor de respuesta local, el promedio de su potencia de exponente real s es finito exactamente cuando s > −1. En el umbral s = −1 crece como una constante explícita por log X. El único primo ramificado determina ese crecimiento. Se recalcularon las 45 celdas de la tabla para los nueve campos. La concentración del conteo normalizado en un conjunto de radios de densidad uno sigue abierta.

[Edición de julio revisada](revision/anclaje_edicion_julio.pdf) · [LaTeX](revision/anclaje_edicion_julio.tex) · [Verificador](revision/verificar_edicion_julio.py)

## Corrección del lema discreto de agosto

Para cualquier primo impar, el número de fallos locales en el intervalo se obtiene exactamente de la suma alternada de los dígitos de 2(R/pᵐ) − 1 en base p. El error de la aproximación de Haar a la densidad tiene orden a lo sumo logarítmico dividido por R. Se exhibe una familia que alcanza ese orden y refuta la cota histórica incluso para el primo 3 fijo. El control independiente enumera 2495 intervalos, coteja las diez filas de agosto y verifica 300 ejemplos de la familia.

[Manuscrito histórico corregido](revision/anclaje_historico.pdf) · [LaTeX](revision/anclaje_historico.tex) · [Verificador](revision/verificar_discrepancia.py). Se señalan en el PDF las figuras históricas pendientes de recuperación.

## Cuestiones abiertas

El primer momento determina la nueva cota inferior, pero la varianza respecto del modelo local requiere además un momento mixto. Tampoco se obtiene uniformidad en el discriminante ni una evaluación efectiva del valor exacto de VΔ. La revisión incluye los momentos globales y la relación entre el conteo discreto y las densidades locales en primos impares. El historial incluye la auditoría de un manuscrito anterior y sus conclusiones se aplican a esa versión.

## Lectura científica

La v5 distingue las normas de ideales de las normas de elementos. Para leer los resultados asintóticos, conviene empezar por las hipótesis de cada afirmación. El momento mixto necesario para justificar concentración alrededor del modelo local sigue abierto.

## Material de trabajo

- [Leer PDF](principal/Articulo_Anclaje_Valuaciones_Global_v5.pdf)
- [Fuente LaTeX](principal/Articulo_Anclaje_Valuaciones_Global_v5.tex)
- [Original del manuscrito auditado](auditoria_agosto/original/InvestigacionCompleta.tex)

- [Inventario de afirmaciones e hipótesis](principal/CLAIM_LEDGER_v5.csv)
- [Problemas abiertos](principal/LIMITACIONES_Y_PROBLEMAS_ABIERTOS_v5.md)
- [Cómo repetir las auditorías](principal/README_REPRODUCIBILIDAD_v5.md)
- [Versión 4 para comparación](historia/version-v4/Articulo_Anclaje_Valuaciones_Global_v4.pdf)

## Versión conservada

2026-07-24 v5; 2026-08-29 auditoría del manuscrito anterior

Se mantiene v5 para el artículo global. La versión editorial 0.1.0 del 25 de julio tiene título y alcance propios. También se recuperaron el original anterior al parche de agosto y el archivo maestro de una variante modular sin fecha documental.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
