# Apolaridad y torre polar de medias

Una lista de raíces positivas determina una cadena de medias, desde la aritmética hasta la armónica. El artículo la realiza mediante las raíces de las derivadas sucesivas de un polinomio y estudia el mapa racional asociado a su forma binaria.

[Leer el manuscrito revisado (PDF)](revision/torre_polar.pdf) · [Fuente LaTeX](revision/torre_polar.tex)

## Preguntas de la versión inicial resueltas en esta edición

- **Problema B.** Se construye un transporte entre las medidas uniformes sobre las raíces de un polinomio real y las de su derivada. La convexidad de la función recíproca demuestra que la media armónica aumenta al derivar. La igualdad caracteriza las listas constantes, incluso cuando se admiten raíces múltiples.
- **Problema A.** Una condición explícita de compatibilidad al eliminar una entrada caracteriza la cadena. Para cuatro o más entradas también se construyen cadenas distintas con los mismos extremos, orden, producto y dualidad.
- **Problema C.** Para las raíces de la unidad, los únicos puntos críticos son cero e infinito y forman un ciclo de longitud dos. Por conjugación proyectiva, esto resuelve todas las cúbicas complejas con tres raíces distintas. Para las configuraciones de vértices de los cinco sólidos platónicos, la revisión identifica todos los puntos críticos con los centros de las caras. En el tetraedro llegan a vértices fijos. En los otros cuatro sólidos recorren ciclos de dos centros opuestos. Se da una prueba uniforme y un control algebraico independiente de cada caso. [Verificador de los cinco mapas](revision/verificar_platonicos.py)

## Clasificación de las cuárticas con raíces en una circunferencia o recta

Para cuatro raíces distintas sobre una circunferencia o recta, todos los puntos críticos tienen órbita finita exactamente cuando la cuaterna es armónica. Esto equivale a que alguna ordenación tenga razón doble 2. Incluye todas las listas de cuatro raíces reales positivas. En la clase armónica los dos críticos se intercambian. En las demás, una coordenada real de la órbita se acerca estrictamente a su límite y nunca lo alcanza.

Para cuatro raíces complejas arbitrarias, la simetría reduce la prueba a seguir una sola órbita de un mapa racional explícito. Una razón doble trascendente excluye la finitud poscrítica. La demostración y su verificador están en la edición revisada.

## Cálculos y alcance

Se corrigió la pendiente de la recta que une el vértice con el punto (0,4) en la figura parabólica. Su intersección con el eje es 8/5. Un verificador exacto contrasta el polinomio característico de la compresión con la derivada, la desigualdad armónica y la identidad de eliminación en 80 listas de raíces positivas, incluidas listas con repeticiones. [Verificador](revision/verificar_torre.py)

## Qué sigue abierto\n\nQuedan abiertas la clasificación de las cuárticas con razón doble algebraica no real, la clasificación general en grados superiores, la compactificación en colisiones y la extensión a varias variables. La revisión de noviembre se concentra en los problemas A–C y en la cancelación de factores del mapa con multiplicidades. [Auditoría de julio](auditoria/Auditoria_2026-07-30.md) · [Versión y procedencia](VERSION.md)
