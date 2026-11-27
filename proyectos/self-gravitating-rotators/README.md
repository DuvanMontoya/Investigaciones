# Rotadores autogravitantes de baja compacticidad

Física y astronomía · Revisión del 27 de noviembre de 2026

[Manuscrito revisado en PDF](revision/rotadores.pdf) · [Fuente LaTeX](revision/rotadores.tex) · [Verificador](revision/verificar_rotadores.py)

## Qué está demostrado

Si el indicador de un evento atraviesa cero con pendiente negativa de magnitud al menos m y hay margen positivo en el tramo previo, una perturbación uniforme de tamaño ε desplaza su primera llegada en a lo sumo ε/m. El artículo trata también empates, ausencia de eventos y contactos tangentes. Para un politropo esférico de índice uno, la corrección al cociente β/(q/3) se obtiene analíticamente como 4(1−6/π²)/3 en la aproximación de rotación lenta.

## Qué se comprobó por cálculo

- Se reprodujeron los parámetros derivados en los diez cuerpos de la tabla y se contrastaron los politropos de índices cero y uno con sus soluciones exactas.
- En Haumea, los semiejes nominales dan dos valores geométricos de 0,188301 y 0,207328. La masa y el período adoptados exigen 0,251398 en el mismo modelo homogéneo. Mantener fijos los dos semiejes mayores lleva a un cero geométrico entre 571,08 y 571,09 km para el menor. Es una prueba de sensibilidad. La ocultación mide la silueta proyectada y la inferencia tridimensional incorpora fotometría. [Ortiz et al., 2017](https://www.nature.com/articles/nature24051)
- Se reprodujo el conteo de los cinco eventos en los 128 721 puntos del atlas. En 92 368 puntos el ganador se conserva ante cualquier perturbación de hasta 0,01 en cada puntuación.

## Qué sigue abierto

Para clasificar físicamente una rama hacen falta configuraciones de equilibrio autoconsistentes y un análisis de estabilidad de los modos. El atlas muestra el comportamiento de puntuaciones sintéticas. El residuo nominal de Haumea carece de una probabilidad asociada sin un ajuste conjunto de forma y orientación. Los demás índices politrópicos de la tabla conservan la integración numérica de la v3.

## Material de trabajo

- [Leer PDF](principal/rabc_manuscrito_RABC_corregido_v3.pdf)
- [Fuente LaTeX](principal/rabc_manuscrito_RABC_corregido_v3.tex)

- [Generación de figuras y tablas](principal/scripts/generate_figures_and_data.py)
- [Parámetros observacionales](principal/data/observational_rotators_corrected.csv)
- [Jerarquía de umbrales](principal/figures/fig01_hierarchy.pdf)

## Versión conservada

2026-06-10 v3

Paquete corregido v3, posterior a v0.1, v1 y v2. Incluye las figuras y scripts originales.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
