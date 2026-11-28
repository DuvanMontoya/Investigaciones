# Cálculo Residual de Escalas

Análisis asintótico · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/escalas.pdf) · [Fuente LaTeX](revision/escalas.tex) · [Verificador](revision/verificar_escalas.py)

## Qué está demostrado

En una escala fijada, una expansión finita en potencias positivas con resto que tiende a cero tiene coeficientes y exponentes únicos. Un filtro de desplazamientos geométricos recupera la constante si se conoce el espectro. Para este filtro basta que el resto tienda a cero. Dos escalas asintóticamente equivalentes pueden dar profundidades distintas o hacer que la expansión de potencias deje de existir.

Para una suma exacta con a lo sumo M potencias, 2M+1 muestras geométricas determinan tanto el número de términos como los exponentes, los coeficientes y la constante. Se demuestra que 2n muestras pueden ser insuficientes incluso si ya se sabe que hay n términos.

Con un error máximo conocido por muestra, una cota para la separación de los nodos y un peso mínimo, se dan umbrales explícitos para recuperar el orden y acotar los errores de los exponentes, las amplitudes y la constante.

## Qué se comprobó por cálculo

El verificador contrasta las cotas en 808 patrones extremos de ruido acotado, incluidos espectros con pesos de ambos signos, y comprueba las identidades de interpolación para órdenes del uno al seis.

## Qué sigue abierto

Quedan por determinar las constantes óptimas de estabilidad y cómo elegir la malla bajo un modelo estadístico del ruido. Un resto sin cota cuantitativa puede reproducir datos arbitrarios en una ventana finita, por lo que los datos de esa ventana no identifican el espectro.

## Material de trabajo

- [Abrir material](originales/notas/Pasted%20text%2812%29.txt)

## Versión conservada

2026-07-06

Nota original pegada en el chat, sin documento LaTeX independiente.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
