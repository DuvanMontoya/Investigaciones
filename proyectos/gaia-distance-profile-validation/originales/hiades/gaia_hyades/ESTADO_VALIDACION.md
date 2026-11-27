# Estado de la validación al 10 de octubre de 2026

| Etapa | Estado | Evidencia |
|---|---|---|
| Obtener datos Gaia DR3 derivados de un tercero | Completada | `data/hyades_recovered_q16.csv` (cuantizado), SHA GitHub incluido |
| Descarga independiente del ESA Gaia TAP de esos mismos 150 IDs | **Bloqueada por red; NO ejecutada** | Script listo `extraer_gaia_oficial.py`, prueba simulada del protocolo superada |
| Ajustar perspectiva cinemática 3D para velocidad común | Completada | `analisis_fisico.py`: 111 Gaia RV + 150 movimientos propios |
| Comparar distancia original frente a operador O1 en RUWE alto | Completada, exploratoria | `resultados_fisicos.json`, notebook y 5x5 folds |
| Detectar grupos nuevos | **No demostrado** | Grupo O1 de 27 = exactamente 27 máximos de radio clásico |
| Contrastar con candidatas publicadas con Gaia | Completada, no independiente | 19 candidatas Torniamenti 2023 se cruzaron (11 en grupo 27) |
| Confirmación con órbitas de espectroscopía desde tierra | **Pendiente** | Necesita archivo de etiquetas cruzado `source_id` de Torres et al. 2026 u otro catálogo auditado |
| Artículo que declare nueva clase estelar | **No justificado** | Evidencia actual insuficiente |

Referencias:
- ESA Gaia DR3 nss_two_body_orbit: https://gea.esac.esa.int/archive/documentation/GDR3/Gaia_archive/chap_datamodel/sec_dm_non--single_stars_tables/ssec_dm_nss_two_body_orbit.html
- Torres, Stefanik & Latham (2026): https://doi.org/10.3847/1538-4365/ae4fbb
- Torniamenti et al. (2023), Table 5: https://academic.oup.com/view-large/410971561
