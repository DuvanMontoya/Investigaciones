# Proyecto Galileo — Fase III

**Fecha de cierre:** 27 de octubre de 2026.  
**Producto:** artículo científico de 13 páginas, escrito en LaTeX y compilado con LuaLaTeX.  
**Estado:** análisis exploratorio reproducible; no se ha detectado una nueva ley física.

## Contenido

- `articulo.pdf`: PDF de 13 páginas generado directamente desde el LaTeX, **no desde un procesador de textos**.
- `articulo.tex`: fuente completa en LaTeX moderno, con las ecuaciones, figuras, tablas, notas de limitación y protocolo científico.
- `referencias.bib`: bibliografía verificada por fuentes primarias / educativas, DOI y URLs.
- `datos/`: datos abiertos de Sharma, DeMairo y Liddawi (2026), siete filas históricas de Settle reproducidas por Harvard Project Physics y tres promedios publicados por Satta y colaboradores.
- `src/analisis_fase3.py`: ajuste de cinco modelos, leave-one-trial-out, extrapolación, 10.000 remuestreos por ensayos, auditorías y gráficos.
- `src/validar_ecuaciones.py`: validación numérica independiente de las inversas y soluciones de arrastre, límites y número de registros.
- `tablas/`: diez conjuntos exportados de métricas, predicciones y controles, incluidos resultados en JSON.
- `figuras/`: seis figuras originales elaboradas matemáticamente desde los modelos y datos.
- `VERIFICACION_SHA256.txt`: huellas de los archivos principales para comprobar integridad.

## Reproducción

### 1. Entorno Python

Python >= 3.10 con `numpy`, `pandas`, `scipy` y `matplotlib`.

```bash
python -m pip install numpy pandas scipy matplotlib
python src/analisis_fase3.py
python src/validar_ecuaciones.py
```

Los resultados exportados deben reproducir, salvo ligeras variaciones por plataforma y versión de los optimizadores, las tablas incluidas.

### 2. Compilación de LaTeX a PDF

Requiere `lualatex`, `biber` y los paquetes de LaTeX indicados en `articulo.tex`, junto con la familia de fuentes *Libertinus* (Serif/Sans/Mono/Math). Desde la raíz del proyecto:

```bash
lualatex -halt-on-error articulo.tex
biber articulo
lualatex -halt-on-error articulo.tex
lualatex -halt-on-error articulo.tex
```

El PDF distribuido es exactamente el resultado de esta compilación. Las figuras se regeneran con Python antes de compilar si se desea reproducir íntegramente la tubería.

## Auditoría e interpretación

- Hay **159 filas originales**, diez corresponden a la posición de origen y una fila de ping-pong carece de tiempo a 90 pulgadas. El análisis de distancia positiva utiliza **149 registros** distribuidos en diez recorridos.
- Ocho pasos temporales dentro de recorridos de ping-pong son decrecientes. Se conservaron para la auditoría; no se inventaron correcciones.
- Los siete datos de Settle no están expresados en tiempo SI sino en mL de agua recogida. La proporcionalidad tiempo-volumen supone caudal aproximadamente constante.
- Las tres medias publicadas por Satta (2026) **no son marcas sincronizadas de una misma trayectoria**. No se calculó una aceleración física a partir de sus diferencias.
- La investigación de Qian et al. (PNAS 2025) se cita como **contraste conceptual independiente**, no como datos reestimados en esta fase. El repositorio de origen está enlazado en la bibliografía.
- Los modelos comparados tienen restricción física de resistencia no negativa, incluyendo su límite en cero. Los errores de predicción por recorridos independientes no demuestran ventaja significativa de una generalización frente a Galileo.
- El código numérico verifica funciones y datos; **no sustituye ningún experimento físico nuevo**.

## Fuentes

1. Sharma, DeMairo, Liddawi (2026): https://doi.org/10.64804/yzsmqz88; CSV de ensayos: https://github.com/devangel77b/427bdemairo-lab1
2. Settle (1961): https://doi.org/10.1126/science.133.3445.19; reproducción del conjunto de siete datos: https://files.eric.ed.gov/fulltext/ED071886.pdf, guía docente de 1968.
3. Satta et al. (2026): https://doi.org/10.21014/actaimeko.v15i3.2316
4. Qian, Jung, Mahadevan (2025): https://doi.org/10.1073/pnas.2417161122; código y experimentos: https://github.com/dq219/phase-transitions-and-topology-in-rolling

## Notas de atribución

Los nombres y créditos de las publicaciones originales deben conservarse. Este paquete reorganiza y analiza cifras publicadas y contiene figuras y código de análisis propios; no pretende cambiar licencias ni atribuir los datos históricos a un autor nuevo. Para redistribuciones adicionales, revisar las licencias de las fuentes correspondientes.
