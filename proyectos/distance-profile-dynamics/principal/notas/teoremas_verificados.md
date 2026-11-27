# Notas matemáticas verificadas — 9 de octubre de 2026

**Condición del documento:** borrador matemático con verificación computacional; no se ha comprobado exhaustivamente la originalidad bibliográfica. **No es una publicación revisada por pares.**

## A. Definición

Para una matriz simétrica, no negativa y de diagonal cero, con `n>=3`, definimos

\[
\mathcal O_n(D)_{ij}=\frac{1}{n-2}\sum_{k\notin\{i,j\}}|D_{ik}-D_{jk}|.
\]

Denotando por `L_ij = sum_k |D_ik-D_jk|`, y usando `D_ii=0`,

\[
\mathcal O_n(D)_{ij}=\frac{L_{ij}-2D_{ij}}{n-2}.
\]

### Resultado A1. Pseudométrica incluso desde disimilitudes

\(\mathcal O_n(D)\) es una pseudométrica. Para tres índices diferentes `i,j,l`, la desigualdad triangular de los valores absolutos controla las contribuciones de índices externos; el índice `k=l` se compensa con las contribuciones `k=i` y `k=j` de los otros dos pares. La demostración no requiere que `D` cumpla la desigualdad triangular.

### Resultado A2. Monotonía cuando la entrada es pseudométrica

Si \(D\) es una pseudométrica, \(|D_{ik}-D_{jk}|\le D_{ij}\) para cada `k`. Por tanto, \(0\le\mathcal O_n(D)\le D\) componente a componente. La iteración original disminuye y converge entrada por entrada. Sus límites son puntos fijos.

### Resultado A3. Invariancia respecto de un fondo uniforme

Sea \(E=J-I\), con ceros en diagonal y unos fuera. Para \(c\ge0\),

\[
\boxed{\mathcal O_n(D+cE)=\mathcal O_n(D).}
\]

En las diferencias con `k != i,j`, el sumando `c` se cancela. Para \(a\ge0\), \(\mathcal O_n(aD+cE)=a\mathcal O_n(D)\). Se verificó en 300 matrices aleatorias con error de coma flotante inferior a \(10^{-12}\). La identidad tiene una demostración algebraica independiente de la simulación.

### Resultado A4. Lipschitz en norma del máximo

Para matrices simétricas huecas \(D,E\),

\[
\|\mathcal O_n(D)-\mathcal O_n(E)\|_\infty\le 2\|D-E\|_\infty.
\]

Se aplica \(\bigl||a|-|b|\bigr|\le|a-b|\) a cada sumando.

## B. Nueva variante conservadora / anclada

Fijada una métrica estricta \(D_0\) y un parámetro \(0\le\lambda<\tfrac12\), definimos la sucesión

\[
R_{t+1}=(1-\lambda)D_0+\lambda\mathcal O_n(R_t),\qquad R_0=D_0.
\]

### Resultado B1. Contracción certificada

Por A4, la transformación \(G(R)=(1-\lambda)D_0+\lambda\mathcal O_n(R)\) tiene constante Lipschitz \(2\lambda<1\) en norma del máximo. Por el teorema del punto fijo de Banach, existe un **único** punto fijo \(R_*\) y toda iteración converge geométricamente. \(R_*\) es una métrica estricta y

\[
(1-\lambda)D_0\le R_*\le D_0.
\]

La cota inferior se obtiene por no negatividad; la superior usando \(\mathcal O_n(R_*)\le R_*\) y la ecuación del punto fijo.

La implementación informa la cota a posteriori conservadora

\[
\|R_t-R_*\|_\infty\le\frac{\|R_t-R_{t-1}\|_\infty}{1-2\lambda}.
\]

**Estabilidad respecto de datos:** si se cambian las distancias originales de \(D_0\) a \(E_0\), sus puntos fijos satisfacen

\[
\|R_*(D_0)-R_*(E_0)\|_\infty\le\frac{1-\lambda}{1-2\lambda}\|D_0-E_0\|_\infty.
\]

Esta variante elimina el colapso de distancias positivas, pero **no** supone mejor agrupamiento: en las pruebas empíricas con enlace promedio a menudo reproduce un comportamiento parecido a la distancia original.

### Resultado B2. Multiescala

Para \(w_t\ge0\), \(w_0>0\), \(\sum w_t=1\),

\[
\rho(i,j)=\sum_{t=0}^T w_tD_t(i,j)
\]

es una métrica estricta cuando \(D_0\) lo es, ya que todos los \(D_t\) son pseudométricas. También está acotada por \(w_0D_0\le\rho\le D_0\).

### Identidad útil (no hay que presentarla como una idea original distinta)

El promedio de la distancia L1 entre las filas completas, \(P(D)_{ij}=\tfrac1n\sum_k|D_{ik}-D_{jk}|\), satisface

\[
P(D)=\frac{n-2}{n}\mathcal O_n(D)+\frac{2}{n}D.
\]

Es una relajación de la transformación original y conserva las distancias estrictamente positivas si \(D\) es métrica.

## C. Transformación exacta de dos grupos homogéneos

Supongamos dos grupos de tamaños `r,s`, `n=r+s>=3`, con distancia interna constante `a` en el primero y `b` en el segundo, y distancia cruzada constante `c`, compatibles con una métrica. En una iteración, **todas las distancias internas se hacen cero**. La distancia entre grupos queda

