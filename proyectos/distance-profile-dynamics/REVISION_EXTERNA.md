# Dinámica de perfiles de distancia

**Edición para revisión externa · 28 de noviembre de 2026**

El artículo, en inglés como el original, estudia qué sucede cuando cada distancia se sustituye una y otra vez por la media de las diferencias absolutas entre los perfiles de sus dos extremos. En cada comparación se usan los mismos testigos y se excluyen los dos extremos. [PDF revisado](revision/manuscrito_preliminar_arxiv.pdf) · [LaTeX](revision/manuscrito_preliminar_arxiv.tex)

## Antecedente que cambia la atribución

Pal, Mondal y Ghosh utilizaron diferencias absolutas de distancias para clasificación. La ecuación (2) de Sarkar y Ghosh coincide término a término con una pasada de este operador para las disimilitudes de base que estudian. Su lema 2 ya establece la propiedad de pseudométrica en ese marco. Dubnov y colaboradores habían estudiado el uso iterado de comparaciones de perfiles con otra regla. En la familia de cuatro puntos con lados opuestos iguales, la actualización de los tres valores coincide, salvo una rotación, con la dinámica clásica de Ducci. La revisión presenta estos antecedentes antes de formular la contribución dinámica. La nota conservada en `auditoria_novedad` documenta la búsqueda de octubre. [Pal et al.](https://doi.org/10.1016/j.patrec.2016.01.018) · [Sarkar y Ghosh](https://arxiv.org/pdf/1612.09121) · [Dubnov et al.](https://doi.org/10.1023/A:1013631728342) · [Brockman y Zerr](https://www.fq.math.ca/Papers1/45-2/quartzerr02_2007.pdf)

## Qué se somete a dictamen

**Una sola ubicación repetida.** Para un triángulo con una ubicación V observada r veces (r ≥ 2) y dos ubicaciones P y Q observadas una vez, sean x = d(V,P), a = d(V,Q) y c = d(P,Q), con x ≥ a. El signo de I = x − ra − |c − x| determina la partición límite. Si I es positivo, V y Q se unen y quedan a distancia I de P. Si es negativo, P y Q se unen y quedan a distancia −I/r de V. Si es cero, todo colapsa. La prueba deduce una cantidad conservada desde la primera iteración y utiliza la clasificación de los puntos fijos. En el caso crítico, una recurrencia de orden dos determina la tasa asintótica, que se aproxima a uno al crecer r.

| Copias de V en el triángulo (a,x,c) = (1,5,5) | Partición límite | Distancia entre clases |
| ---: | --- | ---: |
| 2 | V y Q juntos, P separado | 3 |
| 5 | Una sola clase | 0 |
| 6 | P y Q juntos, V separado | 1/6 |

**Región estable de cuatro puntos.** Se fijan tres puntos interiores y uno exterior. X es la suma de las tres distancias al exterior e Y, la suma de las tres interiores. La condición suficiente mejora de X > 17Y/2 a X > 6Y. Tres observaciones sucesivas de Y permiten encerrar la distancia límite en un intervalo racional cuando las distancias iniciales son racionales. Se obtiene además continuidad de Hölder de exponente 1/4 en esta región y un control lineal de la perturbación respecto de un punto fijo 3+1. La optimalidad demostrada corresponde al factor 1/2 de contracción en tres pasos.

**Agrupamiento.** Se cotejaron las 28 medias publicadas y sus observaciones por semilla. Por ejemplo, en los dos grupos gaussianos, dos iteraciones mejoran el índice Rand ajustado medio, pero ganan en 12 semillas, empatan en 2 y pierden en 16 frente a las distancias originales. El número de clases se fijó en su valor verdadero. Esta evidencia es descriptiva y la comparación no establece una ventaja general.

## Preguntas abiertas

- ¿Cuál es el umbral óptimo de estabilidad y cómo son las cuencas completas para cuatro puntos arbitrarios?
- ¿Se puede demostrar la contracción óptima de tres pasos sin el árbol de certificados? ¿Se puede mejorar el exponente de continuidad?
- ¿Qué tasas rigen para otros tamaños y multiplicidades? La familia crítica resuelta aquí muestra que un factor exponencial común estrictamente menor que uno falla al variar el tamaño muestral.
- ¿Qué cotas de perturbación son informativas para todos los tiempos al añadir observaciones a la dinámica libre? ¿Qué rendimiento queda al elegir el número de clases y ajustar las líneas de base con datos de entrenamiento?
- La revisión identifica antecedentes directos de la definición. Queda por contrastar la prioridad de los teoremas dinámicos específicos con una revisión bibliográfica más amplia.

## Reproducción

Con Python 3.11 o posterior, desde la carpeta de este archivo, el comando siguiente coteja las 44 huellas históricas y ejecuta los cuatro verificadores sobre copias temporales.

```sh
python reproducir.py
```

El verificador histórico reconstruye el árbol de 2 556 ramas terminales en aritmética racional y coteja el certificado JSON regenerado. Los otros controles revisan la tabla de agrupamiento, la replicación uniforme, las extensiones de muestra y las nuevas fórmulas. En particular, se comparan 345 combinaciones de triángulo y multiplicidad con las matrices expandidas, tres límites a 360 pasos y 19 intervalos racionales para un límite conocido. La enumeración finita contrasta la implementación. Los argumentos para todos los triángulos y todos los enteros r ≥ 2 figuran en el manuscrito. [Nuevo verificador](revision/verificar_limites.py) · [Certificado racional original](principal/resultados/certificado_q_mitad.json)

También pasaron las 62 pruebas del código numérico en una copia de `principal`, con NumPy 2.5.5, SciPy 1.18.1, Numba 0.68.1 y pytest 9.2.0. Para repetirlas desde dicha copia, instale esas dependencias y ejecute `python -m pytest -q`. Los controles de la tabla utilizan las semillas archivadas y la ablación de círculos suministrada.

Para compilar el manuscrito, ejecute `pdflatex -halt-on-error manuscrito_preliminar_arxiv.tex` desde `revision` hasta que las referencias se estabilicen. La entrega conserva por separado el proyecto original y la auditoría de octubre. [LaTeX original](principal/manuscrito_preliminar_arxiv.tex) · [Huellas de los originales](ORIGINALES.sha256)
