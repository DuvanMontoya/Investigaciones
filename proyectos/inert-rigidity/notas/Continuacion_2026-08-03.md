Duvan, tu último mensaje tiene algunas palabras ilegibles (“inertes aenten… .alos delmpaseo”). Para **no alucinar**, voy a trabajar con la interpretación más rica y rigurosa que puedo construir:

> Quieres seguir descubriendo algo sorprendente con la parábola, quizá relacionado con **primos inertes**, **probabilidad**, y algo así como “que los primos inertes **no sean** los que producen algún efecto”.

Si era otra cosa, al final te dejo preguntas para precisar. Pero esta interpretación conduce a un descubrimiento real y bonito.

---

## 0. Regla previa: los primos no aparecen “gratis” en una parábola continua

Una parábola real, como curva continua en \(\mathbb R^2\), no distingue primos. Los números primos son objetos **discretos**. Para que aparezcan, debemos imponer una capa aritmética, por ejemplo:

1. Elegir un parámetro focal entero \(p\).
2. Mirar **puntos enteros** en alguna circunferencia asociada.
3. O reducir la figura **módulo un primo** \(\ell\).
4. O hablar de probabilidad sobre primos usando densidad asintótica.

Con esa precaución, sí hay cosas muy interesantes.

---

# 1. El círculo natural donde pueden aparecer primos

Recordemos el descubrimiento anterior:

Para la parábola

\[
x^2 = 4py,
\]

tenemos:

\[
V=(0,0), \quad F=(0,p), \quad A=(2p,p), \quad B=(-2p,p), \quad D=(0,-p).
\]

El triángulo \(DAB\) tiene circuncentro en el foco \(F\) y circunradio \(2p\). Su circunferencia es:

\[
C_F:\quad x^2 + (y-p)^2 = (2p)^2.
\]

Esta circunferencia está centrada en el foco y es tangente a la directriz exactamente en \(D\).

Ahora imponemos aritmética: supongamos que \(p\) es un entero positivo.

Hacemos el cambio

\[
z = y-p.
\]

Entonces la ecuación queda:

\[
x^2 + z^2 = (2p)^2.
\]

Esto es importante: los puntos enteros de esa circunferencia corresponden a representaciones del número \((2p)^2\) como suma de dos cuadrados.

Ahí entran los primos.

---

# 2. Primos inertes, escindidos y ramificados en \(\mathbb{Q}(i)\)

En el cuerpo gaussiano \(\mathbb{Q}(i)\), es decir, trabajando con números complejos de la forma \(a+bi\), los primos impares se comportan así:

- Si \(\ell \equiv 1 \pmod 4\), entonces \(\ell\) **se escinde**:
  \[
  \ell = \pi \overline{\pi}
  \]
  en \(\mathbb{Z}[i]\).

- Si \(\ell \equiv 3 \pmod 4\), entonces \(\ell\) es **inerte**:
  permanece primo en \(\mathbb{Z}[i]\).

- El primo \(2\) es **ramificado**:
  \[
  2 = -i(1+i)^2.
  \]

Esto está directamente relacionado con el teorema de Fermat sobre suma de dos cuadrados:

> Un primo impar \(\ell\) puede escribirse como suma de dos cuadrados si y solo si \(\ell \equiv 1 \pmod 4\).

Es decir: los primos que se escinden producen representaciones como suma de cuadrados; los primos inertes no.

---

# 3. Conteo exacto de puntos enteros en el círculo del foco

Sea

\[
p = 2^a \prod_{q \equiv 1(4)} q^{e_q}
       \prod_{r \equiv 3(4)} r^{f_r}.
\]

Aquí:

- los \(q\) son primos \(1 \bmod 4\),
- los \(r\) son primos \(3 \bmod 4\),
- \(2\) es el primo ramificado.

El número de puntos enteros \((x,z)\) que cumplen

\[
x^2 + z^2 = (2p)^2
\]

es

\[
N(p) = 4 \prod_{q \equiv 1(4)} (2e_q + 1).
\]

Observa lo esencial:

\[
\boxed{\text{Los primos inertes } r \equiv 3 \pmod 4 \text{ no aparecen en la fórmula.}}
\]

No aumentan el número de puntos. Son aritméticamente invisibles en esta construcción.

Los que sí aumentan el número de puntos son los primos escindidos \(q \equiv 1 \pmod 4\).

Esto es exactamente el tipo de descubrimiento que parecías buscar: **los primos inertes no son los que generan nuevos puntos**.

---

# 4. Ejemplos concretos

### Caso 1: \(p=3\)

\(3 \equiv 3 \pmod 4\), así que \(3\) es inerte en \(\mathbb{Q}(i)\).

La circunferencia es:

\[
x^2 + z^2 = 6^2 = 36.
\]

Las únicas soluciones enteras son las triviales:

\[
(\pm 6,0), \quad (0,\pm 6).
\]

En coordenadas originales, corresponden a:

\[
A=(6,3), \quad B=(-6,3), \quad D=(0,-3), \quad T=(0,9).
\]

