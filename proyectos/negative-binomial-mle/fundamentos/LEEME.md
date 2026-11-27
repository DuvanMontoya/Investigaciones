# Binomial negativa: del dato a la inversión exacta

Edición 1.0 · 17 de octubre de 2026

## Alcance matemático

Este material **no presenta una forma cerrada finita** del EMV en una familia convencional de funciones especiales. Presenta pruebas de representaciones integrales exactas, una construcción por cuadraturas para muestras generales y resultados estructurales. No afirma originalidad verificada ni verificación formal de las pruebas. El estado exacto del problema se explica en la portada, el balance inicial y los capítulos 21–22.

## Contenido

- `binomial_negativa_investigacion.pdf`: documento renderizado, 46 páginas y 16 figuras numeradas.
- `binomial_negativa_investigacion.tex`: fuente LaTeX completa y autocontenida. Todas las figuras y sus coordenadas están incluidas.
- `emv_binomial_negativa_012_integral.py`: evaluación de la integral real para frecuencias n0, n1, n2 y pruebas independientes por bisección.
- `emv_general_cuadraturas.py`: construcción de intervalos algebraicos y lentes, cuadratura compleja, comparación de candidatos y frontera de Poisson. Es un reproductor de investigación, no un optimizador de producción.
- `generar_datos.py`: regeneración de los datos de las figuras. Los ejemplos son sintéticos.
- `coordenadas.tex`: copia separada del bloque de coordenadas; no es necesaria para compilar el archivo principal.
- `resultados_cuadraturas_generales.json`: resultados de las siete pruebas ejecutadas, incluidos casos degenerados y de frontera.
- `verificacion_012.txt`: salida de las cinco comprobaciones de alta precisión y controles de frontera.
- `requirements.txt`: versiones del entorno Python utilizado para la reproducción.

## Compilar el documento

Se requiere LuaLaTeX y una distribución TeX suficientemente completa, por ejemplo TeX Live con los paquetes indicados en el preámbulo. En Overleaf, seleccionar **LuaLaTeX** como compilador.

```bash
lualatex -interaction=nonstopmode -halt-on-error binomial_negativa_investigacion.tex
lualatex -interaction=nonstopmode -halt-on-error binomial_negativa_investigacion.tex
```

También puede emplearse:

```bash
latexmk -lualatex -interaction=nonstopmode -halt-on-error binomial_negativa_investigacion.tex
```

Tipografías: Libertinus Serif (alternativa: Linux Libertine O), Inter (alternativa: DejaVu Sans), Latin Modern Math y DejaVu Sans Mono. Deben estar instaladas en el entorno de compilación. No se distribuyen archivos de fuentes. No hacen falta imágenes externas ni acceso a internet para generar las figuras.

## Reproducir los cálculos

Python 3 con `mpmath`, `sympy`, `numpy` y `scipy`:

```bash
python -m pip install -r requirements.txt
python emv_binomial_negativa_012_integral.py 2 0 1 --dps 60
python emv_binomial_negativa_012_integral.py 4 1 1 --dps 60
python emv_binomial_negativa_012_integral.py --self-test
python emv_general_cuadraturas.py 0 1 7 --dps 20 --paneles 16 --verificar
python emv_general_cuadraturas.py --pruebas
```

En el primer programa, los argumentos son **frecuencias**: n0, n1, n2. En el segundo, los argumentos son los **datos individuales**. El segundo programa puede requerir bastante más tiempo al aumentar el máximo observado, los dígitos o el número de paneles. Las pruebas del documento usaron 20 dígitos y 16 paneles para el contorno general. Para el caso 0,1,2 conviene usar la integral real especializada.

La opción `--verificar` agrega una bisección independiente: no se utiliza para construir el contorno ni el integrando. `I0` debe ser cercano a uno; si el campo `control_conteo` indica `revisar`, conviene incrementar paneles y precisión. La evaluación decimal no está certificada por intervalos. La selección final comparando verosimilitudes también es numérica en este programa; la definición matemática exacta aparece en el capítulo 19.

## Regenerar las figuras

```bash
python generar_datos.py
```

Esto escribe `coordenadas.tex`. Para actualizar además el bloque ya integrado en el archivo principal:

```bash
python generar_datos.py --actualizar-latex
```

Después, volver a compilar el LaTeX. La fuente principal se compila por sí sola; regenerar coordenadas es opcional.

## Garantías y límites

Las demostraciones no son resultados de una simulación. Las pruebas numéricas no son una demostración de las identidades. La coincidencia entre dos implementaciones no prueba originalidad ni certifica automáticamente todos los decimales. La cota de sumas de Riemann del capítulo 14 controla la discretización en aritmética exacta; certificar una implementación exigiría controlar también el redondeo.

El paquete no incluye datos personales, bases empíricas, imágenes de terceros ni archivos de fuentes. Los textos históricos están documentados en una bibliografía comentada que distingue fuentes leídas de fichas bibliográficas verificadas.
