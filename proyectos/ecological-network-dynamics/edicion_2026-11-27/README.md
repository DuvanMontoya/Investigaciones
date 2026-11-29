# Firma dinámica de distancias en redes ecológicas

Redes y computación · Revisión del 27 de noviembre de 2026

[Leer el PDF revisado](revision/transferencia_redes.pdf) · [Fuente LaTeX de la revisión](revision/transferencia_redes.tex)

## Qué está comprobado

Se calcularon las similitudes de Jaccard entre los 54 sitios a partir de la matriz de taxones de los autores. Para predecir cada sitio se retiraron del entrenamiento los diez más similares. En la fragmentación simulada por eliminación aleatoria de nodos, añadir seis descriptores al modelo clásico elevó el R² de 0,8012 a 0,8698. En los dos escenarios de eliminación por grado también mejoró el ajuste, con una diferencia menor. Para las dos respuestas ambientales medidas, suelo gris y dióxido de nitrógeno, la firma empeoró la predicción en los tres protocolos evaluados. [Quince comparaciones](revision/resultados_transferencia.csv) · [Conteos para los 1431 pares](revision/similitud_sitios.csv) · [Verificador](revision/verificar_transferencia.py)

Con el modelo entrenado exclusivamente en los 54 sitios de Zúrich, evaluamos las 12 redes de AquaNet seleccionadas en octubre. Todas son menores que la red de entrenamiento más pequeña. Al retirar nodos al azar, los perfiles reducen el error externo en las tres semillas. En la primera, el RMSE baja de 0,02146 a 0,01570. Para la retirada por grado inicial sube de 0,18242 a 0,20083. Seis pronósticos de cada modelo superan el máximo posible. Al acotar ambos modelos, el RMSE por grado pasa de 0,05090 a 0,03741 al añadir perfiles. Esta última comparación se diseñó después de observar las extrapolaciones. [Datos de las 66 redes](revision/transferencia_66_redes.csv) · [28 resultados externos](revision/transferencia_aquanet.csv) · [Verificador con reconstrucción opcional desde las fuentes](revision/verificar_aquanet.py)

## Qué está demostrado y cómo cambia la comparación

El mayor componente superviviente nunca puede superar el mayor número de supervivientes que pertenecían a un mismo componente original. La revisión calcula la esperanza exacta de esa referencia para retiradas aleatorias mediante combinaciones, y la usa para separar la pérdida adicional dentro de los componentes.

Con las mismas redes de prueba, en la primera semilla aleatoria los perfiles reducen el RMSE directo de 0,02075 a 0,01308. Al ajustar el déficit respecto a la referencia por componentes, el modelo clásico da 0,01133 y los perfiles aumentan el error a 0,01162. La inversión se repite con las tres semillas y para grado inicial. [Referencias exactas de las 66 redes](revision/referencias_componentes_66.csv) · [Comparación de modelos](revision/comparacion_componentes.csv) · [Verificador](revision/verificar_componentes.py)

## Qué sigue abierto

Falta contrastar la predicción con pérdidas de especies o cambios poblacionales observados y evaluar la retirada por grado y la comparación por componentes en una colección seleccionada de antemano. En Zúrich las interacciones locales se infirieron mediante los taxones detectados y una red regional. En AquaNet hay dos redes por hábitat. Las tres semillas repiten las simulaciones en las mismas doce redes.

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
