# Constantes espectrales de cribas sobre retículas cuadráticas imaginarias

Teoría de números · Revisión del 27 de noviembre de 2026

[Leer el artículo revisado](revision/cribas_normas.pdf) · [Fuente LaTeX](revision/cribas_normas.tex)

## Qué está demostrado

Para la norma en el anillo completo de enteros y un radio entero positivo fijo, el artículo calcula los factores locales en los tres tipos de primo. Demuestra la existencia y positividad de la densidad normalizada al hacer crecer primero la caja y después el límite de criba. En los enteros de Gauss, cambiar el radio de 1 a 5 multiplica esa constante por 16/21.

La cota de Bonferroni permite hacer crecer simultáneamente la caja y el límite de criba cuando log z · log log z = o(log H). La aproximación al producto local es uniforme en el radio y el discriminante. Para un campo fijo se calculan además los dos primeros momentos de la constante al variar el radio y se demuestra que su varianza límite es positiva.

## Qué se comprobó por cálculo

Las tres primeras cifras de la tabla histórica difieren de las que produce su propia fórmula. Para los discriminantes −3, −4 y −7 la expresión da 0,308701, 0,609409 y 0,660834, respectivamente. Se cotejaron dos métodos para evaluar L(1,χ) y se comprobaron por enumeración 462 conteos locales. Además se enumeraron 36 cajas completas y se verificaron por aritmética racional los momentos sobre un período de 105 radios en cuatro discriminantes. [Tabla recalculada](revision/constantes.csv) · [Verificador](revision/verificar_criba.py)

## Qué sigue abierto

La expresión del borrador depende sólo del discriminante. Su interpretación como densidad de otra estadística sigue sin demostración. La estimación uniforme demostrada controla la exclusión de divisores pequeños. La densidad de valores primos sigue abierta. El programa histórico identifica ocho discriminantes. Los tres ejemplos adicionales de esta edición están documentados como nuevos.

## Material de trabajo

- [Leer el borrador con la nota editorial](principal/cribas_borrador.pdf)
- [Fuente de la edición de lectura](principal/lectura_publica.tex)
- [Fuente LaTeX](principal/manuscript.tex)
- [Programa de la tabla](principal/compute_K_table.py)

## Versión conservada

2025-12-09 (chat)

Esqueleto LaTeX del chat. Conserva autores de ejemplo, pruebas esbozadas y apartados por completar. Incluye el script compute_K_table.py. Siguen pendientes refs.bib y la tabla histórica K_table.csv.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