\[
\boxed{c'=\frac{(r-1)|c-a|+(s-1)|c-b|}{n-2}}.
\]

El resultado es una pseudométrica binaria y, por tanto, un punto fijo. Si \(c\ge\max\{a,b\}\), entonces

\[
c'=c-\frac{(r-1)a+(s-1)b}{n-2}.
\]

Es una reducción estructural exacta; **no** demuestra una superioridad de clasificación ante ruido o valores atípicos.

## D. Teorema fuerte `3+1` para n=4 — desigualdad exacta

Sean `x_i=d(0,i)` las distancias entre un punto aislado y los puntos `1,2,3`. Sean `y_ij=d(i,j)` las internas. Toda terna interna que satisfaga las desigualdades triangulares se escribe

\[
y_{ij}=u_i+u_j,\qquad u_i\ge0.
\]

Pongamos \(Y=y_{12}+y_{13}+y_{23}=2\sum_i u_i\). Por las desigualdades triangulares \(|x_i-x_j|\le u_i+u_j\). En el régimen local de separación \(\min x_i>\max y_{ij}\), la recurrencia es

\[
x'_i=\frac{\sum_jx_j-\sum_ju_j-x_i-u_i}{2},
\]

\[
y'_{ij}=\frac{|x_i-x_j|+|u_i-u_j|}{2},
\quad u'_i=\frac{y'_{ij}+y'_{ik}-y'_{jk}}{2}.
\]

### Lema de contracción óptima

\[
\boxed{Y_{t+3}\le\frac12Y_t.}
\]

**Demostración asistida por computadora con certificados racionales exactos:**

1. Homogeneidad permite normalizar \(\sum u_i=1\) (entonces \(Y_0=2\)); traslación común de `x_i` permite fijar \(x_1=0\). Quedan cuatro variables reales libres y restricciones lineales.
2. El sistema es lineal a trozos. En cada uno de los tres pasos se consideran las seis ordenaciones posibles de los `x_i` y las seis de los `u_i` (36 ramas). Los empates pertenecen a al menos una rama y se manejan con desigualdades no estrictas.
3. En cada rama, el siguiente estado y \(Y_t\) son formas afines. Para demostrar \(Y_t\le1\) en un politopo de restricciones \(Az\le b\), basta exhibir un vector racional \(\lambda\ge0\) tal que \(A^T\lambda=c\) y \(c_0+b^T\lambda\le1\), siendo \(Y_t=c\cdot z+c_0\). Éste es un certificado dual verificable con sumas y productos racionales exactos.
4. Se certifican 12 ramas tras un paso, 816 nuevas ramas tras dos pasos y las 1.728 restantes tras tres: **2.556 hojas** que cubren todas las posibles secuencias de signos. El archivo `resultados/certificado_q_mitad.json` contiene los certificados; el script autónomo `experiments/verificar_certificado_exacto.py` reconstruye las fórmulas con `fractions.Fraction`, verifica los multiplicadores y comprueba cobertura exhaustiva. No utiliza optimización en coma flotante.
5. La constante \(1/2\) es óptima: existen configuraciones de igualdad, por ejemplo \(u=(h,0,0)\) y \(x=(t+h,t,t)\) con \(t\gg h>0\), para las cuales \(Y_3=Y_0/2\).

**Estado epistemológico:** la verificación exacta ha sido ejecutada y superada en este proyecto. El contenido de la reducción y el código del verificador deben ser objeto de revisión independiente antes de considerar el resultado apto para una revista.

### Corolario: estabilidad cuantitativa local

Para datos suficientemente cercanos a un punto fijo `3+1`,\(Y_t\le2^{-\lfloor t/3\rfloor}Y_0\) y \(\sum_{t\ge0}Y_t\le6Y_0\). Con \(X_0=x_1+x_2+x_3\), una condición suficiente que garantiza que se mantiene la separación de los grupos es

\[
\boxed{X_0>11Y_0.}
\]

En efecto, \(X_{t+1}=X_t-Y_t\) y \(\operatorname{osc}(x_t)\le Y_t\le Y_0\) implican

\[
\min_i x_{i,t}\ge\frac{X_0-6Y_0}{3}-\frac{2Y_0}{3}=\frac{X_0-8Y_0}{3}>Y_0\ge\max y_{ij,t}.
\]

De aquí se concluye que \(d_t\to c_\infty\Delta_{3+1}\) con \(c_\infty\ge(X_0-6Y_0)/3>0\).

## E. Límites explícitos y cautelas

- Este proyecto investiga **una transformación de distancias**, no un clasificador que estime automáticamente las clases.
- Una métrica binaria con distancia cero entre objetos distintos es **pseudométrica**.
- El colapso al límite a lo sumo en dos clases no implica que \(D_2\) produzca dos clases, ni que esa agrupación coincida con clases conocidas.
- El límite puede depender discontinuamente del dato inicial y la convergencia puede ser muy lenta (caso 2+2 de cuatro puntos). El cálculo de un número finito de iteraciones no certifica el límite.
- Añadir una observación o duplicar otra modifica la propia transformación entre observaciones previas: es un método **transductivo**.
- El coste computacional exacto genérico sigue siendo \(O(n^3)\) por iteración. La versión eficiente utiliza memoria \(O(n^2)\), a diferencia de una difusión NumPy tridimensional que usa \(O(n^3)\) memoria.
- La distancia divisorial de Jaccard es una **línea de investigación separada**. `divisor_jaccard` se incluye solo como ejemplo reproducible de la primera idea; no se ha demostrado que fusionarla con el operador mejore las agrupaciones.
