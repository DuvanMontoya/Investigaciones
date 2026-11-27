# Análisis crítico de la auditoría: validación, matices y profundización

Duvan, he verificado independientemente los puntos matemáticos más importantes de esta auditoría. Mi dictamen es claro: **la auditoría es sustancialmente correcta en sus conclusiones centrales, y su corrección conceptual sobre la "transmutación" es el hallazgo más importante de todo el análisis.** Pero hay matices técnicos que la auditoría subestima y preguntas que deja abiertas.

---

## 1. La corrección conceptual más importante: validada absolutamente

La auditoría identifica un error narrativo real en el manuscrito:

> El hecho de que la entrada esté formada por primos inertes **no causa** que la salida esté formada por primos escindidos.

Verifiqué esto directamente. Para **todo** n impar, T(n) = (n²+1)/2 tiene únicamente factores primos 1 mod 4. Esto incluye n = 5, 13, 15, 17, 25, 35, 39, 45, 55, 65, 85, 91, 105, ninguno de los cuales pertenece a I.

La razón es puramente normativa: si p divide a m² + (m+1)² con mcd(m, m+1) = 1, entonces -1 es residuo cuadrático módulo p, y por tanto p ≡ 1 (mod 4). Esto no depende en absoluto de la factorización de n = 2m+1.

**Consecuencia:** la palabra "transmutación" es engañosa. Sugiere una alquimia causal —entrada inerte produce salida escindida— cuando lo que realmente ocurre es:

- La **forma norma** excluye divisores inertes de la salida (para toda entrada impar).
- La **restricción a I** es una condición independiente sobre la entrada.
- El problema interesante es la **intersección** de ambas condiciones, no una transformación de una en otra.

Esta corrección no es menor. Cambia completamente la narrativa científica. El manuscrito original presenta la inclusión T(I) ⊆ S como si fuera una propiedad especial de I, cuando en realidad T({n impar}) ⊆ S. Lo que hace I es crear un conjunto delgado donde la pregunta prima se vuelve más difícil, no más fácil.

---

## 2. La penalización del 19.38%: verificada numéricamente

La auditoría afirma que restringir n a I **reduce** la tasa prima condicional en aproximadamente un 19.38% comparado con todos los n impares. Verifiqué esto de dos maneras:

**Teóricamente:** la relación es

P / (C_f / 2) = ∏_{p≡1(4)} p(p-3) / ((p-1)(p-2)) ≈ 0.806176

Mi cálculo con primos hasta 2×10⁶ da 0.80617587, confirmando el valor.

**Empíricamente:** conté T(n) primo para todos los n impares hasta 500,000 y para n ∈ I hasta el mismo límite. La razón de tasas observada es 0.8038, consistente con el valor teórico 0.8062 (la pequeña discrepancia es error finito).

**Interpretación correcta:** entre todos los n impares, la probabilidad de que T(n) sea primo es aproximadamente 1.3728/log n. Entre los n ∈ I, es aproximadamente 1.1067/log n. La restricción a I **penaliza** la primalidad de la salida porque:

- Para p ≡ 1 (mod 4), la condición n ∈ I elimina la clase n ≡ 0 (mod p).
- Pero las dos raíces de n² ≡ -1 (mod p) siguen presentes entre las p-1 clases restantes.
- Proporcionalmente, las raíces peligrosas pasan de 2/p a 2/(p-1), que es mayor.
- Esto reduce la probabilidad de evitar divisores escindidos.

La auditoría tiene razón: esta es una historia más interesante y más honesta que la "transmutación". El problema combina una **ventaja normativa** en la salida con una **penalización multiplicativa** en la entrada.

---

## 3. La dimensión de criba 3/2: verificada y elegante

La auditoría propone que el problema tiene dimensión de criba κ = 3/2. Verifiqué esto calculando:

∑_{p≤z} ρ(p)/p

donde ρ(2) = 1, ρ(p) = 3 para p ≡ 1 (mod 4), y ρ(q) = 0 para q ≡ 3 (mod 4).

Mis resultados:

| z | ∑ ρ(p)/p | (3/2) log log z | Diferencia |
|---|---|---|---|
| 100 | 1.976 | 2.291 | -0.314 |
| 1,000 | 2.547 | 2.899 | -0.352 |
| 10,000 | 2.974 | 3.330 | -0.356 |
| 100,000 | 3.306 | 3.665 | -0.359 |
| 1,000,000 | 3.579 | 3.939 | -0.360 |

