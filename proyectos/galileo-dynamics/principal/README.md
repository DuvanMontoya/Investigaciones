# Proyecto Galileo, Fase IV — Predicción dinámica sin ajuste

**Fecha:** 27 de octubre de 2026. **Idioma:** español.

Este proyecto contiene el artículo científico en LaTeX y su PDF **compilado con LuaLaTeX y Biber**, datos transcritos de un repositorio científico público, código Python y comprobaciones estadísticas. El PDF `articulo.pdf` se genera **exclusivamente** desde `articulo.tex` y `referencias.bib`, no desde conversores de texto a PDF.

## Resultado y límite principal

El modelo de rodadura ideal de esfera sobre dos bordes predice una aceleración a partir del ángulo nominal, el diámetro y el ancho declarados. Sin utilizar los tiempos de las trayectorias para calibrarlo, predice tiempos notablemente menores que las cinco liberaciones de cada pelota en un estudio de 2026. El modelo clásico de distancia proporcional al cuadrado del tiempo sigue siendo competitivo cuando se ajusta **una escala de aceleración** en otros recorridos del mismo montaje.

**Esto NO es evidencia de una nueva ley dinámica:** el momento de inercia, la geometría efectiva de contacto, las pérdidas y la inclinación verificada del montaje no están todos medidos independientemente. Una predicción derivada de hipótesis ideales, incluso sin ajustar sus parámetros a los tiempos observados, no es una predicción dinámica completa con todos los parámetros calibrados externamente.

## Procedencia y fidelidad de datos

- Artículo: Sharma, DeMairo, Liddawi (2026), DOI: `10.64804/yzsmqz88`.
- Repositorio de los autores: https://github.com/devangel77b/427bdemairo-lab1
- Archivo fuente de los autores: `figures/demairo.csv` (SHA de blob de GitHub: `71383bf8cd47f54d9058074fe3d6937c21d919ca`). **Tiene 160 filas de datos: 159 tiempos numéricos y una celda `NA`** para el ensayo 1 de ping-pong a 90 pulgadas.
- Archivo de este paquete: `datos/sharma_2026_original_transcripcion.csv`: transcripción/normalización de las **159 filas con tiempo numérico**, incluidas diez posiciones de origen, con distancias en pulgadas y metros y nombres `beisbol`/`pingpong`. No es una copia byte a byte del original. La fila `NA` queda documentada en el artículo y en las pruebas, **no fue reemplazada por un valor ficticio**.
- Se analizan 149 observaciones con distancia positiva, cinco recorridos por objeto; ocho inversiones temporales del ping-pong se conservan como señales de posible error de medición.

## Entradas medidas, declaradas y supuestas

| Parámetro | Condición | Valor |
|---|---|---|
| Ángulo | Nominal **publicado**, no re-verificado | 24 grados |
| Ancho interior de canaleta | **Publicado** | 20 mm |
| Diámetro béisbol | **Publicado** | 73 mm |
| Diámetro ping-pong | **Publicado** | 40 mm |
| Factor de inercia béisbol | **Hipótesis** de esfera maciza | 2/5 |
| Factor de inercia ping-pong | **Hipótesis** de cáscara esférica fina | 2/3 |
| Apoyos | **Hipótesis geométrica** | dos bordes simétricos |
| Pérdidas energéticas | **Hipótesis nula** ideal | cero |

No se conocen valores calibrados externamente de los últimos cuatro ítems. Por ello la prueba descarta el modelo ideal particular, no la mecánica clásica general.

## Estructura

```
articulo.tex                      Artículo fuente, LuaLaTeX
referencias.bib                  BibLaTeX / Biber
articulo.pdf                      PDF generado desde fuente
src/analisis_fase4.py             Regenera figuras, tablas y resultados
src/validar_reproduccion.py       Prueba integridad y resultados numéricos
datos/*.csv                       Transcripción de medidas públicas
tablas/*.csv, *.json              Residuos, predicciones, estadísticos
figuras/*.pdf, *.png              Figuras vectoriales y de consulta
SHA256SUMS.txt                    Hashes de integridad del paquete
```

## Reproducción

Requiere Python 3.10+ y los paquetes de `requirements.txt`. Ejecutar desde la carpeta que contiene `articulo.tex`:

```bash
python -m pip install -r requirements.txt
python src/analisis_fase4.py
python src/validar_reproduccion.py
lualatex -interaction=nonstopmode -halt-on-error articulo.tex
biber articulo
lualatex -interaction=nonstopmode -halt-on-error articulo.tex
lualatex -interaction=nonstopmode -halt-on-error articulo.tex
```

Un archivo de reproducción (`Makefile`) permite llamar `make all` en sistemas con GNU Make. Para verificar los hashes use `sha256sum -c SHA256SUMS.txt` **antes de regenerar** las figuras o el PDF; después de recompilar, fechas y metadatos de PDF pueden cambiar sin modificar el contenido científico.

## Interpretación estadística

Las 5 liberaciones por pelota se remuestrean como unidades completas (20.000 extracciones por pelota), no como si todos los puntos del mismo ensayo fueran independientes. Los intervalos no incorporan incertidumbre sistemática de ángulo, cronómetro, orientación, masa distribuida, geometría de contacto ni perturbaciones comunes a los recorridos. La comparación por validación cruzada retira un ensayo completo y ajusta el coeficiente galileano a los otros cuatro; **ese comparador NO es una predicción sin calibración**.

## Criterio para la Fase V

Para intentar excluir las explicaciones clásicas se requieren trayectorias nuevas con medición independiente de la inclinación efectiva y sus variaciones, radio de contacto, momento de inercia, giro/deslizamiento y pérdidas mecánicas; dos sistemas de cronometraje, análisis ciego y replicación con otro montaje. Esas mediciones **no están en los archivos publicados de esta fase**. El artículo propone un protocolo contrastable, no atribuye datos inexistentes a laboratorios externos.
