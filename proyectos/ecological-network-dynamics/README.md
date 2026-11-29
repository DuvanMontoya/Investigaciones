# Redes ecológicas · Transferencia y referencia por componentes

Edición para revisión externa del 28 de noviembre de 2026

[PDF revisado, 7 páginas](revision/transferencia_redes.pdf) · [Fuente LaTeX](revision/transferencia_redes.tex) · [Guía para el dictamen](REVISION_EXTERNA.md)

¿Mejoran los perfiles de distancia la predicción de cuántos nodos permanecen conectados después de una pérdida simulada? Los modelos se ajustaron en 54 sitios de Zúrich. Se evaluaron primero en 12 redes de AquaNet y después en los 10 arroyos de la colección pHWebs de Cheddar.

## Resultado de la tercera colección

En AquaNet, al simular pérdidas aleatorias con la primera semilla, añadir perfiles redujo el error del ajuste directo acotado de **0,02075 a 0,01308**. En los arroyos, la misma comparación elevó el error de **0,01034 a 0,11763**. En las tres semillas los perfiles empeoraron el pronóstico directo en cada uno de los diez arroyos. Los arroyos son más densos y tienen menos componentes que las redes de entrenamiento. [Protocolo fijado antes del cálculo](revision/PROTOCOLO_ARROYOS.md) · [Resultados por escenario](revision/arroyos_comparaciones.csv)

Al ajustar la pérdida adicional respecto a los componentes iniciales, los dos modelos alcanzaron el techo permitido en los diez arroyos con la primera semilla. Obtuvieron el mismo error de **0,00393**. La referencia por componentes sola dio **0,00021**. Los perfiles tampoco redujeron el error agregado en la retirada por grado inicial. Los datos permiten examinar cada predicción y cada empate. [Predicciones por arroyo](revision/arroyos_predicciones.csv)

## Resultados demostrados y cuestiones abiertas

Una identidad de la regresión ridge determina cuánto cambia la predicción, antes de imponer cotas, al modelar el déficit. Para Bere Stream se demuestra la varianza exacta de la cota por componentes en una permutación aleatoria. El cálculo explica cómo un promedio simulado puede superar la esperanza de la cota aunque cada simulación respete su propio límite. [Datos y diagnóstico pareado](revision/arroyos_datos.csv)

Queda por contrastar el valor predictivo frente a pérdidas o cambios poblacionales observados y evaluar la transferencia en comunidades comparables en tamaño, densidad y construcción de los grafos. Las tres semillas repiten el experimento en las mismas redes. [Estudio de los arroyos](https://doi.org/10.1016/B978-0-12-381363-3.00005-8)

[Reproducir](reproducir.py) · [Informe original de octubre](originales/reproducible/investigacion_redes_ecologicas_2026/informe_cientifico.pdf) · [Edición del 27 de noviembre](edicion_2026-11-27/transferencia_redes.pdf) · [Procedencia](VERSION.md) · [50 huellas de origen](ORIGINALES.sha256)

## Resultados anteriores en Zúrich y AquaNet

Se calcularon las similitudes de Jaccard entre los 54 sitios a partir de la matriz de taxones de los autores. Para predecir cada sitio se retiraron del entrenamiento los diez más similares. En la fragmentación simulada por eliminación aleatoria de nodos, añadir seis descriptores al modelo clásico elevó el R² de 0,8012 a 0,8698. En los dos escenarios de eliminación por grado también mejoró el ajuste, con una diferencia menor. Para las dos respuestas ambientales medidas, suelo gris y dióxido de nitrógeno, la firma empeoró la predicción en los tres protocolos evaluados. [Quince comparaciones](revision/resultados_transferencia.csv) · [Conteos para los 1431 pares](revision/similitud_sitios.csv) · [Verificador](revision/verificar_transferencia.py)

Con el modelo entrenado exclusivamente en los 54 sitios de Zúrich, evaluamos las 12 redes de AquaNet seleccionadas en octubre. Todas son menores que la red de entrenamiento más pequeña. Al retirar nodos al azar, los perfiles reducen el error externo en las tres semillas. En la primera, el RMSE baja de 0,02146 a 0,01570. Para la retirada por grado inicial sube de 0,18242 a 0,20083. Seis pronósticos de cada modelo superan el máximo posible. Al acotar ambos modelos, el RMSE por grado pasa de 0,05090 a 0,03741 al añadir perfiles. Esta última comparación se diseñó después de observar las extrapolaciones. [Datos de las 66 redes](revision/transferencia_66_redes.csv) · [28 resultados externos](revision/transferencia_aquanet.csv) · [Verificador con reconstrucción opcional desde las fuentes](revision/verificar_aquanet.py)

[Volver al catálogo](../../docs/catalogo.html#p29)
