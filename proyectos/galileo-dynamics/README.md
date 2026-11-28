# Proyecto Galileo: predicción dinámica sin ajuste

Física y astronomía · Estudio experimental · fase IV

Contrasta una predicción de rodadura obtenida a partir de la energía con diez trayectorias experimentales. Examina los residuos del modelo y qué parámetros pueden distinguirse con esos datos.

## Lectura científica

La fase IV compara los tiempos de diez recorridos con la predicción ideal de rodadura. Esta predice tiempos menores que los observados. La inclinación efectiva, las pérdidas y el contacto limitan la interpretación física. Las cuatro fases permiten seguir el paso de los ajustes cinemáticos a la predicción sin ajuste.

## Qué está demostrado

- Bajo rodadura ideal con dos apoyos simétricos y fricción longitudinal, la normal de cada borde es oblicua. El coeficiente estático mínimo por contacto es 0,1293 para béisbol y 0,1814 para ping-pong con los parámetros publicados.
- Una sola inclinación identifica la aceleración efectiva. Dos inclinaciones medidas y distintas, con el mismo régimen de contacto, permiten recuperar inercia efectiva y resistencia constante a partir de sus aceleraciones. Es una afirmación de identificabilidad del modelo.

## Qué muestran los datos

Los 159 tiempos transcritos coinciden, por objeto, ensayo y distancia, con la fuente primaria. A 84 pulgadas, las cinco liberaciones de cada objeto tardaron más que la predicción ideal. Se reprodujeron los diez pliegues de validación. Los 3125 remuestreos ordenados por objeto dan intervalos percentiles de [0,934; 0,974] s y [0,810; 0,986] s para la diferencia media, condicionados al montaje. Con cinco signos positivos, el contraste bilateral exacto de signos arroja 0,0625 por objeto. [CSV primario en la revisión cotejada](https://github.com/devangel77b/427bdemairo-lab1/blob/1a794cc284c6a694260d67edd79243b2943c2f22/figures/demairo.csv)

## Qué sigue abierto

Faltan medidas independientes de inercia, geometría de contacto, pérdidas y reloj. Los diez recorridos comparten pista y ángulo. La causa física del desacuerdo sigue indeterminada. La revisión histórica coteja las cuatro transcripciones y 1341 residuos publicados de las fases II y III. Sus diez recorridos son los mismos. Para ping-pong, dar el mismo peso a cada marca da 136,5479 ms de error y dar igual peso a cada liberación da 136,5049 ms. El modelo de reloj cuadrático y el arrastre lineal pueden coincidir hasta tercer orden, y un reloj cúbico puede imitar también el cuarto. Queda pendiente una calibración independiente que permita distinguirlos.

## Fases históricas revisadas

- [Fase I, nota sobre las doce alturas y las tres medias](revision/galileo_fase_i.pdf) · [LaTeX](revision/galileo_fase_i.tex)
- [Fase II, el peso de cada liberación](revision/galileo_fase_ii.pdf) · [LaTeX](revision/galileo_fase_ii.tex)
- [Fase III, reloj y arrastre a cuarto orden](revision/galileo_fase_iii.pdf) · [LaTeX](revision/galileo_fase_iii.tex)
- [Verificación independiente de las tres fases](revision/verificar_historia.py)

## Material de trabajo

- [Leer la fase IV revisada (PDF)](revision/galileo_fase_iv.pdf) · [Fuente LaTeX](revision/galileo_fase_iv.tex)
- [Verificador de la revisión](revision/verificar_galileo.py) · [Transcripción](principal/datos/sharma_2026_original_transcripcion.csv)
- [Fase I](historia/fase-I/Informe_investigacion_Galileo_2026.pdf) · [Fase II](historia/fase-II/galileo_fase2_informe.pdf) · [Fase III](historia/fase-III/articulo.pdf)

## Versión conservada

2026-10-27 fase IV

Última fase recuperada, IV. Las fases I–III son anteriores y se excluyen de esta selección; la fase IV mantiene todos sus datos, código, bibliografía y figuras.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
