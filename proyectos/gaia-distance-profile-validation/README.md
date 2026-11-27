# Validación astronómica del operador de distancias

Física y astronomía · Contraste con catálogos del 27 de noviembre de 2026

[Leer el informe revisado](revision/validacion_gaia.pdf) · [Fuente LaTeX de esta edición](revision/validacion_gaia.tex) · [Verificador](revision/verificar_gaia.py)

## Qué está comprobado

**Híades.** El cotejo directo del archivo Gaia DR3 de Heidelberg recuperó las 150 fuentes y confirmó la precisión declarada para sus nueve campos cuantizados. En las tablas 5 y 6 de Torres, Stefanik y Latham aparecen órbitas espectroscópicas publicadas para 11 de los 27 objetos del grupo minoritario y 20 de los 116 objetivos observados en el resto. Otros siete quedan fuera de esa encuesta. La posición radial clásica selecciona exactamente las mismas 27 estrellas. [Cruce por identificador](revision/cruce_espectroscopico.csv) · [Torres et al., 2026](https://doi.org/10.3847/1538-4365/ae4fbb)

**Pléyades.** La reproducción a partir de los dos archivos de los autores confirma los grupos de 112 y 207 estrellas. El filtro del programa devuelve 23 objetos, entre ellos los cinco priorizados en octubre. Con las tres semillas del programa la reducción relativa de Brier fue del 7,18 %. La cifra histórica del 8,5 % corresponde a la evaluación anterior. [Clasificación de las 319 fuentes](revision/pleyades_grupos.csv) · [Resultados por semilla](revision/pleyades_validacion.csv)

## Qué sigue abierto

La agrupación de Híades aporta una señal de multiplicidad espectroscópica que el criterio radial reproduce íntegramente en esta muestra. Falta demostrar ganancia incremental y generalización a otro cúmulo con protocolo prefijado. En Pléyades la asociación con RUWE y NSS es retrospectiva. Las repeticiones de validación comparten estrellas y la construcción de distancias utiliza atributos de toda la muestra.

## Reproducción

Para volver a cotejar la espectroscopía con las tablas del editor, ejecutar desde esta carpeta `python revision/verificar_gaia.py --cotejar-publicacion`. La comparación local utiliza las [150 filas de Gaia](revision/gaia_source.csv) y las [16 soluciones NSS](revision/nss_two_body_orbit.csv), consultadas por los identificadores archivados en el servicio TAP de Heidelberg sobre las tablas `gaiadr3.gaia_source` y `gaiadr3.nss_two_body_orbit`. Para regenerar las particiones de Pléyades, usar el [programa original](originales/pleyades/gaia_pleiades_hallazgo_v03/reproducir_gaia.py) con los dos archivos identificados por sus huellas en el PDF. El informe de octubre y sus notas de estado se conservan abajo.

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
