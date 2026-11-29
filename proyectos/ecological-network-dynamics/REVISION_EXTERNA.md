# Redes ecológicas · Guía para el dictamen

[PDF de 7 páginas](revision/transferencia_redes.pdf) · [LaTeX de la revisión](revision/transferencia_redes.tex)

## Pregunta que resuelve esta edición

La ventaja de los perfiles de distancia en el ajuste directo de AquaNet sugería probar si funcionaría en otra colección. Se conservaron los 54 sitios de entrenamiento, los predictores, la penalización ridge, el tratamiento de componentes y el criterio de error. La nueva muestra incluye las diez redes de arroyos que contiene pHWebs. El artículo de Layer y colaboradores abarca veinte arroyos. La documentación de Cheddar identifica el subconjunto disponible. La especificación local se escribió antes de calcular respuestas de esa colección y después de conocer AquaNet. [Protocolo y huella de la fuente](revision/PROTOCOLO_ARROYOS.md) · [Trabajo de Layer y colaboradores](https://doi.org/10.1016/B978-0-12-381363-3.00005-8) · [Cheddar](https://doi.org/10.1111/2041-210X.12005)

## Qué cotejar

| Apartado | Evidencia para el dictamen |
| --- | --- |
| Composición y transferencia, pp. 1–4 | En Zúrich se contrastaron quince comparaciones. Los perfiles mejoran los ajustes internos para los tres desenlaces simulados y empeoran los dos ambientales medidos. En AquaNet, para los modelos acotados por componentes, el efecto cambia al pasar del ajuste directo al del déficit. |
| Evaluación externa, pp. 4–5 | Los arroyos tienen densidades de 0,393–0,573, frente a 0,100–0,159 en Zúrich. Con igual peso por arroyo, el ajuste directo con perfiles aumenta el error en los diez bajo las tres semillas aleatorias. Por grado inicial mejora una red, empatan tres y empeora en seis. |
| Identidad de la regresión, pp. 5–6 | Antes de imponer cotas, la predicción del déficit expresada en la escala original menos la predicción directa es igual a la referencia externa menos la predicción ridge de esa referencia. Se demuestra por linealidad y se comprueba en los dos diseños y cuatro escenarios. La proyección posterior explica empates en el techo. |
| Control del muestreo, p. 6 | En Bere Stream hay un componente de 63 nodos y otro de uno. La posición uniforme del aislado en la permutación determina toda la variabilidad de la cota. Se calcula su varianza exacta y se coteja enumerando las 64 posiciones. La primera simulación da un promedio de 0,818294 frente a una cota esperada de 0,817749. La corrección pareada da 0,817716. |

Para la primera semilla aleatoria, los RMSE de los modelos directos clásico y con perfiles fueron 0,010341 y 0,117631. Para el déficit ambos dieron 0,003934 porque todas sus predicciones coincidieron en el techo físico. En Bere Stream ese techo es mayor que el valor esperado por componentes. La referencia esperada por sí sola alcanzó un RMSE de 0,000214 en los diez arroyos. [40 filas de predicciones](revision/arroyos_predicciones.csv) · [20 resultados agrupados, empates y omisiones](revision/arroyos_comparaciones.csv)

## Alcance y prioridad

El desenlace es el tamaño del mayor componente de un grafo simetrizado después de retirar nodos en una simulación. La construcción de comunidades y la resolución de sus nodos cambian entre fuentes. El resultado negativo aporta una prueba de los límites de la transferencia, condicionada a estos datos y a estos modelos. La identidad de ridge es una consecuencia de su linealidad y la corrección pareada es una aplicación de una variable de control con esperanza conocida. El diagnóstico pareado se añadió después de observar Bere Stream. La tabla principal conserva los desenlaces del protocolo.

Faltan datos longitudinales de pérdidas o cambios de abundancia y un diseño que permita distinguir diferencias de densidad, tamaño y construcción. La literatura de robustez trófica también estudia extinciones secundarias con otras definiciones de respuesta. No se identifican aquí ambos desenlaces. [Dunne, Williams y Martinez](https://doi.org/10.1046/j.1461-0248.2002.00354.x)

## Reproducción

Con Python 3 y NumPy, ejecutar `python -B reproducir.py` desde la raíz. El programa comprueba las 50 huellas de origen y las tablas de las tres colecciones. En la nueva comparación, cuatro modelos generan 160 predicciones ajustadas y la referencia añade 40. La comprobación desde los datos procesados funciona sin acceso a la red. [Verificador de arroyos](revision/verificar_arroyos.py) · [Control pareado](revision/control_pareado.py)

Para reconstruir los diez grafos desde el objeto R, instalar además `rdata` (se comprobó con 1.1.0) y ejecutar `python -B revision/verificar_arroyos.py --fuentes`. El programa verifica SHA-256, reproduce las 2400 permutaciones y contrasta el cálculo de componentes por dos recorridos en casos de control. Para una copia local de la fuente se puede pasar `--rdata ruta/al/pHWebs.RData`. Los dos verificadores anteriores de AquaNet y de componentes también admiten `--fuentes`. [Objeto de Cheddar](https://github.com/quicklizard99/cheddar/blob/c2fea5ff5b22e95d46d5c63baffe4b2301b80ad2/data/pHWebs.RData) · [Datos por arroyo y cotas exactas](revision/arroyos_datos.csv)

El LaTeX de la edición es autocontenido. Para compilar, copiarlo a un directorio de trabajo y ejecutar `pdflatex -interaction=nonstopmode -halt-on-error transferencia_redes.tex` hasta estabilizar las referencias. El expediente de octubre conserva el informe PDF, el cuaderno, el código y los datos recuperados. La fuente LaTeX que se revisó procede de la edición del 27 de noviembre. [Ficha de procedencia](VERSION.md) · [Huellas de los originales](ORIGINALES.sha256)
