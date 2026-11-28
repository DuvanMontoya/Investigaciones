# Transformaciones iteradas de perfiles de distancia

Geometría métrica · Edición para revisión externa del 28 de noviembre de 2026

[Leer el PDF revisado, 8 páginas](revision/manuscrito_preliminar_arxiv.pdf) · [Fuente LaTeX](revision/manuscrito_preliminar_arxiv.tex) · [Guía para el dictamen](REVISION_EXTERNA.md)

## Antecedente de MADD

Pal, Mondal y Ghosh utilizaron las diferencias absolutas de distancias en clasificación. La ecuación (2) de Sarkar y Ghosh coincide término a término con una iteración para sus disimilitudes de base. Su lema 2 establece la propiedad de pseudométrica. El artículo estudia qué sucede al repetir esa transformación en una muestra finita. [Pal, Mondal y Ghosh](https://doi.org/10.1016/j.patrec.2016.01.018) · [Sarkar y Ghosh, ecuación (2) y lema 2](https://arxiv.org/pdf/1612.09121)

## Resultados demostrados

Toda órbita que parte de una pseudométrica converge a un límite con una o dos clases de distancia cero. Para cuatro puntos, cerca de una configuración de tres puntos agrupados y uno exterior, el factor óptimo de contracción en tres pasos es 1/2. Si X suma las tres distancias al exterior e Y las tres interiores, X > 6Y basta para conservar la separación. Tres valores sucesivos de Y permiten encerrar la distancia límite. También se obtiene continuidad de Hölder de exponente 1/4 en esa región.

Cuando una sola ubicación de un triángulo se observa r ≥ 2 veces, el manuscrito clasifica todas las particiones límite y sus distancias. En el triángulo de lados 1, 5 y 5, al repetir el vértice común a los lados 1 y 5, dos copias producen dos grupos a distancia 3, cinco hacen que todo colapse y seis producen una partición distinta a distancia 1/6. El artículo calcula además la tasa de convergencia en el umbral de colapso. Para la replicación uniforme también da la órbita exacta. [Verificación con matrices expandidas](revision/verificar_limites.py) · [Replicación uniforme](revision/verificar_replicacion.py)

## Qué cambia al añadir observaciones

Si se añaden h puntos a los n originales conservando sus distancias, el cambio de la distancia de perfiles de una pareja en una iteración es a lo sumo h/(n+h−2) veces su distancia inicial. El manuscrito demuestra que se alcanza la igualdad en una métrica estricta. También da una cota para varias iteraciones, otra uniforme para el límite anclado y un criterio suficiente para que una tanda de consultas conserve los k vecinos de una observación. En Pléyades se aplicó a quince vecinos con las coordenadas fijadas en entrenamiento. [Aplicación en Gaia](../gaia-distance-profile-validation/README.md)

## Cuestiones abiertas

Siguen abiertos el umbral óptimo de estabilidad, el mejor exponente de continuidad, las cuencas completas para cuatro puntos y una prueba de la contracción sin enumerar las ramas. También quedan por determinar tasas para otras multiplicidades y cotas informativas al añadir observaciones para todos los tiempos de la iteración libre. La evaluación de agrupamiento usó el número de clases conocido.

## Reproducción

Los cuatro verificadores cotejan las 2 556 ramas del certificado racional, las 28 medias de la tabla y 345 combinaciones de triángulo y multiplicidad. Pasaron además las 62 pruebas del código numérico. [Ejecutar los controles](reproducir.py) · [Huellas de los 44 archivos históricos](ORIGINALES.sha256)

## Material de la edición de origen

- [Leer PDF](principal/manuscrito_preliminar_arxiv.pdf)
- [Fuente LaTeX](principal/manuscrito_preliminar_arxiv.tex)
- [Auditoría histórica de octubre](auditoria_novedad/INFORME.md)

- [Verificador racional](principal/experiments/verificar_certificado_exacto.py)
- [Hipótesis y enunciados](principal/notas/teoremas_verificados.md)
- [Cuaderno de experimentos](principal/cuaderno_experimentos.ipynb)

## Versión conservada

2026-10-10 v0.2

Paquete v0.2, posterior a v0.1. Validaciones empíricas independientes se clasifican en otras carpetas.

## Estudios relacionados

[Redes ecológicas](../ecological-network-dynamics/README.md) · [Validación con Gaia](../gaia-distance-profile-validation/README.md)

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
