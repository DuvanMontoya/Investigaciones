# Galileo: investigación fase II (27 de octubre de 2026)

## Resultado

La evidencia disponible **no confirma** una desviación reproducible de la ley cuadrática; sí muestra una discrepancia entre la aceleración empírica y un modelo sin pérdidas condicionado a una geometría de contacto idealizada, y una ambigüedad importante en los tiempos del segundo artículo de 2026.

Este material contiene cálculos reproducibles sobre mediciones publicadas, sin nuevos ensayos físicos y sin datos experimentales simulados.

## Fuentes originales

1. **Sharma, I., DeMairo, B. y Liddawi, A. (2026)**. *Analyzing Galileo's distance-time relationship for rolling motion on an inclined plane*. Journal of Science & Engineering. DOI [10.64804/yzsmqz88](https://doi.org/10.64804/yzsmqz88). Datos fuente: <https://github.com/devangel77b/427bdemairo-lab1/tree/main/figures> (béisbol y ping-pong, cinco recorridos cada uno; véase la licencia CC BY-NC 4.0 de la publicación).
2. **Satta, G. et al. (2026)**. *Time measurement and uncertainty in Galileo's inclined plane*. Acta IMEKO. DOI [10.21014/actaimeko.v15i3.2316](https://doi.org/10.21014/actaimeko.v15i3.2316). Las tres medias 579/600/606 ms fueron extraídas de la publicación y **no se consideran series crudas emparejadas**.
3. **D'Anna, M., Fuchs, H. U. y Corni, F. (2021)**. *Spheres rolling on an inclined track*. Physics Education. DOI [10.1088/1361-6552/ac015b](https://doi.org/10.1088/1361-6552/ac015b).

La tabla `galileo_2026_datos_originales_transcritos.csv` es una transcripción normalizada al formato largo, no el archivo original byte a byte, de `baseball_data.csv` y `pingpong_data.csv` del repositorio primario. Contiene 159 filas, 10 con inicio en cero, 149 con distancia positiva y tiempo registrado.

## Archivos y procedimientos

- `galileo_fase2_informe.pdf`: análisis físico-estadístico y protocolo (9 páginas).
- `galileo_fase2_reanalisis.py`: compara Galileo, curvatura adicional, calibración espacial y velocidad inicial; validación dejando ensayos completos fuera, extrapolación, auditoría metrológica y sensibilidad a recortes.
- `galileo_fase2_bootstrap.py`: 5.000 réplicas bootstrap con remuestreo de **trayectorias**, no de fotogramas.
- `galileo_fase2_figuras.py`: reconstruye gráficos a partir de las mediciones.
- `galileo_fase2_modelos.csv`: errores de ajuste, validación por ensayos y extrapolación.
- `galileo_fase2_mecanica_canaleta.csv`: predicción condicional con dos geometrías y dos momentos de inercia.
- `galileo_fase2_sensibilidad_exponente.csv`: exponente de potencia bajo exclusiones de la región inicial.
- `galileo_fase2_errores_por_ensayo.csv`: errores por recorrido retenido.
- `galileo_fase2_aceleracion_por_ensayo.csv`: estimadores por trayectoria.
- `galileo_fase2_bootstrap_5000.csv`: distribución empírica de los 5.000 remuestreos.
- `galileo_fase2_bootstrap_resumen.csv`: intervalos del 95 %.
- `galileo_fase2_predicciones.csv`: predicción observación por observación.
- `galileo_fase2_fig1_aceleraciones.png` etc.: gráficos de resultados.
- `galileo_fase2_protocolo_datos_vacios.csv`: estructura de columnas, **sin mediciones**.
- `galileo_fase2_informe.tex`: fuente editable del documento en LaTeX.
- `galileo_fase2_resultados.json`: indicadores y coeficientes derivados.
- `galileo_2026_auditoria_inconsistencias.csv`: ocho retrocesos temporales dentro de recorridos del ping-pong, producido en fase I y conservado aquí.

## Cómo ejecutar

Instalar Python 3.10+ con `numpy pandas scipy matplotlib`. Desde la carpeta que contiene el CSV fuente y los scripts, ejecutar:

```bash
python galileo_fase2_reanalisis.py
python galileo_fase2_bootstrap.py
python galileo_fase2_figuras.py
```

La semilla del bootstrap es fija (`20261027`). El análisis comprueba de entrada que hay 149 datos distintos del origen, procedentes de los dos tipos de pelota.

## Criterios de honestidad experimental

- La predicción teórica a 24° **no es una predicción completa** para la canaleta: se desconocen el contacto real, la rugosidad, las pérdidas y el momento de inercia real de cada pelota.
- Los intervalos bootstrap de aceleración solo reflejan variación entre 5 trayectorias por objeto. No incluyen sesgos de ángulo, calibración ni mecanismo de suelta.
- Un coeficiente cúbico en desplazamiento-tiempo puede surgir de errores de reloj o escala y no identifica física nueva sin calibraciones independientes.
- Los tres tiempos publicados por Satta et al. no son demostrablemente tiempos acumulados sobre un mismo recorrido; cualquier aceleración calculada combinándolos se presenta exclusivamente como **test condicional de inconsistencia**.
- El plan de 360 recorridos por aparato es una propuesta de diseño; no es un cálculo de tamaño muestral basado en potencia.

Para investigar una desviación fundamental se requiere un montaje nuevo, metrología trazable, caracterización de fuerzas y un laboratorio independiente. Estos datos no permiten declarar que las causas físicas clásicas hayan sido eliminadas experimentalmente.
