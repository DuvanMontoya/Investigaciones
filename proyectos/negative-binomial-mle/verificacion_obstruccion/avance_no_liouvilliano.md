# Binomial negativa: una obstrucción a la forma cerrada elemental

**Nota de trabajo — 19 de octubre de 2026.**

Esta nota continúa el documento «Binomial negativa: del dato a la inversión exacta» (17.10.2026). Las aplicaciones matemáticas siguientes se derivaron en esta revisión a partir de un resultado clásico de Rosenlicht. No se reivindica prioridad bibliográfica, revisión por pares ni verificación formal por ordenador. No se ha obtenido una reducción finita del EMV a una familia convencional de funciones especiales.

## 1. Modelo y sentido de la pregunta

Se mantiene la parametrización

\[
\Pr(X=x)=\frac{\Gamma(r+x)}{\Gamma(r)x!}p^r(1-p)^x,
\qquad r>0,\quad 0<p<1.
\]

Para una distribución empírica finita, sean $\mu>0$ su media, $K$ su mayor conteo y $a_j=\Pr_{\rm emp}(X>j)$. Después de perfilar $p$, la ecuación estacionaria es

\[
S(r)=\sum_{j=0}^{K-1}\frac{a_j}{r+j}-\log\left(1+\frac{\mu}{r}\right)=0,
\qquad p=\frac{r}{r+\mu}.
\]

La pregunta funcional es si una rama del estimador, al variar los pesos empíricos, es una expresión elemental uniforme y analítica. No se identifica esta pregunta con decidir si un valor numérico aislado admite alguna expresión especial. Las funciones liouvillianas constituyen una clase que incluye las elementales y permite además torres finitas de adjunciones algebraicas, primitivas y exponenciales de primitivas respecto de la variable independiente.

Los pesos reales se utilizan para la extensión analítica de la log-verosimilitud ponderada. Cuando son racionales, representan una muestra ordinaria después de elegir un denominador común. La distribución del modelo no se trunca.

## 2. Herramientas externas

Usamos el caso de una pareja de la proposición de Rosenlicht [1, p. 21]: si $u,v$ pertenecen a una extensión liouvilliana de un campo diferencial $k$, sin ampliar sus constantes, si $u'/u=v'$, y si $k(u,v)$ es algebraico tanto sobre $k(u)$ como sobre $k(v)$, entonces $u,v$ son algebraicos sobre $k$.

También usamos la observación de [1, p. 22]: dos funciones algebraicas sobre $\mathbb C(t)$ relacionadas por $u=\exp v$ son constantes. Una forma de comprobarlo es considerar $du/u=dv$ en la curva algebraica compacta común: el residuo izquierdo es el orden de un cero o polo de $u$; el derecho tiene residuo cero. Por tanto $u$ no tiene ceros ni polos y es constante; también lo es $v$.

Las aplicaciones de esta técnica a Lambert $W$ y Wright $\omega$ están expuestas en [2]. Esos resultados no se atribuyen a la presente investigación.

## 3. Teorema A: no-Liouvillianidad en la familia 0,1,2 con media fija

**Enunciado.** Fíjese $0<\mu<1$. Para

\[
\frac{\mu^2}{2}<c<\frac{\mu}{2},
\]

considérense los pesos

\[
q_0=1-\mu+c,\qquad q_1=\mu-2c,\qquad q_2=c.
\]

La única raíz positiva $r(c)$ de la ecuación de máxima verosimilitud no es liouvilliana sobre $\mathbb C(c)$. En particular, no admite una expresión elemental uniforme en $c$. Tampoco la admiten $p(c)$ ni $1/r(c)$.

**Existencia y regularidad.** La ecuación toma la forma

\[
\frac{\mu-c}{r}+\frac{c}{r+1}=\log\left(1+\frac{\mu}{r}\right).
\]

Equivale a $G_\mu(r)=c$, donde

\[
G_\mu(r)=\mu(r+1)-r(r+1)\log\left(1+\frac{\mu}{r}\right)
=\frac{\mu^2}{2}+\int_0^\mu\frac{s(1-s)}{r+s}\,ds.
\]

Por tanto

\[
G_\mu'(r)=-\int_0^\mu\frac{s(1-s)}{(r+s)^2}\,ds<0.
\]

Los límites de $G_\mu$ son $\mu$ cuando $r\downarrow0$ y $\mu^2/2$ cuando $r\to\infty$. Hay una única raíz en el intervalo anunciado y depende analíticamente de $c$. El signo de $r(r+1)S(r)=G_\mu(r)-c$ demuestra que es el máximo global del perfil.

**Prueba de la obstrucción.** Supongamos que $r(c)$ es liouvilliana como germen local. Trabajamos sobre $k=\mathbb C(c)$, con derivación respecto de $c$, en un campo de gérmenes meromorfos cuya constante es $\mathbb C$. Definimos

\[
u=1+\frac{\mu}{r},\qquad
v=\frac{\mu}{r}-\frac{c}{r(r+1)}.
\]

Entonces $e^v=u$ y $u'/u=v'$. Ambas funciones serían liouvillianas por ser racionales en $r,c$.

