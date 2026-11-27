# Vida geométrica poligonal

Geometría discreta · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/vida_poligonal.pdf) · [Fuente LaTeX](revision/vida_poligonal.tex) · [Verificador](revision/verificar_poligonos.py)

## Qué está demostrado

Para la regla clásica B3/S23 con vecindad por lado, cualquier estado termina vacío. El mayor tiempo de extinción es 1 + ⌈(n−2)/2⌉ pasos y se alcanza al iniciar con todas las celdas vivas. Se demostró para todo n ≥ 3 y se enumeraron los 5456 estados del triángulo al heptágono. También se obtuvo una fórmula de área de cada celda exterior.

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
