# Anclaje de valuaciones — paquete de la versión 4.0

## Archivos principales

- `Articulo_Anclaje_Valuaciones_Global_v4.pdf`: manuscrito completo, 40 páginas.
- `Articulo_Anclaje_Valuaciones_Global_v4.tex`: fuente LaTeX autocontenida.

## Resultado nuevo de esta versión

Para cada discriminante cuadrático fundamental fijo `Delta != 1`, la versión 4.0 demuestra

```text
sum_{R<=X} N_Delta^id(R)^2
  ~ V_Delta X^3/(log X)^2,
```

con `0 < A_Delta^2 <= V_Delta < infinity`.

La prueba tiene cuatro componentes:

1. energía aditiva de la función indicadora de normas de ideales;
2. teorema de Loughran–Matthiesen para funciones multiplicativas frobenianas sobre cuatro formas lineales;
3. descomposición exacta de `N_Delta^id(R)` por el núcleo inerte;
4. control `L^2` de la cola de núcleos grandes.

La constante `V_Delta` queda definida como límite de una serie doble convergente de constantes de correlación explícitas. No se afirma, sin prueba adicional, que sea un único producto de Euler.

## Qué sigue abierto

El segundo momento no centrado no implica automáticamente

```text
N_Delta(R) ~ C_Delta H_Delta^loc(R) R/log R
```

para casi todo `R`. Para ello falta controlar el momento mixto

```text
sum N_Delta(R) H_Delta^loc(R) R/log R
```

y demostrar la cancelación exacta en la varianza centrada.

## Compilación

Requiere TeX Live. La bibliografía está incluida mediante `thebibliography`; no se usa BibTeX.

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  Articulo_Anclaje_Valuaciones_Global_v4.tex
```

También puede compilarse con varias pasadas de `pdflatex`.

## Experimento principal

```bash
python experimento_normas_global.py
```

Genera:

- `experimento_normas_global.csv`
- `resumen_experimento_global.csv`

## Auditoría específica del segundo momento

```bash
python segundo_momento_delta_m4.py
```

Genera:

- `segundo_momento_delta_m4.csv`

El programa usa una FFT para la convolución aditiva y verifica por cálculo directo una ventana inicial. También comprueba la identidad exacta mediante núcleos para varios radios.

Dependencias: `numpy`.

## Auditorías adicionales

```bash
python auditoria_matematica.py
python auditoria_ampliada.py
```

Generan los CSV locales, globales, ponderados, de campos generales y de momentos.

Dependencias: `numpy`, `sympy`, `mpmath`.

## Documentación

- `INFORME_AUDITORIA_v4.md`: revisión matemática, correcciones y límites.
- `CHANGELOG_v4.md`: cambios respecto de la versión 3.0.
- `PREFLIGHT_v4.txt`: inspección estructural del PDF.
- `CHECKSUMS_SHA256.txt`: huellas de los archivos entregados.

## Dependencias matemáticas externas principales

La prueba del nuevo segundo momento aplica:

- D. Loughran y L. Matthiesen, *Frobenian multiplicative functions and rational points in fibrations*, JEMS 26 (2024), 4779–4830.
- L. Matthiesen, *Linear correlations of multiplicative functions*, Proc. London Math. Soc. 121 (2020), 372–425.

El manuscrito enuncia con precisión la especialización utilizada. No reproduce la demostración completa de esos teoremas profundos.

## Nota de rigor

El paquete ha sido compilado, renderizado y auditado computacionalmente. Esto no sustituye una revisión por pares ni certifica prioridad bibliográfica. Antes de un envío formal deben añadirse afiliación, correo, ORCID y adaptación al estilo de la revista.
