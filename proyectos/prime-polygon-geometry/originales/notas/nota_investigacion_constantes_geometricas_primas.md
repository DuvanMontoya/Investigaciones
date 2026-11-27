# Productos primos de áreas y geometría convexa

**Nota matemática exploratoria — 2 de noviembre de 2026**

**Estado:** Teorema 1 demostrado como corolario de Sas (1939); teorema 2 sustentado por aproximación convexa clásica y teorema de Mertens; los cálculos perturbativos de la constante crítica contienen una cuestión técnica de uniformidad que se declara expresamente pendiente. **No se afirma originalidad bibliográfica.**

## 1. Definiciones

Sea K un cuerpo convexo compacto del plano con interior no vacío y área A(K)>0. Sea A_n^*(K) el área máxima entre los polígonos convexos de a lo sumo n vértices inscritos en K. Definimos

a_n(K) = A_n^*(K)/A(K),  n≥3.

Para cualquier elipse E, una transformación afín da

b_n = a_n(E) = [n/(2π)] sin(2π/n).

Los productos geométricos se toman sobre los primos impares p≥3:

F(K) = ∏_{p≥3} a_p(K),

G = ∏_{p≥3} b_p.

## 2. Teorema 1: límites universales exactos

**Teorema.** Para todo K convexo plano con interior no vacío,

    G ≤ F(K) ≤ 1,

con igualdad por la izquierda **si y solo si K es una elipse**, e igualdad por la derecha **si y solo si K es un triángulo**.

La constante universal es

    G = ∏_{p≥3} [p/(2π)] sin(2π/p)
      = 0.2224293934847577776131732413543558147211…

**Demostración.** El teorema de Sas (1939) asegura b_n≤a_n(K)≤1 para todo n≥3; la igualdad a_n(K)=b_n para cualquiera de esos n caracteriza las elipses. Además, b_p=1−2π²/(3p²)+O(p⁻⁴), de modo que el producto G converge a un número estrictamente positivo. Por comparación de factores, también converge F(K) y G≤F(K)≤1. Si F(K)=G, todos los cocientes a_p(K)/b_p, que son ≥1, valen 1; en particular a_3(K)=b_3, y Sas implica que K es elipse. Si F(K)=1, a_3(K)=1 y un triángulo inscrito ocupa toda el área de K, por convexidad K es el mismo triángulo. Los recíprocos se obtienen sustituyendo directamente una elipse o un triángulo. □

Para cualquier paralelogramo Q, a_3(Q)=1/2 y a_p(Q)=1 para p≥5, así que F(Q)=1/2.

El índice normalizado R(K)=F(K)/G satisface 1≤R(K)≤1/G≈4.49580868937.

**Alcance de la novedad:** es una combinación inmediata del teorema clásico de Sas con un producto convergente sobre números primos. La forma del producto podría no estar publicada literalmente; eso no basta para sostener que constituye un descubrimiento sustantivamente original.

## 3. Teorema 2: transición crítica de los productos ponderados

Para K estrictamente convexo, C^∞, de curvatura estrictamente positiva, introducimos su longitud afín

    Ω(K)=∮_{∂K} κ(s)^(1/3) ds

y el número invariante bajo transformaciones afines

    d(K)=Ω(K)^3/[12 A(K)].

La aproximación poligonal óptima tiene, para curvas suficientemente suaves, la expansión

    a_n(K)=1−d(K)/n²+O(n⁻⁴).

Para β real y x≥3, sea

    Q_β(K,x)=∏_{3≤p≤x, p primo} a_p(K)^(p^β).

**Consecuencias de la expansión:**

- β<1: Q_β(K,x) converge a un producto estrictamente positivo.
- β=1: Q_1(K,x)∼C(K)/(log x)^{d(K)}, con C(K)>0.
- β>1: log Q_β(K,x)∼ −d(K) x^{β−1}/[(β−1)log x].

En particular,

    lim_{x→∞} −log Q_1(K,x)/log log x = d(K).

