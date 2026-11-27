# Firma dinámica de distancias en redes ecológicas

Redes y computación · Revisión del 27 de noviembre de 2026

[Leer el PDF revisado](revision/transferencia_redes.pdf) · [Fuente LaTeX de la revisión](revision/transferencia_redes.tex)

## Qué está comprobado

Se calcularon las similitudes de Jaccard entre los 54 sitios a partir de la matriz de taxones de los autores. Para predecir cada sitio se retiraron del entrenamiento los diez más similares. En la fragmentación simulada por eliminación aleatoria de nodos, añadir seis descriptores al modelo clásico elevó el R² de 0,8012 a 0,8698. En los dos escenarios de eliminación por grado también mejoró el ajuste, con una diferencia menor. Para las dos respuestas ambientales medidas, suelo gris y dióxido de nitrógeno, la firma empeoró la predicción en los tres protocolos evaluados. [Quince comparaciones](revision/resultados_transferencia.csv) · [Conteos para los 1431 pares](revision/similitud_sitios.csv) · [Verificador](revision/verificar_transferencia.py)

## Qué sigue abierto

Falta validar la transferencia a otra cuenca y predecir cambios ecológicos observados. Las interacciones locales se infirieron a partir de los taxones detectados y una red regional. Las pruebas de fragmentación simulan la retirada de nodos. El análisis de AquaNet conservado en el informe histórico cambia de signo al dejar fuera un hábitat completo y no se repitió en esta extensión.

## Material de trabajo

- [Leer PDF](originales/reproducible/investigacion_redes_ecologicas_2026/informe_cientifico.pdf)
- [Resultado ejecutivo](originales/reproducible/investigacion_redes_ecologicas_2026/RESULTADO_EJECUTIVO.md)

- [Procedencia de los datos](originales/reproducible/investigacion_redes_ecologicas_2026/data/provenance.json)
- [Análisis ejecutado](originales/reproducible/investigacion_redes_ecologicas_2026/notebooks/estudio_redes_reales_ejecutado.ipynb)

## Versión conservada

2026-10-10

Informe y experimentos originales, sin LaTeX localizado.

[Manuscrito del operador de perfiles de distancia](../distance-profile-dynamics/README.md)

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