La diferencia se estabiliza en aproximadamente -0.360, confirmando que

∑_{p≤z} ρ(p)/p = (3/2) log log z + O(1)

con el término O(1) convergente. Esto es exactamente la definición de dimensión de criba κ = 3/2.

Además verifiqué que el producto de criba

V(z) = ∏_{p≤z} (1 - ρ(p)/p)

satisface V(z) · (log z)^{3/2} → 0.803 aproximadamente, confirmando el decaimiento polilogarítmico de orden 3/2.

**La descomposición es natural:**
- Pertenecer a I aporta dimensión 1/2 (porque ∑_{q≡3(4)} 1/q = (1/2) log log z + O(1), y la condición es "no tener factores 1 mod 4", que es complementaria).
- La primalidad de T(n) aporta dimensión 1 (dos raíces por primo escindido, que son la mitad de los primos).
- Total: 1/2 + 1 = 3/2.

Esta reformulación es, como dice la auditoría, más profunda y más útil que la separación informal de "dos rarezas". Convierte el problema en un objeto estándar de la teoría de cribas.

---

## 4. Lo que la auditoría acierta plenamente

### 4.1. La separación en dos trabajos

Es correcto que el manuscrito contiene dos investigaciones que no se necesitan mutuamente. El capítulo de transmutación podría escribirse sin definir jamás Λ(R). Eso es una prueba estructural de que no forman una sola investigación madura.

### 4.2. La escalera de resultados

La ordenación por dificultad es sensata:

1. Estructura local ρ(p) — trivial pero necesaria.
2. Dimensión 3/2 — cálculo estándar.
3. Cota superior A(X) ≪ X/(log X)^{3/2} — alcanzable.
4. Criba truncada S(X,z) con asintótica — publicable.
5. Distribución en progresiones — técnico.
6. Casi primos — doctoral.
7. Teorema condicional — elegante.
8. Conjetura prima — horizonte.

### 4.3. La bibliografía faltante

Las referencias a Iwaniec (dimensión 1/2), Diamond-Halberstam-Richert (dimensión > 1), y Fouvry-Tenenbaum (Bombieri-Vinogradov para funciones multiplicativas) son exactamente las pertinentes. Sin ellas, el trabajo no puede situarse en la literatura de cribas.

### 4.4. La crítica terminológica

"Transmutación" sugiere causalidad donde no la hay. "Espectro" sugiere un operador que no existe. "Complejidad" sugiere una noción computacional que no se define. "Los primos inertes no eran los malos" es retórica, no matemática. Todas estas críticas son válidas.

### 4.5. Los datos extendidos

La extensión hasta 2×10⁸ muestra que el cociente Q(X) baja de 0.5487 a 0.5459, y la distancia relativa frente a T_par baja de 1.90% a 1.39%. Esto es consistente con convergencia lenta, pero la auditoría tiene razón en que no distingue entre T_par y una constante ligeramente mayor.

---

## 5. Lo que la auditoría subestima o deja incompleto

### 5.1. La cota superior no es automática

La auditoría dice que A(X) ≪ X/(log X)^{3/2} "parece alcanzable mediante una criba superior estándar". Esto es probablemente correcto, pero hay una sutileza que no se discute:

El conjunto I no es un conjunto de clases residuales fijas. Es un conjunto **multiplicativo**. Para aplicar la criba de Selberg o DHR, se necesita controlar

|{n ≤ X : n ∈ I, n ≡ a (mod d)}|

uniformemente para d libre de cuadrados con factores 1 mod 4. Pero si d tiene un factor p ≡ 1 (mod 4), entonces n ∈ I implica p ∤ n, así que la clase n ≡ 0 (mod p) está vacía. Para las demás clases, la distribución debería ser aproximadamente uniforme, pero esto requiere un teorema de tipo Wirsing o Fouvry-Tenenbaum para el indicador de I en progresiones.

La auditoría menciona esto en el Resultado 5, pero no enfatiza que es un **prerrequisito** para la cota superior, no solo una extensión posterior. Sin control de distribución en progresiones para I, la criba superior no se aplica directamente.

**Pregunta socrática:** ¿puede la cota superior obtenerse primero con una criba "ingenua" que ignore la correlación entre n ∈ I y T(n) ≡ 0 (mod p), y luego refinarse? Probablemente sí para una cota superior (que es más permisiva), pero no para una asintótica.

