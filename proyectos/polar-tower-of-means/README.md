# Apolaridad y torre polar de medias

**Edición para revisión externa · 28 de noviembre de 2026**

Robert Duan Montoya Cardona

[PDF revisado, 55 páginas](revision/torre_polar.pdf) · [Fuente LaTeX](revision/torre_polar.tex) · [Guía para el dictamen](REVISION_EXTERNA.md)

El manuscrito asocia una cadena de medias a las derivadas sucesivas de un polinomio. En el último nivel, cuatro raíces distintas determinan un mapa racional cúbico. ¿Para qué configuraciones los puntos críticos terminan recorriendo un ciclo? La sección 19 estudia esta pregunta sobre la esfera de Riemann.

## Qué demuestra la revisión

| Configuración | Resultado |
| --- | --- |
| Cuatro raíces distintas en una recta o circunferencia | Todas las órbitas críticas son finitas exactamente en la clase armónica. Sus dos críticos se intercambian. |
| Cuatro raíces complejas distintas cuyos críticos acaban en un ciclo de período dos | La clase armónica entra a tiempo cero. Ninguna entra por primera vez al primer paso. Una sola clase entra al segundo paso. Su invariante es **j = −108/5**. |
| Cerca de la cuaterna tetraédrica | Hay infinitas clases distintas con razones dobles algebraicas no reales. Sus críticos terminan en ciclos de dos puntos y se pueden elegir clases cuyos tiempos de entrada tienden a infinito. En la propia cuaterna tetraédrica los críticos llegan a puntos fijos. |

El mapa polar y la familia cúbica tienen antecedentes explícitos. La clasificación de los tiempos cortos y la prueba de acumulación están en los teoremas 19.7 y 19.8 de esta edición. [Familia cúbica de Gontmacher y colaboradores](https://nyjm.albany.edu/j/2021/27-63p.pdf) · [Mapa polar en Doyle y McMullen](https://math.dartmouth.edu/~doyle/docs/icos/icos.pdf)

## Qué sigue abierto

Para las cuaternas complejas falta clasificar todos los tiempos de entrada superiores a dos y todos los demás períodos eventuales. También quedan abiertas la clasificación general en grados superiores y las extensiones de la torre a colisiones de raíces y a varias variables.

Los tres verificadores contrastan la torre de medias, los cinco mapas platónicos y las identidades de la revisión cuártica. [Reproducir los controles](reproducir.py) · [Original de julio](principal/apolaridad_torre_polar_medias.pdf) · [Edición del 27 de noviembre](edicion_2026-11-27/torre_polar.pdf) · [Huellas de los nueve archivos de origen](ORIGINALES.sha256)

## Preguntas de la versión inicial resueltas en esta edición

- **Problema B.** Se construye un transporte entre las medidas uniformes sobre las raíces de un polinomio real y las de su derivada. La convexidad de la función recíproca demuestra que la media armónica aumenta al derivar. La igualdad caracteriza las listas constantes, incluso cuando se admiten raíces múltiples.
- **Problema A.** Una condición explícita de compatibilidad al eliminar una entrada caracteriza la cadena. Para cuatro o más entradas también se construyen cadenas distintas con los mismos extremos, orden, producto y dualidad.
- **Problema C.** Para las raíces de la unidad, los únicos puntos críticos son cero e infinito y forman un ciclo de longitud dos. Por conjugación proyectiva, esto resuelve todas las cúbicas complejas con tres raíces distintas. Para las configuraciones de vértices de los cinco sólidos platónicos, la revisión identifica todos los puntos críticos con los centros de las caras. En el tetraedro llegan a vértices fijos. En los otros cuatro sólidos recorren ciclos de dos centros opuestos. Se da una prueba uniforme y un control algebraico independiente de cada caso. [Verificador de los cinco mapas](revision/verificar_platonicos.py)

[Auditoría de julio](auditoria/Auditoria_2026-07-30.md) · [Procedencia](VERSION.md) · [Volver al perfil](../../README.md)