Como $r=\mu/(u-1)$,

\[
k(u,v)=k(r)=k(u).
\]

Además, la definición de $v$ da

\[
vr^2+(v-\mu)r+c-\mu=0.
\]

El coeficiente $v$ no se anula en la rama real, porque $v=\log u>0$. Así, $r$ es algebraico de grado a lo sumo dos sobre $k(v)$. Se cumplen todas las hipótesis de Rosenlicht, por lo que $u,v$ son algebraicos sobre $\mathbb C(c)$.

La relación exponencial obliga a que $u,v$ sean constantes. Como $\mu$ está fija, también lo sería $r=\mu/(u-1)$. Pero, para ese $r>0$ constante,

\[
\frac{d}{dc}\left(\frac{\mu}{r}-\frac{c}{r(r+1)}\right)
=-\frac1{r(r+1)}\ne0.
\]

Esto contradice la constancia de $v$. Queda demostrado el enunciado para $r$. Las relaciones racionales $r=\mu p/(1-p)$ y $r=1/(1/r)$ dan los otros casos. $\square$

## 4. Teorema B: el valor exacto de p separa histogramas racionales, incluso con medias diferentes

**Enunciado.** Dos distribuciones empíricas racionales finitas y distintas no pueden compartir el mismo valor $p\in(0,1)$ correspondiente a raíces positivas finitas de sus ecuaciones perfiladas. No se exige que las medias coincidan ni se presupone unicidad global.

**Prueba.** Para cada distribución, escribimos $u=1/p>1$ y definimos

\[
\Phi(u)=\frac{a_0}{\mu}(u-1)
+\sum_{j=1}^{K-1}\frac{a_j(u-1)}{\mu+j(u-1)}.
\]

La ecuación es $\Phi(u)=\log u$. Todos sus coeficientes son racionales. El valor $u$ es trascendente: si fuera algebraico, $\Phi(u)>0$ sería algebraico, y $e^{\Phi(u)}=u$ contradiría Hermite–Lindemann, como en el teorema 7.1 del documento de partida.

Supóngase que dos distribuciones comparten $u$. Entonces $\Phi_1(u)-\Phi_2(u)=0$. Una función racional no nula con coeficientes racionales no puede anularse en un número trascendente. En consecuencia, $\Phi_1=\Phi_2$ como funciones racionales.

Una raíz positiva finita requiere $K\ge2$: si $K=1$, el score es $\mu/r-\log(1+\mu/r)>0$.

Para $K\ge2$, los polos finitos de $\Phi$ son exactamente

\[
u_j=1-\frac{\mu}{j},\qquad j=1,\ldots,K-1.
\]

Son distintos. Sus residuos son

\[
\operatorname{Res}_{u=u_j}\Phi(u)=-\frac{a_j\mu}{j^2}\ne0,
\]

porque todas las colas hasta $K-1$ son positivas. No hay cancelaciones. La cantidad de polos determina $K$; el menor polo $1-\mu$ determina $\mu$; los residuos recuperan los $a_j$ para $j\ge1$; y la pendiente en el infinito,

\[
\lim_{u\to\infty}\frac{\Phi(u)}u=\frac{a_0}{\mu},
\]

recupera $a_0$. Así, las dos tablas de colas y los dos histogramas coinciden, contradicción. $\square$

**Alcance.** Se habla de histogramas normalizados, no del orden de la muestra ni de su tamaño antes de replicarla. El resultado es de igualdad exacta; no proporciona reconstrucción estable a partir de decimales de $p$, suficiencia estadística ni precisión inferencial.

## 5. Teorema C: familias racionales generales

**Hipótesis.** Sean $q_0(t),\ldots,q_K(t)\in\mathbb Q(t)$, sin polos en un intervalo abierto $I$, no negativas, de suma uno, con $q_K(t)>0$ y media $\mu(t)>0$. Supóngase que el vector de pesos no es constante y que existe una rama real analítica $r(t)>0$, finita, que satisface el score para todo $t\in I$.

**Conclusión.** Ni $r(t)$ ni $p(t)=r(t)/(r(t)+\mu(t))$ son liouvillianas sobre $\mathbb C(t)$.

**Prueba.** Sea $a_j(t)=\sum_{k=j+1}^K q_k(t)$ y defínanse

\[
u=1+\frac{\mu(t)}r,\qquad v=\sum_{j=0}^{K-1}\frac{a_j(t)}{r+j}.
\]

Si $r$ fuera liouvilliana, también lo serían $u,v$, con $u'/u=v'$. Sobre $k=\mathbb C(t)$ se tiene $k(u,v)=k(r)=k(u)$. Además, $r$ satisface el polinomio

\[
v\prod_{j=0}^{K-1}(X+j)
-\sum_{j=0}^{K-1}a_j(t)\prod_{\ell\ne j}(X+\ell)=0
\]

al sustituir $X=r$. Es un polinomio no nulo de grado $K$, pues su coeficiente principal es $v=\log u>0$. De aquí que $k(r)$ sea algebraico sobre $k(v)$.

