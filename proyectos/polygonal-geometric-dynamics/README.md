# Vida geométrica poligonal

Geometría discreta · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/vida_poligonal.pdf) · [Fuente LaTeX](revision/vida_poligonal.tex) · [Verificador](revision/verificar_poligonos.py)

## Qué está demostrado

Para la regla B3/S23 con contacto por lado, toda triangulación central lleva al estado vacío. Si el árbol dual de los triángulos centrales tiene diámetro d, el máximo tiempo de extinción es 2 + ⌊d/2⌋ pasos y se alcanza al comenzar con todas las celdas vivas. La fórmula vale también con puntos laterales móviles si se mantiene la triangulación.

Entre las triangulaciones de un polígono de n lados, el menor tiempo máximo es ⌈log₂ n⌉. El abanico del simulador alcanza el mayor, 1 + ⌈(n−2)/2⌉. El verificador contrastó la fórmula en 2055 triangulaciones de tres a diez lados y probó 187 792 pares de triangulación y estado inicial hasta siete lados. La nota demuestra además la fórmula de área de las celdas exteriores.

## Simulador revisado

El indicador de ciclos mide el intervalo entre visitas consecutivas. Un punto fijo conserva período uno. En la regla ponderada con deriva geométrica se identifica la dependencia de la geometría. Se verificaron ambos casos en Chromium. [Abrir el simulador](https://duvanmontoya.github.io/Investigaciones/vida-poligonal/) · [Código publicado](../../docs/vida-poligonal/app.js)

## Qué sigue abierto

El teorema cubre contacto por lado y regla clásica. Falta clasificar los ciclos de la regla ponderada y los de la vecindad por vértice. La memoria de 500 máscaras limita la detección de ciclos largos en el simulador.

## Material de trabajo

- [Abrir material](originales/prototipo/index.html)

- [Implementación del prototipo](originales/prototipo/app.js)

## Versión conservada

2026-07-08

Código original; no fuente LaTeX localizada.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