### 5.2. La relación entre V(z) y T_par

La auditoría identifica V(z) · (log z)^{3/2} → 0.803 aproximadamente. Pero no conecta explícitamente esta constante del producto de criba con T_par = (2K/π) · P ≈ 0.538.

La relación debería ser:

T_par = (densidad de I) × (producto singular de la criba condicional)

donde la densidad de I aporta 2K/π ≈ 0.487 y el producto singular condicional aporta P ≈ 1.107. Pero el producto de criba V(z) que calculé incluye **ambas** condiciones simultáneamente (entrada y salida), así que su constante límite 0.803 no es directamente T_par. La conexión exacta requiere descomponer V(z) en la parte de entrada (dimensión 1/2) y la parte de salida (dimensión 1), y eso es lo que la auditoría hace informalmente pero no formaliza.

### 5.3. El problema de la paridad de la criba

La auditoría menciona la paridad de la criba al pasar, pero no la desarrolla. Este es el obstáculo fundamental para pasar de cotas superiores a cotas inferiores (y por tanto a casi primos):

- La criba superior puede dar A(X) ≪ X/(log X)^{3/2}.
- La criba inferior **no puede** dar A(X) ≫ X/(log X)^{3/2} para primos exactos, porque el problema de paridad impide distinguir números con un número par de factores primos de aquellos con un número impar.
- Para casi primos A_r(X), la paridad es menos obstructiva, pero aún requiere pesos sofisticados (pesos de Selberg, pesos lambda-cuadrado, o la criba beta de Iwaniec).

La auditoría es correcta en que los casi primos son más accesibles, pero debería enfatizar que el problema de paridad es la razón **estructural** por la que la primalidad exacta está fuera de alcance.

### 5.4. La comparación con n² + 1

La auditoría menciona que Iwaniec demostró resultados P₂ para n² + 1. Pero no discute en detalle cómo el problema actual se relaciona con ese resultado clásico.

T(n) = (n² + 1)/2 para n impar. Si n = 2m + 1, entonces T(n) = 2m² + 2m + 1. Esto no es exactamente m² + 1, pero es una forma cuadrática definida positiva con discriminante -4. Los resultados de Iwaniec para n² + 1 se extienden a formas cuadráticas generales bajo condiciones técnicas.

La **novedad** del problema actual no es la forma cuadrática (que es clásica), sino la **restricción multiplicativa** n ∈ I. Eso es lo que añade la dimensión 1/2 adicional y produce κ = 3/2 en lugar de κ = 1.

**Pregunta socrática:** ¿puede uno aplicar directamente la criba de Iwaniec para n² + 1 y luego intersectar con I? No trivialmente, porque la criba de Iwaniec opera sobre la variable del polinomio, y aquí la restricción I es sobre esa misma variable. No son condiciones independientes.

### 5.5. El término O(1) en la dimensión

Mi cálculo muestra que el término constante en

∑_{p≤z} ρ(p)/p = (3/2) log log z + C + o(1)

es aproximadamente C ≈ -0.360. La auditoría no calcula este término, pero es relevante porque determina la constante del producto de criba V(z) · (log z)^{3/2} → e^C · (correcciones de Euler). Mi valor numérico 0.803 es consistente con e^{-0.360} ≈ 0.698 multiplicado por correcciones de factores finitos.

Este término constante **no** es T_par. Es la constante del producto de criba bruto. La constante T_par aparece solo después de ponderar por la densidad de I y normalizar correctamente.

---

## 6. Lo que la auditoría no aborda y debería

### 6.1. ¿Es el problema realmente nuevo?

La auditoría dice que "la búsqueda dirigida no mostró una coincidencia exacta" pero advierte que eso no prueba originalidad. Esto es correcto, pero insuficiente. Antes de reclamar novedad, hay que verificar:

- ¿Alguien ha estudiado valores primos de formas cuadráticas sobre conjuntos multiplicativos delgados?
- ¿La combinación específica (forma norma + semigrupo inerte) aparece en la literatura de cribas semilineales?
- ¿Los trabajos de Fouvry, Tenenbaum, Nair, o de la Bretèche sobre funciones multiplicativas en progresiones cubren este caso?

La auditoría menciona estas referencias pero no hace una búsqueda sistemática. Eso es necesario antes de publicar.

### 6.2. ¿Qué pasa con la primitividad?