La desigualdad isoperimétrica afín da

    0<d(K)≤2π²/3,

con igualdad únicamente para elipses. **Así, la tasa de decadencia crítica sí caracteriza las elipses.** Esto reexpresa un invariante afín conocido; no se afirma un nuevo teorema fundamental de rigidez.

La constante de amplitud del caso crítico es

    C(K)=lim_{x→∞}(log x)^{d(K)}Q_1(K,x)
        =exp[−d(K)(B_1−1/2)+Σ_{p≥3}(p log a_p(K)+d(K)/p)],

con B_1=0.261497212847642783755… (Meissel–Mertens). El sumando es O(p⁻³), garantizando convergencia absoluta para curvas lisas positivas.

Para una elipse,

    C(E)=2.70076765939635965086899305345591640777…

## 4. Nueva dirección: una jerarquía de invariantes geométricos a partir de primos

El desarrollo de orden cuatro, recogido por la teoría de aproximación óptima y por el trabajo de Baracco–Bernardi–Nardi (2023), da

    a_n(K)=1−d(K)/n²+v(K)/n⁴+O(n⁻⁶),

    v(K)=[Ω(K)^4/(240 A(K))] ∫_{0}^{Ω(K)} k(s) ds,

con k(s) la curvatura afín. Definamos

    e(K)=d(K)²/2−v(K).

Por la serie del logaritmo,

    log a_n(K)=−d(K)/n²−e(K)/n⁴+O(n⁻⁶).

La primera renormalización con peso primo p recupera d(K). Ahora aparece una **segunda transición crítica**, al corregir el término principal y utilizar el peso p³:

    H_3(K,x)=∏_{3≤p≤x} [a_p(K) exp(d(K)/p²)]^(p³).

Entonces

    log H_3(K,x)=−e(K) Σ_{3≤p≤x}1/p+O(1),

lo que implica

    lim_{x→∞} −log H_3(K,x)/log log x = e(K).

En particular, **la primera tasa prima recupera la longitud afín normalizada y la segunda recupera una combinación con la integral de la curvatura afín**. En una elipse:

    d(E)=2π²/3,
    e(E)=4π⁴/45.

La constante de amplitud de este segundo nivel en una elipse es

    C_3(E)=lim_{x→∞}(log x)^{e(E)} H_3(E,x)
          ≈1.719607911923346002220406578887.

La serie de aproximación poligonal en potencias pares n⁻², n⁻⁴, n⁻⁶... sugiere sucesivos pesos críticos p¹, p³, p⁵... una vez restados los términos anteriores. Son exponentes impares, NO una secuencia exclusiva de exponentes primos. El rasgo aritmético distintivo consiste en la divergencia log log x de Σ_{p≤x}1/p frente a la divergencia log x de la suma sobre todos los enteros.

**Estado:** las dos primeras tasas son deducciones de coeficientes publicados. La posible originalidad de la organización en una jerarquía de productos primos está sin verificar. Para ampliar la jerarquía se requieren hipótesis de suavidad y desarrollos uniformes de orden superior.

## 5. Análisis perturbativo: la amplitud aparentemente NO es rígida

Sea K_{m,ε} el dominio limitado por la curva polar

    r(θ)=1+ε cos(mθ).

Para |ε| suficientemente pequeño es lisa, estrictamente convexa y no elíptica cuando m=3 o m=4.

El desarrollo geométrico es

    d(K_{m,ε})=(2π²/3)[1−((m²−1)(m²−4)/6)ε²+o(ε²)].

Para m=3, la optimización del triángulo regular da una contribución lineal a log C(K):

    log[C(K_{3,ε})/C(E)] = 6|ε|+o(|ε|).

Para m=4, en cada primo impar p, el cálculo variacional de segundo orden da

    log[a_p(K_{4,ε})/b_p]
      = ε²[4sin²(2π/p)+tan²(2π/p)]+o(ε²).

