# Propagación de incertidumbre orbital para NEO

Física y astronomía · Anteproyecto revisado el 27 de noviembre de 2026

[Leer el PDF revisado](revision/incertidumbre_orbital.pdf) · [Fuente LaTeX](revision/incertidumbre_orbital.tex) · [Controles exactos](revision/verificar_protocolo.py)

## Qué está demostrado

- Cuando la época del encuentro depende del estado inicial, la derivada del mapa de encuentro incluye la variación temporal. El manuscrito deriva el término bajo la condición de transversalidad y muestra cómo cambia la sensibilidad orbital en un problema circular de dos cuerpos.
- Para clones independientes entre sí y pareados entre los dos propagadores, se deriva el sesgo finito del estimador empírico del cuadrado de la distancia de energía. El artículo da un estimador insesgado mediante pares de índices distintos y precisa cómo informar sus posibles valores negativos.

## Qué se comprobó

Se comprobó simbólicamente el tiempo de paso y la derivada de la posición en una órbita circular. Se enumeraron las 508 muestras binarias de tamaños 2 a 8 para un ejemplo con marginales idénticas. El estimador empírico del cuadrado tiene esperanza 4/n y el corregido, cero.

## Qué sigue abierto

Faltan la validación del plano-b para encuentros planetarios, las pruebas de cobertura bajo cadenas dependientes y la estimación de la discrepancia con astrometría real. El caso circular y la enumeración binaria son controles metodológicos. Las probabilidades históricas citadas para Apophis corresponden a sus respectivas fechas.

## Material de trabajo

- [Leer PDF](principal/anteproyecto_neo.pdf)
- [Fuente LaTeX](principal/anteproyecto_neo.tex)

- [Bibliografía del anteproyecto](principal/references.bib)
- [Compilación de la fuente](principal/README.txt)

## Versión conservada

2026-09-22

Anteproyecto original, con bibliografía. No se confunde con artículo terminado.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