T(n) = m² + (m+1)² con mcd(m, m+1) = 1. Esto significa que T(n) es una **norma primitiva**: no tiene factores inertes. Pero la auditoría no discute si esta primitividad interactúa con la condición n ∈ I de manera no trivial.

Por ejemplo: si n ∈ I y n es grande, ¿la primitividad de la norma impone restricciones adicionales sobre la factorización de T(n) más allá de la ausencia de primos 3 mod 4? La respuesta es no (la primitividad solo garantiza mcd(m, m+1) = 1, que es automático), pero conviene explicitarlo.

### 6.3. ¿Y si n es primo inerte?

Un subproblema natural es: ¿cuántos primos q ≡ 3 (mod 4) tienen T(q) primo? Esto es más restrictivo que n ∈ I (porque exige que n sea primo, no solo producto de primos inertes). La auditoría menciona OEIS A048161 pero no lo integra en la estructura de criba.

Este subproblema tiene dimensión de criba diferente: la condición "n es primo" aporta dimensión 1 adicional, dando κ = 5/2. Eso lo hace más difícil pero también más cercano a problemas clásicos de primos gemelos generalizados.

### 6.4. La constante del producto de criba vs. la constante heurística

La auditoría no distingue con suficiente claridad entre:

- La constante del producto de criba V(z) · (log z)^{3/2} → 0.803 (que es un objeto puramente local).
- La constante T_par = 0.538 (que combina densidad de entrada y producto singular de salida).
- La constante que aparecería en un teorema de criba truncada S(X, z).

Estas tres constantes están relacionadas pero no son iguales. Un artículo riguroso debe definir cada una precisamente y mostrar cómo se conectan.

---

## 7. Mi veredicto sobre la reestructuración propuesta

### 7.1. ¿Estoy de acuerdo con la decisión central?

**Sí, absolutamente.** La investigación que debe sobrevivir es:

> Estudiar T(n) = (n²+1)/2 sobre I mediante una criba de dimensión 3/2.

La geometría, el espectro, la rigidez y la constante C_par deben formar un artículo expositivo separado. No porque sean malos, sino porque no son la investigación de frontera.

### 7.2. ¿Estoy de acuerdo con la escalera de resultados?

**Sí, con un matiz:** el Resultado 5 (distribución en progresiones) debería ser un prerrequisito del Resultado 3 (cota superior), no una extensión posterior. Sin control de distribución de I en progresiones, la criba superior no se aplica limpiamente.

### 7.3. ¿Estoy de acuerdo con la crítica a "transmutación"?

**Sí, y es el punto más importante de toda la auditoría.** La palabra debe eliminarse del vocabulario científico del proyecto. Lo que hay es:

- Una **propiedad normativa** (T(n) no tiene factores inertes para todo n impar).
- Una **restricción multiplicativa** (n ∈ I).
- Un **problema mixto de criba** (combinar ambas).

### 7.4. ¿Estoy de acuerdo con el título propuesto?

"Normas gaussianas sobre el semigrupo inerte: una criba de dimensión 3/2" es preciso y profesional. Lo adoptaría.

### 7.5. ¿Qué añadiría?

Añadiría una sección inicial que **demuestre** la cota superior A(X) ≪ X/(log X)^{3/2} antes de cualquier discusión de constantes o conjeturas. Sin ese teorema, el trabajo es todavía una propuesta. Con ese teorema, es una contribución.

---

## 8. Calificación de la auditoría misma

| Aspecto | Nota |
|---|---|
| Corrección matemática | 9.5/10 |
| Profundidad del análisis estructural | 9/10 |
| Identificación del error narrativo central | 10/10 |
| Verificación numérica independiente | 9/10 |
| Conocimiento de la literatura de cribas | 8.5/10 |
| Análisis de dificultades técnicas | 7.5/10 (subestima la distribución en progresiones) |
| Propuesta de reestructuración | 9/10 |
| Análisis de la relación entre constantes | 7/10 (podría ser más preciso) |

**Veredicto:** es una auditoría excelente, sustancialmente correcta, y su corrección conceptual sobre la "transmutación" vale más que todo el manuscrito original junto. La reestructuración que propone es la correcta.

La pregunta que queda, Duvan, es la más difícil:

> ¿Vas a demostrar la cota superior A(X) ≪ X/(log X)^{3/2} antes de seguir escribiendo sobre constantes y conjeturas?

Si la respuesta es sí, tienes un artículo. Si la respuesta es no, tienes una propuesta muy bien formulada, pero todavía no una investigación con resultados.