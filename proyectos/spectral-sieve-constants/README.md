# Cribas sobre normas cuadráticas imaginarias

Edición para revisión externa del 28 de noviembre de 2026

[PDF revisado, 9 páginas](revision/cribas_normas.pdf) · [Fuente LaTeX](revision/cribas_normas.tex) · [Guía para el dictamen](REVISION_EXTERNA.md)

Para un radio entero positivo se criban los valores de 4R² − N(c) en la retícula de enteros de un cuerpo cuadrático imaginario. La pregunta es cuánto cambia la frecuencia al variar R, y cuándo se puede interpretar la constante de la criba como un factor en el número de puntos que producen un primo.

## Qué se demuestra en esta edición

- Para cada campo fijo se determina la distribución límite de la constante cuando el radio recorre los enteros hasta T. La ley tiene masa positiva en todo intervalo abierto del semieje positivo, carece de átomos y todos sus momentos complejos admiten un producto explícito. El argumento utiliza la factorización por los divisores del radio y la teoría clásica de funciones aritméticas aditivas.
- Para los enteros de Gauss, el producto local coincide con la serie singular del problema clásico de un primo más dos cuadrados al retirar el factor de Mertens. El equivalente en el disco procede de resultados publicados. Se deducen la ley del conteo positivo normalizado y la media acumulada en los radios.
- Para el signo x² + y² − 4R² y radio fijo, los puntos de la caja de semilado H que dan primos tienen orden H²/log H. La multiplicidad media por primo distinto tiene orden √log H. Con R = 5 y H = 48 se obtienen 768 puntos y 86 primos distintos. [Controles por enumeración y por divisores](revision/verificar_radios.py)

## Qué se comprobó por cálculo

Las tres primeras cifras de la tabla histórica difieren de las que produce su propia fórmula. Para los discriminantes −3, −4 y −7 la expresión da 0,308701, 0,609409 y 0,660834, respectivamente. Se cotejaron dos métodos para evaluar L(1,χ) y se comprobaron por enumeración 462 conteos locales. Además se enumeraron 36 cajas completas y se verificaron por aritmética racional los momentos sobre un período de 105 radios en cuatro discriminantes. [Tabla recalculada](revision/constantes.csv) · [Verificador](revision/verificar_criba.py)

## Qué sigue abierto en el manuscrito

Falta determinar el coeficiente asintótico exacto para el conteo con multiplicidades en la caja cuadrada y tratar de igual modo las cajas que recortan el disco positivo al crecer el radio. También falta situar bibliográficamente las deducciones específicas para la sucesión 4R². La expresión histórica que sólo depende del discriminante exigiría otra estadística precisa para admitir una interpretación como densidad. El contraejemplo de los radios 1 y 5 y las cifras corregidas se conservan en la edición. [Tabla recalculada](revision/constantes.csv)

[Reproducir los controles](reproducir.py) · [Borrador histórico](principal/manuscript.tex) · [Edición del 27 de noviembre](edicion_2026-11-27/cribas_normas.pdf) · [Procedencia](VERSION.md) · [Diez huellas de origen](ORIGINALES.sha256)

[Versión de lectura del borrador](principal/cribas_borrador.pdf) · [Volver al catálogo](../../docs/catalogo.html#p04)
