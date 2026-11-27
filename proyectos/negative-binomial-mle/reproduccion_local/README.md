# Reproducción del verificador de la binomial negativa

Se ejecutó el programa que acompaña a la nota de obstrucción del 19 de octubre de 2026. El JSON obtenido coincidió, campo por campo, con el resultado archivado. La comparación incluye las identidades simbólicas y los cinco casos numéricos.

El programa comprueba la transformación de la ecuación del estimador, la derivada inversa, el discriminante y los residuos en el caso de cinco términos. Para la familia con soporte empírico en 0, 1 y 2, calcula la raíz por bisección y por una expresión integral. La justificación teórica de la obstrucción funcional se desarrolla en la nota y en la continuación del 28 de octubre.

| Media μ | Peso c | Raíz por bisección | Parámetro p |
|---:|---:|---:|---:|
| 1/2 | 13/100 | 16.35505976 | 0.97033532 |
| 1/2 | 1/6 | 1.69509765 | 0.77221970 |
| 1/2 | 1/5 | 0.81255418 | 0.61906334 |
| 1/2 | 6/25 | 0.43403967 | 0.46469083 |
| 2/3 | 1/3 | 0.73613090 | 0.52475918 |

Las cifras de la tabla están redondeadas. El programa se ejecutó con 80 dígitos solicitados y 100 internos. La mayor discrepancia escalada entre bisección e integral en estos cinco ejemplos fue 2.19E-98.

## Repetir el cálculo

En un entorno Python con SymPy 1.14.0 y mpmath 1.3.0, ejecutar desde la carpeta del proyecto. Entorno utilizado en esta reproducción: Python 3.14.7.

```sh
python verificacion_obstruccion/verificacion_emv.py --dps 80 --salida reproduccion_local/resultados.json
```

[Resultado de esta ejecución](resultados.json) · [Resultado archivado](../verificacion_obstruccion/resultados.json) · [Código original](../verificacion_obstruccion/verificacion_emv.py) · [Nota de trabajo](../verificacion_obstruccion/avance_no_liouvilliano.md)
