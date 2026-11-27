# Resultado ejecutivo: redes tróficas reales (10-10-2026)

**Lo más importante:** nuestro operador dinámico no descubrió clases ecológicas inéditas. Sí aportó descriptores útiles para predecir ciertas métricas de *fragmentación simulada* sobre redes reales. Esa mejora no implica una predicción de colapso ecológico observado.

**Redes de Zurich (54):** 54/54 redes reconstruidas con igual número de especies y enlaces dirigidos que la publicación de Perrelet et al. (2025). **Variables ambientales medidas:** suelo gris R² -0,139 -> -0,190; NO₂ R² 0,069 -> 0,028 al añadir la firma a 11 descriptores clásicos (empeoramiento).

**Ataques simulados a grafos:** grado original 0,812 -> 0,826 (bootstrap del incremento incluye cero); grado recalculado 0,848 -> 0,861 (incluye cero); eliminación aleatoria de nodos 0,829 -> 0,879 (IC bootstrap positivo dentro de este estudio exploratorio). No son resultados de extinciones reales.

**Redes AquaNet (12 redes de seis biomas):** la mejora es de 0,363 -> 0,377 en R² al dejar fuera una red, pero se invierte 0,384 -> 0,365 al dejar fuera un hábitat completo. Ambas se refieren a fragmentación simulada; la segunda muestra es pequeña y no extrapolable.

**Clasificación:** K-means sobre firmas dinámicas obtuvo una partición distinta de las propiedades clásicas (ARI ≈ 0,032), pero esas clases no tuvieron diferencias demostrables en fracción urbanizada (permutación p≈0,872). Diferencia de grupos ≠ descubrimiento biológico.

**Hipótesis publicable a evaluar, aún no demostrada:** usar la evolución de perfiles de distancia como medida multiescala de redundancia de conexiones y susceptibilidad estructural a la eliminación de nodos, comparada con centrales, kernels y descriptores espectrales, preferentemente en grafos con relaciones tróficas verificadas independientemente y evolución poblacional observable.

**Datos, código y trazabilidad:** ver `README.md`, `informe_cientifico.pdf`, `notebooks/` y `data/provenance.json`.
