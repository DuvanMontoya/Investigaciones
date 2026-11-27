# Investigación reproducible: modelos alternativos al movimiento de Galileo (27/10/2026)

El archivo `Informe_investigacion_Galileo_2026.pdf` presenta una revisión experimental y estadística de tres fuentes: (1) doce observaciones históricas de Galileo transcritas por Dickey y Arnold (1995), (2) mediciones en cinco ensayos de béisbol y cinco ensayos de ping-pong publicados por Sharma, DeMairo y Liddawi (2026), y (3) tres medias publicadas en un artículo de Satta et al. (2026). Ninguna observación incluida en los CSV se ha generado mediante simulación. No se dispone del video crudo ni de todas las observaciones individuales de la tercera fuente.

## Fuentes

- Dickey, D. A. y Arnold, J. T. (1995), *Teaching Statistics with Data of Historic Significance: Galileo's Gravity and Motion Experiments*, Journal of Statistics Education: https://jse.amstat.org/v3n1/datasets.dickey.html
- Sharma, A., DeMairo, N. y Liddawi, R. (2026), *Analyzing Galileo's distance-time relationship for rolling motion on an inclined plane*. Repositorio público con datos originales: https://github.com/devangel77b/427bdemairo-lab1/tree/main/figures
- Satta et al. (2026), estudio del plano inclinado publicado en Acta IMEKO; consultar cita completa en el informe.

## Reproducción

Python 3.10+ con `numpy`, `pandas`, `scipy`, `matplotlib`, `Pillow` y `reportlab`. En la misma carpeta del material ejecutar, en este orden:

```bash
python -m pip install numpy pandas scipy matplotlib pillow reportlab
python analisis_galileo_reproducible.py
python bootstrap_galileo.py
python graficos_galileo.py
python crear_informe_galileo.py
```

El análisis contiene en su código las dos tablas CSV originales (béisbol y ping-pong), junto con las 12 parejas históricas, de modo que no hace falta conexión a internet. La salida incluye resultados por modelo, datos trazables, errores de validación cruzada, bootstrap por ensayos y figuras.

## Alcance y límites

- Las observaciones históricas son altura de liberación frente a alcance horizontal del proyectil, **no posiciones en función del tiempo**.
- Las 149 medidas modernas utilizables proceden de 10 ensayos con puntos sucesivos dependientes. La validación se agrupa por ensayo, para evitar evaluar con observaciones de un mismo recorrido a ambos lados de la partición.
- El modelo geométrico no cuadrático del experimento sin plataforma mejora claramente la predicción, pero **deriva de la mecánica clásica**: no refuta la aceleración constante.
- El repositorio moderno contiene ocho pares consecutivos de tiempos decrecientes para ping-pong; no es físicamente compatible con cronometraje acumulado perfecto, por lo que debe auditarse el método de extracción.
- La evaluación del artículo de Satta et al. usa solo tres medias y depende explícitamente de si los tiempos comparten el mismo origen temporal. No se infiere un cambio de las leyes de movimiento a partir de ese contraste.
- Los intervalos bootstrap son exploratorios: únicamente cinco ensayos independientes por objeto.

Este paquete facilita escrutinio, replicación y refutación independiente de los análisis; no constituye prueba de nueva ley fundamental de la mecánica.