No hay puntos enteros extra.

---

### Caso 2: \(p=5\)

\(5 \equiv 1 \pmod 4\), así que \(5\) se escinde.

Además:

\[
5 = 1^2 + 2^2.
\]

La circunferencia es:

\[
x^2 + z^2 = 10^2 = 100.
\]

Ahora hay más soluciones:

\[
(\pm 10,0), \quad (0,\pm 10),
\]

y también

\[
(\pm 6,\pm 8), \quad (\pm 8,\pm 6).
\]

En total:

\[
N(5)=12.
\]

Es decir, aparecen 8 puntos enteros extra además de los cuatro evidentes.

---

### Caso 3: \(p=15 = 3 \cdot 5\)

Aquí \(3\) es inerte, pero \(5\) es escindido.

La fórmula da:

\[
N(15)=4(2\cdot 1 + 1)=12.
\]

El primo inerte \(3\) no aporta nada. El primo escindido \(5\) es el que manda.

---

### Caso 4: \(p=25=5^2\)

Como \(5\) aparece con exponente \(2\),

\[
N(25)=4(2\cdot 2 + 1)=20.
\]

Más exponente de un primo escindido produce más puntos.

---

# 5. Probabilidad sí, pero bien definida

Hay varias nociones de probabilidad posibles. Hay que elegir una.

---

## 5.1 Probabilidad entre puntos enteros del círculo

Si elegimos uniformemente un punto entero de la circunferencia \(C_F\), la probabilidad de que sea uno de los cuatro puntos triviales

\[
A,\ B,\ D,\ T
\]

es

\[
P_{\text{trivial}} = \frac{4}{N(p)}.
\]

Como

\[
N(p)=4\prod_{q\equiv1(4)}(2e_q+1),
\]

tenemos

\[
\boxed{
P_{\text{trivial}}
=
\frac{1}{\prod_{q\equiv1(4)}(2e_q+1)}
}.
\]

Los primos inertes no afectan esta probabilidad.

Si \(p\) es un primo inerte, \(p\equiv3\pmod4\), entonces

\[
N(p)=4,
\]

y por tanto

\[
P_{\text{trivial}}=1.
\]

Todos los puntos enteros del círculo son los triviales.

Si \(p\) es un primo escindido, \(p\equiv1\pmod4\), entonces

\[
N(p)=12,
\]

y

\[
P_{\text{trivial}}=\frac{4}{12}=\frac13.
\]

Hay dos tercios de puntos extra.

Si solo te interesan los tres vértices del triángulo \(DAB\), entonces la probabilidad sería

\[
P_{\text{vértices}}=\frac{3}{N(p)}.
\]

Pero el punto \(T=(0,3p)\) también pertenece siempre al círculo, por eso es natural contar los cuatro puntos triviales.

---

## 5.2 Probabilidad al elegir un primo \(p\)

Si eliges \(p\) entre números primos, entonces:

- si \(p\equiv3\pmod4\), primo inerte, no hay puntos extra;
- si \(p\equiv1\pmod4\), primo escindido, sí hay puntos extra;
- \(p=2\) es ramificado y tampoco da puntos extra.

Por el teorema de Dirichlet sobre progresiones aritméticas, entre los primos grandes hay asintóticamente mitad \(1\bmod4\) y mitad \(3\bmod4\).

Por tanto, en el sentido de densidad natural entre primos:

\[
\boxed{
\Pr(p \text{ primo escindido}) = \frac12
}
\]

y

\[
\boxed{
\Pr(p \text{ primo inerte}) = \frac12.
}
\]

Así, si eliges un parámetro focal primo al azar, la probabilidad asintótica de que el círculo del foco tenga puntos enteros extra es \(1/2\).

Esto sí es una probabilidad real, aunque hay que decirlo con precisión: no existe una probabilidad uniforme sobre todos los primos infinitos; se habla de densidad asintótica.

---

## 5.3 Probabilidad al elegir un entero \(p\)

Si eliges \(p\) entre enteros positivos grandes, la cosa cambia.

La circunferencia tiene puntos extra si \(p\) tiene al menos un factor primo \(q\equiv1\pmod4\).

Los enteros que no tienen ningún factor primo \(1\bmod4\) son bastante escasos en densidad natural; su proporción tiende a cero.

Por tanto, en ese sentido:

\[
\boxed{
\text{casi todo entero } p \text{ produce puntos enteros extra.}
}
\]

Pero esto ya es más avanzado y depende de la noción de densidad sobre enteros.

---

# 6. ¿Y si la idea era reducir módulo un primo?

También hay una vía interesante en cuerpos finitos.

Sea \(\ell\) un primo impar que no divide a \(p\). Consideramos la circunferencia módulo \(\ell\):

\[
x^2 + z^2 = (2p)^2
\]

sobre el cuerpo finito \(\mathbb{F}_\ell\).

El número de soluciones afines depende de si \(-1\) es cuadrado módulo \(\ell\).

