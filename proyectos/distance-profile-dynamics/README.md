# Transformaciones iteradas de perfiles de distancia

Geometría y análisis · Manuscrito v0.2 y código

¿Qué información conserva una distancia al sustituirla por la diferencia entre dos perfiles de distancias? El proyecto estudia la iteración del operador, sus puntos fijos y fenómenos de colapso.

## Resultados demostrados y comprobados

El operador lleva disimilitudes a pseudométricas. La constante de Lipschitz 2 es óptima incluso para métricas. Para cuatro puntos, la contracción local en tres iteraciones tiene razón óptima 1/2. La revisión prueba que X₀ > 17Y₀/2 basta para mantener la separación y obtener un límite positivo de tipo 3+1. El certificado abarca 2 556 ramas terminales. Las 28 medias descriptivas de la tabla se cotejaron con las 30 semillas de cada escenario.

La revisión también identifica dos antecedentes directos del uso de perfiles. El manuscrito demuestra que el coste de alinear testigos acota por arriba el transporte óptimo entre las dos distribuciones de distancias, con desigualdad estricta ya en el ciclo de cuatro vértices. [Dubnov et al. (2002)](https://doi.org/10.1023/A:1013631728342) · [Dubey et al. (2024)](https://doi.org/10.1214/24-AOS2368)

## Efecto exacto de las copias

La revisión deduce la actualización para multiplicidades arbitrarias. Para tres puntos, con distancias ordenadas A ≤ B ≤ C, repetir cada punto dos o más veces da el límite (0, B − A, B − A) y una fórmula para cada iteración. El triángulo de lados 1, 2 y 1 + √2 converge a cero con una observación por punto y a (0, 1, 1) cuando se duplican. Esta diferencia afecta a la partición final aun si las ubicaciones son idénticas. [Verificador con matrices expandidas](revision/verificar_replicacion.py)

## Qué cambia al añadir observaciones

Si se añaden h puntos a los n originales conservando sus distancias, el cambio de la distancia de perfiles de una pareja en una iteración es a lo sumo h/(n+h−2) veces su distancia inicial. El manuscrito demuestra que se alcanza la igualdad en una métrica estricta. También da una cota para varias iteraciones, otra uniforme para el límite anclado y un criterio suficiente para que una tanda de consultas conserve los k vecinos de una observación. En Pléyades se aplicó a quince vecinos con las coordenadas fijadas en entrenamiento. [Aplicación en Gaia](../gaia-distance-profile-validation/README.md)

## Cuestiones abiertas

Siguen abiertos el umbral óptimo de la vecindad estable, las cuencas de atracción completas, las tasas en dimensión superior y una prueba corta de la contracción sin enumeración. Los experimentos de agrupamiento usan el número de clases conocido.

[Leer la edición revisada](revision/manuscrito_preliminar_arxiv.pdf) · [Fuente LaTeX](revision/manuscrito_preliminar_arxiv.tex) · [Verificación de la revisión](revision/verificar_tabla.py)

## Lectura científica

En el régimen local de cuatro puntos con tres agrupados y uno aislado, el certificado establece que la energía interna al cabo de tres iteraciones es a lo sumo la mitad de la inicial. La conclusión depende de ese régimen. El verificador recorre las celdas con aritmética racional.

## Material de la edición de origen

- [Leer PDF](principal/manuscrito_preliminar_arxiv.pdf)
- [Fuente LaTeX](principal/manuscrito_preliminar_arxiv.tex)
- [Auditoría de novedad](auditoria_novedad/INFORME.md)

- [Verificador racional](principal/experiments/verificar_certificado_exacto.py)
- [Hipótesis y enunciados](principal/notas/teoremas_verificados.md)
- [Cuaderno de experimentos](principal/cuaderno_experimentos.ipynb)

## Versión conservada

2026-10-10 v0.2

Paquete v0.2, posterior a v0.1. Validaciones empíricas independientes se clasifican en otras carpetas.

## Estudios relacionados

[Redes ecológicas](../ecological-network-dynamics/README.md) · [Validación con Gaia](../gaia-distance-profile-validation/README.md)

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
