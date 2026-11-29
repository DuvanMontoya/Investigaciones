# Cribas de normas cuadráticas · Guía para el dictamen externo

[Manuscrito de 9 páginas](revision/cribas_normas.pdf) · [Fuente autocontenida](revision/cribas_normas.tex)

## Dónde está el aporte

| Pregunta | Resultado y atribución |
| --- | --- |
| ¿Cuántos puntos sobreviven a la exclusión de primos pequeños? | Las secciones 1 y 2 conservan la tabla local y la estimación uniforme de la edición del 27 de noviembre. Para un campo y radio fijos aparece la constante K_D(R). |
| ¿Qué ocurre al variar el radio? | El teorema 4, páginas 3–4, pasa de los dos primeros momentos a la ley límite completa de K_D(R)/K_D(1). La ausencia de átomos y el soporte se prueban para estos factores concretos. El marco general es el de Erdős y Wintner. |
| ¿Qué primos cuenta realmente el disco gaussiano? | El teorema 5, páginas 6–7, especializa teoremas publicados de Assing, Blomer y Li. Identifica el factor local S_R = exp(γ) K₄(R). Para el signo positivo, el radio crece y el disco es completo. Para el signo contrario, el radio queda fijo y crece el máximo del primo. |
| ¿Qué se deduce de conectar las dos fórmulas? | La página 7 da la ley de los conteos positivos normalizados y un equivalente para la suma de sus tamaños sobre los radios. Para el signo contrario se obtiene el orden en la caja y el crecimiento de la multiplicidad media. La prioridad de estas deducciones particularizadas requiere evaluación externa. |

La criba cuenta puntos con valores sin divisores pequeños. La aplicación a valores **primos** usa un teorema analítico adicional. En particular, el factor de área de la sección 5 corresponde a la criba. Para los primos distintos se utiliza el teorema 1(ii) de Iwaniec. [Iwaniec](https://doi.org/10.4064/aa-24-5-435-459) · [Assing, Blomer y Li](https://doi.org/10.1016/j.aim.2021.108076)

## Cuatro comprobaciones para el revisor

1. **Cola de los divisores del radio.** Sobre los primos mayores que Y el error medio en el logaritmo de la constante es O(1/Y), tanto en la muestra como en el modelo independiente. El corte finito tiene período igual al producto de sus primos. La convergencia de los momentos complejos se obtiene por una mayorante sumable, uniforme en compactos. [Erdős y Wintner](https://static.renyi.hu/~p_erdos/1939-01.pdf)
2. **Continuidad y soporte.** Para descartar átomos se activan monedas independientes sobre los primos inertes y se acota el tamaño de una familia de subconjuntos con la misma suma. El soporte se demuestra por separado usando las dos clases de signo y una estimación de la cola. La continuidad absoluta de la ley sería una afirmación más fuerte.
3. **Constante y ejes.** En el producto local gaussiano, un primo impar ℓ que divide el radio aporta 1 − χ(ℓ)/ℓ, y el factor en 2 vale uno. La ecuación (1.2) de Blomer, Grimmelt, Li y Rydin Myerson permite comprobar ambos casos. Si se excluyen los ejes, el disco positivo pierde exactamente cuatro representaciones cuando 4R − 1 es primo. [Serie singular publicada](https://doi.org/10.1007/s00039-023-00635-w)
4. **Dominio del conteo.** A radio fijo, el equivalente para los primos ponderados por r₂(p + 4R²) se aplica a un disco. Al pasar a un cuadrado los discos inscrito y circunscrito dan el orden de magnitud. Su cociente de áreas deja un margen de un factor dos en el coeficiente obtenido por esta comparación. La tabla de la página 8 contrasta los tres dominios.

## Límites y procedencia

La frecuencia exacta con multiplicidad en un cuadrado necesita una estimación adicional que tenga en cuenta la forma del dominio. Para otro discriminante también importa la clase de ideales. Fogels ofrece un antecedente sobre primos desplazados y normas de ideales en una clase fijada. La presente revisión trata explícitamente el caso gaussiano. [Fogels](https://doi.org/10.4064/aa-27-1-333-352)

La expresión E_D del borrador de 2025 depende sólo del discriminante. En el mismo campo gaussiano la constante de la criba cambia por un factor 16/21 al pasar de R = 1 a R = 5. El ejemplo impide identificar ambas cantidades para todos los radios. Quedan pendientes la bibliografía histórica refs.bib, la tabla K_table.csv y la identificación de tres discriminantes anunciados. El LaTeX conservado de 2025 contiene nombres de ejemplo. La carpeta principal incluye también la versión de lectura y su PDF. [Procedencia](VERSION.md) · [LaTeX original](principal/manuscript.tex) · [Archivo de la edición anterior](edicion_2026-11-27/README.md)

## Reproducción

Desde la raíz del paquete, ejecutar `python -B reproducir.py` con Python 3, SymPy y mpmath. El programa comprueba las diez huellas de origen y ejecuta los dos verificadores. El nuevo contrasta cinco leyes truncadas sobre períodos de 1155 radios, 30 momentos exactos, 105 factores locales, 50 discos positivos y 12 cajas con sus 24 discos de comparación. El anterior reproduce, entre otros controles, once constantes, 462 conteos locales y 36 cajas. La reproducción numérica verifica identidades finitas. Las afirmaciones asintóticas se justifican en las demostraciones del artículo. [Verificador de radios](revision/verificar_radios.py) · [Verificador anterior](revision/verificar_criba.py)

Para recompilar, copiar la fuente de esta edición a un directorio de trabajo y ejecutar `pdflatex -interaction=nonstopmode -halt-on-error cribas_normas.tex` hasta estabilizar las referencias. La bibliografía está incorporada en el archivo. [Huellas de los originales](ORIGINALES.sha256)