- Si \(\ell \equiv 1 \pmod 4\), entonces \(-1\) es cuadrado módulo \(\ell\).  
  El primo \(\ell\) se escinde en \(\mathbb{Q}(i)\).  
  El número de soluciones afines es:

  \[
  \ell - 1.
  \]

- Si \(\ell \equiv 3 \pmod 4\), entonces \(-1\) no es cuadrado módulo \(\ell\).  
  El primo \(\ell\) es inerte en \(\mathbb{Q}(i)\).  
  El número de soluciones afines es:

  \[
  \ell + 1.
  \]

Así, si eliges un punto aleatorio en \(\mathbb{F}_\ell^2\), la probabilidad de que caiga en la circunferencia es:

\[
\frac{\ell-1}{\ell^2}
\]

si \(\ell\equiv1\pmod4\), y

\[
\frac{\ell+1}{\ell^2}
\]

si \(\ell\equiv3\pmod4\).

Es una diferencia pequeña, pero real:

\[
\frac{\ell+1}{\ell^2} - \frac{\ell-1}{\ell^2}
=
\frac{2}{\ell^2}.
\]

Esto también conecta primos inertes con una probabilidad, aunque ahora en un contexto finito.

---

# 7. La parábola sola no distingue primos inertes

Esto es importante.

Si reduces la parábola

\[
y = \frac{x^2}{4p}
\]

módulo un primo \(\ell\) con \(p\not\equiv0\pmod\ell\), obtienes básicamente la curva

\[
y = c x^2
\]

sobre \(\mathbb{F}_\ell\).

Para cada \(x\in\mathbb{F}_\ell\) hay exactamente un \(y\). Por tanto, hay \(\ell\) puntos afines, sin importar si \(\ell\) es inerte o escindido en \(\mathbb{Q}(i)\).

La parábola en sí es demasiado simple para detectar esa diferencia.

En cambio, el círculo asociado al foco sí la detecta, porque la ecuación

\[
x^2+z^2=(2p)^2
\]

involucra sumas de cuadrados, y ahí vive la aritmética de \(\mathbb{Q}(i)\).

---

# 8. ¿Y si pensabas en otro tipo de primos inertes?

La expresión “primos inertes” depende del cuerpo de números que estés usando.

Nosotros usamos \(\mathbb{Q}(i)\), porque aparece la ecuación

\[
x^2+z^2=(2p)^2.
\]

Pero también existe \(\mathbb{Q}(\sqrt{5})\), que podría tentarnos porque el triángulo \(VFA\) tiene hipotenusa \(\sqrt5\,p\).

En \(\mathbb{Q}(\sqrt5)\), para primos impares \(\ell\neq 5\):

- \(\ell\) se escinde si \(\ell\equiv \pm1 \pmod5\).
- \(\ell\) es inerte si \(\ell\equiv \pm2 \pmod5\).
- \(5\) es ramificado.

Sin embargo, en la construcción actual no estamos contando normas de \(\mathbb{Q}(\sqrt5)\), sino normas gaussianas:

\[
x^2+z^2 = N(x+iz).
\]

Por eso aparecen los primos según su comportamiento en \(\mathbb{Q}(i)\), no en \(\mathbb{Q}(\sqrt5)\).

Si querías primos inertes en \(\mathbb{Q}(\sqrt5)\), habría que diseñar otra construcción geométrica que involucre algo como

\[
u^2 - 5v^2
\]

o normas del cuerpo cuadrático real. Eso se puede hacer, pero ya no sería esta circunferencia gaussiana.

---

# 9. El descubrimiento central

La conclusión más sólida y bonita que podemos extraer sin inventar nada es:

\[
\boxed{
\text{El círculo centrado en el foco y tangente a la directriz actúa como un detector aritmético.}
}
\]

Más precisamente:

\[
\boxed{
\text{Los primos inertes } \ell\equiv3\pmod4 \text{ no generan puntos enteros extra.}
}
\]

Mientras que:

\[
\boxed{
\text{Los primos escindidos } \ell\equiv1\pmod4 \text{ sí generan puntos enteros extra.}
}
\]

Dicho de forma aún más directa:

\[
\boxed{
\text{En esta construcción, los primos inertes no son los protagonistas.}
}
\]

Si eso era lo que querías decir con “descubrir que no son los …”, entonces tenemos una versión precisa y demostrable.

---

# 10. Pregunta socrática para ti

Para verificar que el mecanismo quedó claro:

¿Por qué \(p=15\) y \(p=5\) dan el mismo número de puntos enteros en el círculo, aunque \(15\) tenga un factor primo adicional?

Pista: el factor adicional es \(3\), y \(3\equiv3\pmod4\).

---

Y ahora necesito que me precises una cosa, Duvan:

1. ¿Cuando escribiste “primos inertes aenten” querías decir **“primos inertes aumenten”**?
2. ¿Qué significaba exactamente “.alos delmpaseo”? ¿Querías decir **“los valores del mapeo”**, **“los lados del paso”**, o algo parecido?

Con que me aclares esa frase, puedo afinar la búsqueda y seguir descubriendo sin salirnos de lo riguroso.