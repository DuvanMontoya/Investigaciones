# EMV binomial negativa: cuadratura global explícita

**Nota de trabajo de 20 de octubre de 2026.**

No se ha obtenido una expresión finita mediante funciones elementales o funciones especiales previamente establecidas. La fórmula demostrada conserva una integral. Tampoco se declara una imposibilidad general de expresarlo con funciones especiales.

## Resultados de esta entrega

1. Un solo contorno, construido explícitamente con los datos, sin resolver las raíces auxiliares del numerador de la derivada del score. Es válido para muestras enteras no negativas con media positiva y varianza empírica de divisor `n` mayor que la media.
2. Una obstrucción a transformar la función completa en `C exp(alpha*w) product((w-b_l)**gamma_l)` mediante un cambio **algebraico** de la variable. El alcance no incluye composiciones anidadas de funciones especiales ni todas las reformulaciones equivalentes de una ecuación.
3. Siete intervalos racionales de longitud `10^-28` con signos del score certificados por aritmética racional exacta. Esto certifica esos valores del estimador, no todos los decimales de la cuadratura ni todos los posibles datos.

El archivo `nota_cuadratura_global.pdf` contiene los enunciados, pruebas, hipótesis, fuentes y distinciones. `nota_cuadratura_global.tex` es su fuente completa. La originalidad de los resultados no está establecida mediante revisión bibliográfica exhaustiva ni revisión por pares. No se ha realizado verificación formal en un asistente de pruebas.

## Requisitos y ejecución

Python 3.10 o posterior. Versiones utilizadas registradas en `entorno.json`.

```bash
python -m pip install -r requirements.txt
python emv_global.py --dps 65 --panels 64 --output resultados_reproducidos.json
python certificar.py --input resultados_reproducidos.json --output intervalos_reproducidos.json --places 28
python comprobaciones.py
```

Para compilar la nota (fuentes Noto Serif y Lato, y paquetes indicados en el preámbulo):

```bash
lualatex nota_cuadratura_global.tex
lualatex nota_cuadratura_global.tex
```

Las fuentes tipográficas no se incluyen en el paquete. El PDF ya está renderizado.

## Uso con otros datos

```python
from emv_global import Data, GlobalContour
from certificar import certify_from_decimal

# Histograma: un cero, un uno y un siete.
data = Data.from_counts({0: 1, 1: 1, 7: 1})
contour = GlobalContour(data, dps=65)
I0, r_integral = contour.integral(panels=64)
p_integral = r_integral / (r_integral + contour.mu)

print('Control de número de ceros I0:', I0)  # identidad matemática I0 = 1
print('r aproximado:', r_integral)
print('p aproximado:', p_integral)

# La propuesta decimal se acepta solamente si se prueban signos exactos.
certificate = certify_from_decimal(data, contour.m.nstr(r_integral, 65), places=28)
print(certificate)
```

La bisección en `emv_global.py` es un verificador independiente. **No se utiliza para construir la altura, los límites, la malla de integración o el integrando.**

## Archivos de resultados

- `resultados_65.json`: siete evaluaciones con 65 dígitos internos, 64 paneles y comparación por bisección.
- `intervalos_certificados.json`: los siete intervalos, sus extremos y el número de términos necesarios para probar los signos exactos.
- `resultados_45_16paneles.json`: ensayo inicial, conservado para mostrar el error de cuadratura del ejemplo cercano a Poisson (aproximadamente `1.27e-7` de discrepancia relativa).
- `comprobaciones.json`: controles simbólicos y barridos numéricos de la cota de curvatura, la altura y su derivada. Los barridos no sustituyen las pruebas.
- `entorno.json`: versiones del entorno utilizado.

## Interpretación de las garantías

La integral exacta da el EMV. Su evaluación con `mpmath` es aproximada y no tiene automáticamente una cota de redondeo ni de cuadratura. La variable `I0` permite detectar algunos problemas, pero que `I0` sea próximo a 1 **no demuestra** por sí solo que todos los decimales de `I1` sean correctos.

El programa de certificación propone dos racionales usando la aproximación. Luego comprueba `S(left)>0>S(right)` por desigualdades de logaritmos expresadas exclusivamente como fracciones. Si no prueba los signos o el intervalo no encierra la raíz, termina con una excepción en vez de certificarlo.

Para nuevas muestras puede hacer falta aumentar `panels`, `dps`, o el máximo de términos de la certificación. No se demuestra optimalidad, velocidad superior a los métodos de raíces, ni complejidad uniforme. Un acuerdo numérico pequeño no es una prueba de prioridad científica.

## Resultado original que sigue pendiente

Encontrar una reducción finita, no tautológica, a una familia especial ya establecida, con la rama correcta y sin reemplazar la integral por el nombre de una inversa recién definida. La representación de esta entrega no debe citarse como si ya hubiera resuelto ese objetivo.
