# Observables geométrico-dinámicos en la esfera de formas de Kendall

Geometría y análisis · Revisión del 27 de noviembre de 2026

[PDF de la revisión](revision/formas_kendall.pdf) · [Fuente LaTeX](revision/formas_kendall.tex) · [Órbitas y huellas](revision/orbitas.csv) · [Verificador](revision/verificar_formas.py)

## Qué está demostrado

Las 90 rotaciones inducen transformaciones de Möbius invertibles. Con la convención antihoraria usual, el área orientada tiene signo opuesto a la coordenada Y de Hopf. Para cifras independientes uniformes, un solo paso reduce estrictamente la densidad de área en torno a los dos equiláteros. Esto demuestra que la medida uniforme de la esfera no es estacionaria.

Bajo cifras independientes uniformes, existe una única distribución estacionaria. No tiene átomos y su vector medio en la esfera es cero. Dos triángulos iniciales fijos sometidos a los mismos bloques aceptados se acercan casi seguramente a tasa exponencial, con exponente superior a lo sumo −1/54 por paso. La prueba obtiene también una cota explícita de convergencia para la ley de una órbita desde cualquier distribución inicial.

## Qué se reprodujo

A partir de un millón de cifras decimales certificadas para cada constante se reprodujeron los tres conteos de bloques aceptados y las tres normas del vector medio histórico. Se corrigieron las medias de |Y| para e y √2 a 0,46308720 y 0,46222436 con muestreo cada décimo paso. La geometría se cotejó con 360 rotaciones directas. Para repetir también las cuatro secuencias completas, ejecutar el verificador con `--millon` y gmpy2.

## Qué sigue abierto

Queda por establecer si la ley estacionaria admite densidad respecto al área, cómo se distribuye su masa en los lóbulos y qué resultados se trasladan a una secuencia determinista de cifras. Las pruebas históricas de dos muestras carecen de semilla e índices suficientes para reproducir sus valores exactos. Cualquier calibración nueva debe considerar la dependencia temporal de las órbitas. El manuscrito original de tres páginas sigue disponible en PDF.

## Material de trabajo

- [Leer PDF](originales/manuscript/main.pdf)

## Versión conservada

2026-06-11

Se conserva PDF y nota posterior; main.tex original no localizado.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