Si es válido intercambiar la expansión ε→0 con la serie absolutamente convergente que define C(K), el coeficiente de ε² es

    c_4 =20π²(B_1−1/2)
        +Σ_{p≥3}{p[4sin²(2π/p)+tan²(2π/p)]−20π²/p}
        ≈ −70.4714512…

**El signo negativo del coeficiente c_4 es demostrable mediante cotas elementales:**

- El término p=3 es 18−20π²/3≈−47.7974.
- El término p=5 es (75+25√5)/2−4π²≈+25.9724.
- La contribución de la constante de Mertens es ≈−47.0786.
- Para p≥7, x=2π/p<1 y tan²x≤x²+2x⁴, sin²x≤x², de modo que cada sumando restante es ≤32π⁴/p³. La suma de los términos p≥7 es ≤4π⁴/9≈43.2929.

Así, c_4<−25,61<0 sin depender de truncamientos numéricos.

**Cautela técnica:** las fórmulas de segundo orden para cada p y la cota del coeficiente infinito están verificadas, pero para elevar la conclusión sobre C(K_{4,ε}) a un teorema rigurosamente terminado falta explicitar una cota uniforme en p y ε para el resto de la expansión, que justifique derivar dos veces bajo la suma. Los resultados publicados de expansión poligonal de orden alto son el camino natural para cerrar ese paso.

### Cálculos numéricos ilustrativos (NO certificados)

Los polígonos maximizadores se calcularon por optimización no lineal de vértices para primos hasta 199 y cola estimada por la expansión de orden n⁻⁴. Las cifras son aproximaciones exploratorias:

| Figura | d(K) aprox. | C(K) aprox. |
|---|---:|---:|
| Elipse (círculo) | 6.579736267 | 2.700767659 |
| r=1+0.01 cos(3θ) | 6.575328194 | 2.8595 |
| r=1+0.01 cos(4θ) | 6.559803857 | 2.6815 |

Si se formaliza la uniformidad, estos signos opuestos y la continuidad permitirán demostrar que existen figuras no elípticas con C(K)=C(E). Por ejemplo, la interpolación radial r_t=1+0.01[t cos(3θ)+(1−t)cos(4θ)] tiene una raíz numérica en t≈0.09135, no certificada.

## 6. Prioridad de investigación

1. Demostrar la cota uniforme de segunda variación de los errores de aproximación óptima para la familia r=1+ε cos(mθ). Es el paso técnico necesario para certificar la no-rigidez de C.
2. Estudiar una desigualdad cuantitativa de estabilidad de F(K)/G respecto de la distancia afín a las elipses, procurando superar lo que ya proporcionan las desigualdades cuantitativas de Sas.
3. Comparar muestras parciales de áreas y robustez frente a ruido, buscando una garantía de reconstrucción que NO sea consecuencia inmediata de Sas o del teorema de Mertens.
4. Revisión exhaustiva en MathSciNet, zbMATH, arXiv y OEIS antes de afirmar prioridad, bautizar constantes o enviar un manuscrito.

## 7. Fuentes principales

- Ernst Sas, *Über eine Extremumeigenschaft der Ellipsen*, Compositio Mathematica 6 (1939), 468–470: https://www.numdam.org/item/CM_1939__6__468_0/
- D. E. McClure y R. A. Vitale, *Polygonal approximation of plane convex bodies*, Journal of Mathematical Analysis and Applications 51 (1975), 326–358: https://www.dam.brown.edu/people/dem/publications/1975McClureVitaleJMAA.pdf
- Luca Baracco, Olga Bernardi, Alessandra Nardi, *Higher order terms of Mather's β-function for symplectic and outer billiards* (2023): https://arxiv.org/abs/2311.01121
- E. Sas, también explicado en Böröczky–Figalli–Ramos, *Isoperimetric inequalities, Brunn–Minkowski theory...*, suplemento 6.D: https://www.renyi.hu/~carlos/Book_Brunn_Minkowski-2025-09-07.pdf
- Constante de Meissel–Mertens: https://mathworld.wolfram.com/MertensConstant.html
