# El estimador de máxima verosimilitud de la binomial negativa

**Edición para revisión externa · 28 de noviembre de 2026**

La pregunta es si los parámetros ajustados pueden expresarse como funciones de la media del histograma, manteniendo fija la composición de las observaciones positivas. El artículo estudia el parámetro de tamaño r y la probabilidad p. Está dirigido a lectores de inferencia estadística, álgebra diferencial y análisis complejo. [Artículo revisado](revision/continuacion_emv_binomial_negativa.pdf) · [Fuente LaTeX](revision/continuacion_emv_binomial_negativa.tex)

## Qué se demuestra

| Pregunta | Resultado y alcance |
| --- | --- |
| ¿Qué selecciona el máximo? | Para histogramas en {0,1,2}, la sobredispersión estricta selecciona una única raíz positiva simple. El signo del score demuestra que da el máximo global. La clasificación general de existencia y unicidad tiene antecedentes en Simonsen y su corrección de 1980. [Bandara, Gill y Mitra](https://doi.org/10.1016/j.spl.2019.01.009) |
| ¿Se pueden expresar los estimadores por operaciones liouvillianas? | Con composición positiva fija, soporte finito y algún conteo al menos dos, se excluye esa expresión para los gérmenes regulares de r y p en la media. La prueba comprueba las dos dependencias algebraicas y la hipótesis sobre el cuerpo de constantes de Rosenlicht. [Proposición de Rosenlicht, p. 21](https://www.numdam.org/article/PMIHES_1969__36__15_0.pdf) |
| ¿Pueden satisfacer una ecuación diferencial lineal con coeficientes polinómicos en la media? | Para la familia en {0,1,2} con proporción de doses positiva, se construyen infinitos valores de ramificación. La prueba justifica que son accesibles por continuación desde la rama física y que la ramificación persiste en las dos coordenadas. Aquí la proporción de unos puede ser cero. |
| ¿Qué ocurre al aproximarse a Poisson? | A composición fija, la concentración r diverge como el inverso de la distancia a la media crítica. El artículo obtiene el coeficiente y el comportamiento lineal de 1−p. Una EDO racional de primer orden sigue describiendo la rama física. Yang et al. tratan el ajuste y la consistencia bajo muestreo de Poisson. [Trabajo de 2026](https://doi.org/10.1007/s00362-026-01842-x) |

## Qué cambió en esta edición

La prueba de ramificación construye una ecuación holomorfa exacta en dos variables cerca de los centros dados por las ramas de Lambert W. Su derivada parcial es explícita y no nula. Ello produce ceros críticos simples para índices suficientemente grandes. La prueba describe el camino de continuación y comprueba por separado la derivada de cada estimador en esos ceros. El manuscrito también explicita la regularidad que exige el argumento para composiciones generales y deduce el desarrollo en la frontera de Poisson.

## Qué queda abierto

- Una fórmula finita en Lambert W u otras funciones especiales expresamente especificadas. La función W aparece en valores iniciales y centros auxiliares. La obstrucción probada delimita clases de funciones.
- La no holonomicidad para composiciones que incluyen conteos mayores que dos. La prueba de no liouvillianidad abarca esos casos con las hipótesis del corolario.
- La prioridad de las aplicaciones específicas al estimador. El fundamento de álgebra diferencial y el criterio de existencia tienen antecedentes explícitos.
- Las pruebas se formulan para gérmenes en la media. No determinan la naturaleza aritmética de la raíz de una muestra individual.

## Qué comprobar al revisar

1. En la aplicación de Rosenlicht, comprobar la relación logarítmica, los cuerpos intermedios y el argumento del polo en una superficie algebraica compacta.
2. En la prueba compleja, comprobar la identidad reescalada y su derivada en el centro, el acceso desde la rama física y la persistencia del término de raíz cuadrada en r y en p.
3. En la frontera de Poisson, revisar el signo y la variable respecto de la que se enuncia el coeficiente del polo. La prueba toma el límite a composición fija.

## Reproducción

Desde la carpeta de este archivo, en Python 3.10 o posterior, ejecute los dos comandos siguientes.

```sh
python -m pip install sympy==1.14.0 mpmath==1.3.0
python reproducir.py
```

El programa coteja las huellas de 29 archivos históricos, regenera el certificado JSON de octubre y ejecuta seis verificadores. El control añadido verifica identidades simbólicas y los coeficientes de la expansión real. Calcula nueve puntos críticos complejos a 75 cifras de trabajo y contrasta la tabla impresa al redondeo de seis decimales. Esos nueve puntos son ilustraciones numéricas. La demostración de infinitud se encuentra en el artículo. Para la muestra (0,0,2) se conserva el encierro racional certificado de anchura 10⁻³². [Control de ramificación](revision/verificar_ramificacion.py) · [Encierro racional](revision/verificar_continuacion.py)

Para compilar el artículo, ejecute `pdflatex -halt-on-error continuacion_emv_binomial_negativa.tex` desde `revision` hasta estabilizar las referencias. Las carpetas históricas y los suplementos de fundamentos y cuadratura se incluyen para consulta. [Original del 28 de octubre](principal/continuacion_emv_binomial_negativa.tex) · [Huellas de los originales](ORIGINALES.sha256)
