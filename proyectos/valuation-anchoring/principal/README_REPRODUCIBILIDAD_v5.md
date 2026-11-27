# REPRODUCIBILIDAD — VERSIÓN 5

## 1. Requisitos

- Python 3.13 o compatible.
- NumPy y SymPy.
- LaTeX con `latexmk`, `biber`, `newtx`, `biblatex` y los paquetes declarados por el manuscrito.
- No se requieren semillas: todos los cálculos son deterministas.
- Los programas no descargan datos ni usan red.

## 2. Ejecución completa

Desde este directorio:

```bash
python auditoria_local_exacta_v5.py > EJECUCION_auditoria_local_v5.log
python auditoria_global_exacta_v5.py > EJECUCION_auditoria_global_v5.log
python auditoria_segundo_momento_v5.py > EJECUCION_auditoria_segundo_momento_v5.log
python auditoria_cambios_variables_v5.py > EJECUCION_auditoria_cambios_variables_v5.log
python auditoria_constantes_simbolica_v5.py > EJECUCION_auditoria_constantes_simbolica_v5.log

latexmk -pdf -interaction=nonstopmode -halt-on-error \
  Articulo_Anclaje_Valuaciones_Global_v5.tex
```

La compilación usa `biber` automáticamente mediante `latexmk`.

## 3. Programas

### `auditoria_local_exacta_v5.py`

**Propósito.** Verificar las densidades locales por enumeración de residuos.

**Identidades.** Primos impares inertes, \(2\) inerte, primos ramificados impares, \(\mathbf Q_2(i)\), \(\mathbf Q_2(\sqrt{-2})\), y factores locales de primer/segundo valor medio.

**Rango.** 176 combinaciones de tipo local, primo, exponente \(m\), módulo \(p^k\) y diferentes partes unidad de \(R\).

**Complejidad.** Esencialmente lineal en el número de clases del módulo enumerado; los parámetros se mantienen pequeños para permitir aritmética entera exhaustiva.

**Resultado.** Todos los valores convergen hacia las fórmulas teóricas; el máximo error en el módulo más fino es `0.0009765625`.

**Limitación.** La enumeración modular no demuestra la densidad de Haar; sirve para detectar errores de factores y dependencia espuria en la unidad.

### `auditoria_global_exacta_v5.py`

**Propósito.** Verificar criterios de norma, núcleos inertes, identidad exacta del conteo, primer momento, relación \(r\leftrightarrow q\), medias de \(H\) y ley ponderada.

**Identidades.** Comparación de la condición por factorización directa con el criterio de paridad; igualdad de núcleos; descomposición por \(q\); convolución exacta.

**Rango.** Quince discriminantes:
`-3,-4,-7,-8,-11,-19,-43,-67,-163,-15,-20,5,8,12,13`.
Las tablas principales llegan a \(X=5000\), con subpruebas directas en rangos menores.

**Complejidad.** Tamices casi lineales y convolución mediante NTT \(O(n\log n)\).

**Resultado.** Cero discrepancias en las identidades exactas. Las razones del primer momento a \(X=5000\) van aproximadamente de `1.04439` a `1.26861`, coherentes con convergencia logarítmica lenta. La máxima desviación relativa de la media de \(H\) a \(X=5000\) es inferior a `4.83e-4`; para \(H^2\), inferior a `3.91e-3`.

**Limitación.** Las razones asintóticas finitas no prueban el límite.

### `auditoria_segundo_momento_v5.py`

**Propósito.** Verificar para \(\Delta=-4\) la energía aditiva, el segundo momento, el observable centrado experimental y las colas por núcleos.

**Método.** NTT módulo `998244353`. El programa comprueba que el tamaño máximo posible de los coeficientes queda por debajo del módulo, de modo que no hay envoltura modular ni redondeo.

**Rango.** \(X=2000,5000,10000,20000,30000\); truncamientos \(D=1,3,10,30,100,300,1000\).

**Complejidad.** \(O(X\log X)\) para la convolución y sumas de tamiz/divisores en los rangos declarados.

**Resultado.** Reproduce las tablas del manuscrito; a \(X=30000\), el segundo momento normalizado es aproximadamente `0.27295823` y la cola normalizada para \(D=100\) aproximadamente `1.32e-5`.

**Limitación.** No demuestra la asintótica ni proporciona \(V_{-4}\) con error certificado.

### `auditoria_cambios_variables_v5.py`

**Propósito.** Verificar la biyección triangular y el cambio de divisibilidad para \(d,e\).

**Rango.** Doce familias de pruebas, incluidos \(d=e\), \(d\mid e\), coprimos y núcleos pares.

**Resultado.** Cero discrepancias.

**Limitación.** Es una auditoría finita de una identidad ya demostrada algebraicamente.

### `auditoria_constantes_simbolica_v5.py`

**Propósito.** Simplificar factores locales y constantes sin aritmética flotante.

**Rango.** 21 identidades simbólicas.

**Resultado.** 21 verificadas exactamente.

**Limitación.** No prueba las hipótesis analíticas que conducen a esas identidades.

## 4. Archivos de salida

| Archivo | Contenido |
|---|---|
| `auditoria_densidades_locales_v5.csv` | Comparación teoría/enumeración local |
| `auditoria_constantes_locales_v5.csv` | Factores de valor medio locales |
| `auditoria_primer_momento_v5.csv` | Sumas exactas y cocientes normalizados |
| `auditoria_identidades_globales_v5.csv` | Discrepancias de criterios e identidad por núcleos |
| `auditoria_r_q_v5.csv` | Verificación de \(r=2q+\) diagonal |
| `auditoria_medias_H_v5.csv` | Medias de \(H\) y \(H^2\) |
| `auditoria_ley_ponderada_v5.csv` | Momentos y covarianzas macroscópicas |
| `auditoria_segundo_momento_v5.csv` | Energía y segundos momentos para \(\Delta=-4\) |
| `auditoria_correlaciones_nucleos_v5.csv` | Correlaciones/truncamientos de núcleos |
| `auditoria_cambios_variables_v5.csv` | Verificación de cambios de variables |
| `auditoria_constantes_simbolica_v5.csv` | Identidades simbólicas |

## 5. Separación respecto de la Versión 4

Los archivos v4 se usaron como objeto de auditoría, no como fuente de verdad. La lógica y las implementaciones de v5 se escribieron de nuevo. En particular:

- la convolución no usa la FFT flotante de v4;
- la verificación directa no reutiliza la identidad de núcleo que pretende comprobar;
- los factores locales se enumeran desde condiciones de residuos;
- las constantes se simplifican con expresiones racionales/simbólicas.

## 6. Integridad

`CHECKSUMS_SHA256.txt` contiene la huella de todos los archivos entregados salvo el propio archivo de huellas. Para verificar:

```bash
sha256sum -c CHECKSUMS_SHA256.txt
```

## 7. Semillas

No aplica. Ningún script usa aleatoriedad.
