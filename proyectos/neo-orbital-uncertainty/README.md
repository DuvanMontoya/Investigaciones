# Propagación de incertidumbre orbital para NEO

Física y astronomía · Anteproyecto revisado el 27 de noviembre de 2026

[Leer el PDF revisado](revision/incertidumbre_orbital.pdf) · [Fuente LaTeX](revision/incertidumbre_orbital.tex) · [Controles exactos](revision/verificar_protocolo.py)

## Qué está demostrado

- Cuando la época del encuentro depende del estado inicial, la derivada del mapa de encuentro incluye la variación temporal. El manuscrito deriva el término bajo la condición de transversalidad y muestra cómo cambia la sensibilidad orbital en un problema circular de dos cuerpos.
- La revisión calcula el hessiano del encuentro incluyendo el desplazamiento de su fecha y la derivada de los ejes móviles del plano-b. Para clones acotados que permanecen en la misma rama regular, el error absoluto medio es de orden cuadrático con la aproximación lineal y de orden cúbico con la cuadrática. El hessiano da además la primera corrección de la media.

- Para clones independientes entre sí y pareados entre los dos propagadores, se deriva el sesgo finito del estimador empírico del cuadrado de la distancia de energía. El artículo da un estimador insesgado mediante pares de índices distintos y precisa cómo informar sus posibles valores negativos.

- Con trayectorias independientes y marginales estacionarias, comparar clones de cadenas distintas da un estimador insesgado del cuadrado de la distancia de energía. El artículo calcula también el sesgo exacto al omitir solo la diagonal en una cadena binaria autocorrelacionada.
- Para clones gaussianos independientes, la ley de la distancia a una elipse estimada depende de si el clon intervino en el ajuste. Con diez clones en dos dimensiones, el umbral predictivo del 95 % es 11,0360. Usar 5,9915 deja la cobertura en 84,94 % para un clon nuevo.
- En el diseño de cuatro distribuciones, la distancia entre las dos mezclas diagonales detecta cambios opuestos de igual magnitud. Se demuestra una identidad que permite calcularla a partir de las seis distancias entre pares.

## Qué se comprobó

Se comprobaron simbólicamente el tiempo de paso y el hessiano en tres cruces circulares, incluido el término mixto entre el radio y la altura de la sección. Cerca de una tangencia, la curvatura radial crece como la distancia radial a la tangencia elevada a −3/2. En un ejemplo con dos clones, el error absoluto medio baja de 1,76 × 10⁻⁴ a 8,86 × 10⁻⁶ al incluir el término cuadrático. También se cotejaron las derivadas de los ejes del plano-b mediante tres rotaciones de prueba. Se enumeraron las 508 muestras binarias de tamaños 2 a 8 para un ejemplo con marginales idénticas. El estimador empírico del cuadrado tiene esperanza 4/n y el corregido, cero.

En el límite hiperbólico de dos cuerpos se cotejaron ambas coordenadas con signo del plano de encuentro, antes, durante y después del periastro. Se comprobaron 256 contrastes exactos entre mezclas binarias y se reprodujeron las coberturas gaussianas con 24 000 simulaciones de semilla fija. [Cálculos reproducibles](revision/verificar_protocolo.py)

## Qué sigue abierto

Faltan el cotejo del plano-b con efemérides planetarias perturbadas, la validación de los intervalos con cadenas aún fuera del régimen estacionario y el estudio de cobertura al repetir la generación de astrometría y el ajuste orbital. La cobertura calculada para clones gaussianos presupone independencia y un soporte de dimensión fija. Las cotas locales de propagación requieren que la nube permanezca en una sola rama regular. Queda por controlar la contribución de clones que cambian de rama o dejan de tener un encuentro. Las probabilidades históricas citadas para Apophis corresponden a sus respectivas fechas.

## Material de trabajo

- [Leer PDF](principal/anteproyecto_neo.pdf)
- [Fuente LaTeX](principal/anteproyecto_neo.tex)

- [Bibliografía del anteproyecto](principal/references.bib)
- [Compilación de la fuente](principal/README.txt)

## Versión conservada

2026-09-22

Anteproyecto original, con bibliografía. No se confunde con artículo terminado.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