Por Rosenlicht y la observación sobre funciones algebraicas relacionadas exponencialmente, $u,v$ serían constantes. Luego $p=1/u$ sería constante. Como los pesos son funciones racionales no constantes, existen dos parámetros racionales $t_1,t_2\in I$ que producen histogramas distintos. Sus pesos y medias son racionales, y sus raíces finitas tendrían el mismo $p$, contradiciendo el teorema B.

Por último, si $p$ fuera liouvilliana, $r=\mu(t)p/(1-p)$ también lo sería. $\square$

No se necesita invocar unicidad de la raíz ni restringir la media a valores menores que uno. Se requiere la existencia de la rama analítica declarada. En un entorno de una muestra racional con raíz simple, la regularidad local se obtiene del teorema de la función implícita.

## 6. Transformación exacta a una ecuación polinómico-exponencial

Para el caso 0,1,2, ponemos

\[
w=\log\left(1+\frac{\mu}r\right)>0,\qquad r=\frac{\mu}{e^w-1}.
\]

La ecuación equivale, para $w>0$, a

\[
(c-\mu)e^{2w}+
(\mu w-\mu^2+2\mu-2c)e^w+
\mu(\mu-1)w+\mu^2-\mu+c=0.
\]

La identidad se verificó con SymPy. No es una solución explícita. En particular, tratarla como una cuadrática en $e^w$ no despeja $w$, pues sus coeficientes también dependen de $w$. Su discriminante como cuadrática en $e^w$ es

\[
\mu^2\big((w+\mu)^2-4cw\big).
\]

En la región estadística $0<c<\mu$, el polinomio cuadrático interior tiene dos raíces complejas distintas: su discriminante es $16c(c-\mu)\ne0$. Por tanto, no es un cuadrado en $\mathbb C(w)$. Esto descarta esa simplificación racional directa, no todas las representaciones por funciones especiales.

Un resultado adicional, obtenido diferenciando la ecuación a media fija, es

\[
\frac{dr}{dc}=
\frac{r(r+1)(r+\mu)}
{c(2r+1)(r+\mu)-\mu^2(r+1)^2}.
\]

Esta ecuación diferencial racional caracteriza localmente la rama con una condición inicial adecuada. No constituye una forma cerrada: no se ha resuelto en una familia especial conocida.

## 7. Qué se excluye y qué sigue sin decidirse

La obstrucción se refiere a una expresión funcional uniforme, con continuación analítica al variar los pesos. Las funciones trigonométricas e inversas trigonométricas locales están incluidas en la clase elemental compleja, mediante exponenciales, logaritmos y operaciones algebraicas.

No se ha demostrado que cada número aislado obtenido para una muestra carezca de toda expresión elemental especial. Tampoco se ha demostrado la inexistencia de una representación usando Lambert W, otras funciones especiales no liouvillianas, integrales definidas con parámetro o series convergentes. Una integral con parámetro no equivale a una cadena finita de primitivas respecto de ese parámetro.

Si únicamente se exigiera una identidad en un conjunto discreto de conteos enteros, sin una fórmula analítica uniforme en las frecuencias, sería una pregunta distinta. Para pesos racionales densos, una expresión elemental regular que represente el estimador en todos ellos se extendería por continuidad al intervalo; esa clase sí queda excluida.

La originalidad de las aplicaciones a la binomial negativa debe verificarse bibliográficamente. Los teoremas externos no son nuevos. Esta nota no es una declaración de descubrimiento de frontera.

## 8. Comprobaciones reproducibles

`verificacion_emv.py` comprueba simbólicamente la relación cuadrática, la transformación exponencial, el discriminante, la derivada del estimador y los residuos de la función racional $\Phi$ para $K=5$. Compara asimismo cinco raíces por bisección con la fórmula integral de fase del documento original.

La ejecución adjunta utilizó mpmath 1.3.0, SymPy 1.14.0 y 100 dígitos internos. Los resultados completos están en `resultados.json`. Las discrepancias menores que $10^{-90}$ son acuerdos entre evaluaciones, no intervalos certificados ni pruebas de no-Liouvillianidad.

```sh
python -m pip install sympy mpmath
python verificacion_emv.py --dps 80 --salida resultados.json
```

## Referencias

[1] Maxwell Rosenlicht. *On the explicit solvability of certain transcendental equations*. Publications Mathématiques de l'IHÉS 36 (1969), 15–22. DOI: 10.1007/BF02684595. Se consultaron el artículo original, la proposición de la página 21 y la observación de la página 22. La ficha digital muestra también la grafía «Rosenlight».

[2] Manuel Bronstein, Robert M. Corless, James H. Davenport y David J. Jeffrey. *Algebraic properties of the Lambert W function from a result of Rosenlicht and of Liouville*. Integral Transforms and Special Functions 19(10) (2008), 709–712. DOI: 10.1080/10652460802332342. Se consultó la copia de autor alojada en Simon Fraser University.

[3] *Binomial negativa: del dato a la inversión exacta*, documento proporcionado por el usuario, 17.10.2026, 46 páginas. Base: score perfilado, trascendencia, positividad para media pequeña e integral de fase. Los teoremas A–C de esta nota no figuran como tales en ese documento.
