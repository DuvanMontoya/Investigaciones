# Validación astronómica del operador de distancias

Física y astronomía · Contraste con catálogos del 27 de noviembre de 2026

[Leer el informe revisado](revision/validacion_gaia.pdf) · [Fuente LaTeX de esta edición](revision/validacion_gaia.tex) · [Verificador](revision/verificar_gaia.py)

## Qué está comprobado

**Híades.** El cotejo directo del archivo Gaia DR3 de Heidelberg recuperó las 150 fuentes y confirmó la precisión declarada para sus nueve campos cuantizados. En las tablas 5 y 6 de Torres, Stefanik y Latham aparecen órbitas espectroscópicas publicadas para 11 de los 27 objetos del grupo minoritario y 20 de los 116 objetivos observados en el resto. Otros siete quedan fuera de esa encuesta. La posición radial clásica selecciona exactamente las mismas 27 estrellas. [Cruce por identificador](revision/cruce_espectroscopico.csv) · [Torres et al., 2026](https://doi.org/10.3847/1538-4365/ae4fbb)

**Pléyades.** La reproducción a partir de los dos archivos de los autores confirma los grupos de 112 y 207 estrellas. El filtro del programa devuelve 23 objetos, entre ellos los cinco priorizados en octubre. Con las tres semillas del programa la reducción relativa de Brier fue del 7,18 %. La cifra histórica del 8,5 % corresponde a la evaluación anterior. [Clasificación de las 319 fuentes](revision/pleyades_grupos.csv) · [Resultados por semilla](revision/pleyades_validacion.csv)

**Predicción individual en Pléyades.** Al ajustar las tendencias y construir las distancias exclusivamente con estrellas de entrenamiento, el Brier medio baja de 0,133316 a 0,125160 al sustituir la distancia euclídea por la distancia de perfiles. Con solo el radio cinemático es 0,125119, y ese predictor unidimensional alcanza mayor AUC media. Al reservar un sector completo del cielo cada vez, los perfiles alcanzan el mejor Brier (0,125070) y la mejor AUC (0,766772) entre las cuatro reglas. La comparación usa las mismas estrellas para todos los métodos. [Resultados por protocolo](revision/pleyades_prediccion_inductiva.csv) · [Astrometría y particiones](revision/pleyades_astrometria_pliegues.csv) · [Verificador](revision/verificar_prediccion.py)

Al incorporar de una vez las demás consultas del pliegue, manteniendo fijas las coordenadas de entrenamiento, la probabilidad calculada por perfiles cambia en 28, 27 y 19 estrellas de las tres repeticiones y en 34 con la partición espacial. Para una sola consulta adicional, la cota matemática garantiza que las quince vecinas se conservan en 193, 221, 231 y 214 casos, respectivamente. [Resultados sobre el efecto del lote](revision/pleyades_efecto_lote.csv) · [Demostración de la cota general](../distance-profile-dynamics/revision/manuscrito_preliminar_arxiv.pdf)

## Qué sigue abierto

La agrupación de Híades aporta una señal de multiplicidad espectroscópica que el criterio radial reproduce íntegramente en esta muestra. Falta demostrar ganancia incremental y generalización a otro cúmulo con protocolo prefijado. En Pléyades la asociación con RUWE y NSS es retrospectiva. Las repeticiones comparten estrellas y los sectores pertenecen al mismo cúmulo. La capacidad para predecir RUWE dentro de Pléyades aún requiere contraste con multiplicidad observada independientemente.

## Reproducción

Para volver a cotejar la espectroscopía con las tablas del editor, ejecutar desde esta carpeta `python revision/verificar_gaia.py --cotejar-publicacion`. La comparación local utiliza las [150 filas de Gaia](revision/gaia_source.csv) y las [16 soluciones NSS](revision/nss_two_body_orbit.csv), consultadas por los identificadores archivados en el servicio TAP de Heidelberg sobre las tablas `gaiadr3.gaia_source` y `gaiadr3.nss_two_body_orbit`. Para cotejar cada fila de astrometría y regenerar las particiones de Pléyades, ejecutar `python revision/verificar_prediccion.py --fuentes Pleiades_GAIA_ALL.csv member.txt` con las dependencias del [programa original](originales/pleyades/gaia_pleiades_hallazgo_v03/reproducir_gaia.py). La ejecución ordinaria usa las tablas locales y NumPy. El informe de octubre y sus notas de estado se conservan abajo.

## Material de trabajo

- [Leer PDF](originales/hiades/gaia_hyades/informe_tecnico.pdf)
- [Estado de validación](originales/hiades/gaia_hyades/ESTADO_VALIDACION.md)

- [Candidatos de Pléyades](originales/pleyades/gaia_pleiades_hallazgo_v03/candidatos_priorizados.csv)
- [Cuaderno de Híades](originales/hiades/gaia_hyades/cuaderno_validacion.ipynb)

## Versión conservada

2026-10-10 corrección 3D de Híades

Conserva la validación de Híades corregida y el estudio distinto de Pléyades.

[Manuscrito del operador de perfiles de distancia](../distance-profile-dynamics/README.md)

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
