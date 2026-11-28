# Anclaje de valuaciones en la familia R² − c²

**Edición para revisión externa · 28 de noviembre de 2026**

[Leer el PDF revisado, 48 páginas](revision/anclaje_valuaciones.pdf) · [Fuente LaTeX](revision/anclaje_valuaciones.tex) · [Guía para el dictamen](REVISION_EXTERNA.md)

El manuscrito cuenta cuántos cortes enteros c de un radio R dan una norma cuadrática R² − c². Para cada discriminante fundamental fijo obtiene las escalas del primer y segundo momento del conteo de normas de ideales. En los nueve campos imaginarios de número de clase uno también se pueden interpretar como normas de elementos.

## Resultado de esta edición

En esos nueve campos, el promedio que combina el conteo con la corrección aritmética local tiene una constante positiva. La demostración la expresa como una serie absolutamente convergente de primeros momentos sobre los múltiplos de cada entero. Esto determina el coeficiente principal del error cuadrático del modelo local. Para el campo gaussiano, el primo 2 aporta un factor exacto de 6/7 a la serie del momento mixto.

## Pregunta abierta

¿Se anula el coeficiente del error cuadrático? Una respuesta afirmativa demostraría que el modelo predice el conteo con error relativo tendente a cero para casi todos los radios. Una discrepancia en un solo módulo fijo bastaría para dar una respuesta negativa a la pregunta sobre el coeficiente. La revisión incluye la desigualdad que permitiría certificarla.

## Reproducción y originales

Los controles reproducen once tablas de la v5 y contrastan el momento mixto mediante enumeración exacta en los nueve campos. La guía recoge el alcance de las pruebas, los antecedentes y las cuestiones para el árbitro. [Ejecutar los controles](reproducir.py) · [Ver las tablas](revision/resultados/README.md)

[PDF de la v5 original](principal/Articulo_Anclaje_Valuaciones_Global_v5.pdf) · [Fuente original](principal/Articulo_Anclaje_Valuaciones_Global_v5.tex) · [Revisión anterior](edicion_2026-11-27/anclaje_valuaciones.pdf) · [Inventario de huellas de los 87 archivos de origen](ORIGINALES.sha256)

## Descenso en los primos ramificados

En ocho de los nueve discriminantes de Heegner, multiplicar el radio por el primo ramificado multiplica por ese mismo primo cada corte admisible. La prueba da una identidad exacta de conjuntos. En el caso gaussiano, el número de cortes vale cero en cada radio 2ᵏ y dos en cada radio 5·2ᵏ. Incluso con el corrector local completo, el cociente normalizado vale cero en la primera familia y (2/5) log R en la segunda. Esto refuta la ley puntual histórica.

El descenso determina la fracción de cada momento que proviene de los radios con una valuación dada. Para Δ = −4 se obtiene **V₋₄ ≥ 12A₋₄²/7**. Para los otros siete campos, el artículo da la cota en función del primo ramificado. La cuestión abierta es la concentración para casi todo radio. Un programa independiente enumera normas mediante las ocho formas cuadráticas y contrasta cortes y momentos hasta R = 1024. [Prueba y fórmulas](revision/anclaje_valuaciones.pdf) · [Verificación](revision/verificar_descenso_ramificado.py)

## Edición del 25 de julio

La revisión identifica la ley global promediada de esta edición con el teorema de primer momento de la v5. Para el factor de respuesta local, el promedio de su potencia de exponente real s es finito exactamente cuando s > −1. En el umbral s = −1 crece como una constante explícita por log X. El único primo ramificado determina ese crecimiento. Se recalcularon las 45 celdas de la tabla para los nueve campos. La concentración del conteo normalizado en un conjunto de radios de densidad uno sigue abierta.

[Edición de julio revisada](revision/anclaje_edicion_julio.pdf) · [LaTeX](revision/anclaje_edicion_julio.tex) · [Verificador](revision/verificar_edicion_julio.py)

## Corrección del lema discreto de agosto

Para cualquier primo impar, el número de fallos locales en el intervalo se obtiene exactamente de la suma alternada de los dígitos de 2(R/pᵐ) − 1 en base p. El error de la aproximación de Haar a la densidad tiene orden a lo sumo logarítmico dividido por R. Se exhibe una familia que alcanza ese orden y refuta la cota histórica incluso para el primo 3 fijo. El control independiente enumera 2495 intervalos, coteja las diez filas de agosto y verifica 300 ejemplos de la familia.

[Manuscrito histórico corregido](revision/anclaje_historico.pdf) · [LaTeX](revision/anclaje_historico.tex) · [Verificador](revision/verificar_discrepancia.py). Se señalan en el PDF las figuras históricas pendientes de recuperación.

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
