# Áreas máximas de polígonos primos: teoremas de selección de Fourier, jerarquía afín y límites de reconstrucción

**Nota de investigación exploratoria · 2 de noviembre de 2026**

**Resumen.** Para una figura convexa plana K, se considera la proporción a_n(K) del área cubierta por el polígono inscrito de mayor área con n vértices. Se obtienen y demuestran tres afirmaciones específicas: (i) las proporciones para n primo impar poseen un núcleo infinito-dimensional de perturbaciones que son invisibles a primer orden alrededor del círculo, formado por armónicos de frecuencias 4, 8, 16, ...; (ii) no solo el producto primo F(K), sino ninguna colección *finita* de invariantes escalares continuos, puede reconstruir todas las curvas suaves estrictamente convexas, incluso módulo afinidades; y (iii) tres niveles renormalizados de productos sobre primos recuperan los coeficientes de orden n⁻², n⁻⁴ y n⁻⁶ de la aproximación poligonal. Una combinación algebraica de esos coeficientes equivale a la varianza de la curvatura afín y se anula exactamente en elipses.

**Advertencia de originalidad.** Los principales ingredientes son clásicos o publicados (Sas 1939, teorema de Mertens, Fourier, Borsuk–Ulam, Baracco–Bernardi–Nardi 2023). Los enunciados sobre muestreo exclusivamente primo y sus armónicos invisibles han sido deducidos aquí, pero una búsqueda web no constituye una certificación de prioridad bibliográfica. No se afirma haber resuelto un problema abierto ni descubierto una nueva constante comparable con pi o e.

## 1. Definiciones

Sea K⊂R² un cuerpo convexo compacto de área A(K)>0, y sea A_n^*(K) el máximo del área de un polígono convexo contenido en K con a lo sumo n vértices, n≥3. Se escribe:

    a_n(K)=A_n^*(K)/A(K).

Para el disco B (y cualquier elipse, por invariancia afín),

    b_n = n sin(2π/n)/(2π).

El teorema de Sas (1939) establece para todo n≥3 que a_n(K)≥b_n, con igualdad solamente cuando K es elipse. Además a_n(K)≤1. El producto sobre primos impares

    F(K) = ∏_{p≥3 primo} a_p(K)

converge uniformemente en la clase de cuerpos convexos: 0≤-log a_p(K)≤-log b_p=O(p⁻²). En particular F es continuo bajo convergencia de cuerpos convexos con interior no vacío. La cota universal publicada en la nota anterior es G=F(elipse)≤F(K)≤1, donde G≈0.22242939348475777761.

## 2. Teorema A: regla exacta de selección armónica para áreas máximas

**Enunciado.** Sea f una función real suave, 2π-periódica, y perturbemos el círculo unidad mediante la función de soporte

    h_ε(θ)=1+ε f(θ),

para ε suficientemente pequeño como para satisfacer h_ε+h''_ε>0. Denotemos por K_ε el cuerpo correspondiente. Sea \hat f_m=(2π)⁻¹∫₀^{2π}f(θ)e^{-imθ}dθ. Para cada n≥3, la derivada direccional por la derecha de la mayor proporción de área satisface

    D⁺ a_n(B)[f] = 2 b_n max_{φ∈[0,2π]}
                       Σ_{ℓ∈Z\{0}} \hat f_{ℓ n} e^{iℓ nφ}.          (A1)

La suma interior es real por simetría conjugada.

En particular, si f(θ)=cos(mθ), m≥1, entonces

    D⁺ a_n(B)[cos(mθ)] = 2 b_n,   si n|m,
                            = 0,       si n∤m.                (A2)

En (A2) para ε>0 pequeño se obtiene una variación de 2b_n ε+o(ε) cuando n|m; en caso contrario, o(ε) (y O(ε²) para n fijo bajo la no degeneración local de los polígonos regulares óptimos).

**Demostración.** El punto de la frontera de K_ε con normal exterior u(θ)=(cosθ,sinθ) es

    x_ε(θ)=h_ε(θ)u(θ)+h'_ε(θ)t(θ),  t(θ)=(-sinθ,cosθ).

En ε=0, los máximos son los polígonos regulares de fase φ, con ángulos θ_j=φ+2πj/n. La derivada de su área P respecto a ε, cuando se mantienen esos ángulos normales, es

    dA(P)/dε = (1/2)Σ_j det(δx_j,x_{j+1}-x_{j-1})
             = sin(2π/n) Σ_j f(φ+2πj/n),

porque δx_j=f(θ_j)u_j+f'(θ_j)t_j y x_{j+1}-x_{j-1}=2 sin(2π/n)t_j en el círculo. El área de K_ε tiene derivada ∫₀^{2π}f(θ)dθ=2π\hat f_0; al normalizar, su contribución cancela exactamente el modo constante de la suma. Como en ε=0 todas las fases φ son maximizantes, el teorema de diferenciación de máximos (argumento elemental de máximo sobre un compacto o teorema de Danskin) establece que la derivada direccional del máximo es el máximo de estas derivadas. El filtro de raíces de la unidad da

    Σ_{j=0}^{n-1}e^{i m(φ+2πj/n)} = n e^{imφ} 1_{n|m},

y de ahí (A1)–(A2). ∎

**Corolario A.1 (núcleo primo de primer orden).** Sean exclusivamente los n=p primos impares. Entonces las direcciones de perturbación con respuesta nula simultánea D⁺ a_p(B)[f]=0 para **todo** p impar son exactamente las funciones suaves cuyos coeficientes no constantes pueden estar solo en frecuencias

    |m|=1,2,4,8,16,32,... .

En particular cos(4θ), cos(8θ), sin(16θ), etc. son direcciones no afines invisibles a primer orden para todos los primos impares.

**Demostración.** Para cada primo impar p, la función de φ que aparece en (A1) tiene media cero. Su máximo es cero si y solo si es idénticamente cero, equivalente a \hat f_{ℓ p}=0 para todo ℓ≠0. Imponerlo simultáneamente a todos los primos impares obliga a anular los modos m con algún divisor primo impar. Los únicos m positivos no divisibles por primo impar son las potencias de 2. El modo 1 corresponde a traslaciones; el 2 a variaciones afines infinitesimales; los modos 4,8,... no son afinidades. ∎

**Corolario A.2 (reparación mínima con un solo índice compuesto).** Si al conjunto de tamaños primos impares añadimos el índice n=4, el núcleo común de las derivadas direccionales se reduce a los modos Fourier 0, 1 y 2, exactamente los modos de las transformaciones afines infinitesimales de la circunferencia. En efecto, para cada entero m≥3 ocurre una de dos cosas: tiene un divisor primo impar p, o es potencia de 2 y por tanto 4|m. Un solo índice compuesto, **4**, elimina así todas las cegueras no afines de primer orden. Es además necesario incluir el 4 (o alguna medición alternativa que detecte su frecuencia), ya que entre enteros n≥3 el único divisor de m=4 es el propio 4.

**Corolario A.3 (la importancia de los compuestos).** Si se permiten todos los tamaños n≥3, cada frecuencia m≥3 es visible a primer orden al elegir n=m. La falta de detección de 4,8,... es un defecto del conjunto de índices, no de toda aproximación poligonal.

**Interpretación crucial.** «Invisible a primer orden» NO quiere decir que a_p(K_ε)=b_p exactamente: pueden existir efectos de orden ε² o superior. El resultado no prueba que la sucesión completa (a_p) sea incapaz de reconstruir la forma; muestra una dificultad lineal genuina y una posible pérdida de estabilidad.

## 3. Teorema B: la constante F no determina la figura

**Enunciado.** Existen infinitas parejas de curvas C∞, estrictamente convexas y de curvatura positiva que no son afínmente equivalentes y tienen exactamente la misma constante F(K)>G.

**Demostración.** Para m=3,4 definamos K_m(t) por h_{m,t}(θ)=1+t cos(mθ), con 0<t<(m²−1)⁻¹. Son curvas suaves estrictamente convexas; K_m(0) es el disco. Por Sas, F(K_m(t))>G para cada t>0. Por continuidad, si elegimos t3*, t4*>0 suficientemente pequeños y cualquier c situado entre G y el menor de F(K_3(t3*)),F(K_4(t4*)), el teorema del valor intermedio garantiza t3,t4>0 tales que F(K_3(t3))=F(K_4(t4))=c.

Las dos figuras son de simetrías rotacionales de orden 3 y 4. Sus centroides son 0 y sus matrices de covarianza son escalares, por simetría. Una aplicación afín que enviara la primera figura a la segunda tendría que enviar centroides a centroides y satisfacer Σ₂=LΣ₁Lᵀ. Dado que Σ₁ y Σ₂ son escalares, L es una semejanza. Pero una semejanza no puede identificar las dos formas, cuyos soportes tienen un único armónico no constante de orden 3 y 4 respectivamente. No son afínmente equivalentes. ∎

**Generalización.** Para cualquier sucesión de pesos w_p≥0 no trivial con Σ_{p≥3} w_p/p²<∞, el producto F_w(K)=∏ a_p(K)^{w_p} es continuo (convergencia uniforme) y tampoco es inyectivo módulo afinidades. El argumento es idéntico. Esto cubre los productos de pesos p^β con β<1.

## 4. Teorema C: ninguna lista finita de invariantes escalares continuos reconstruye todas las curvas convexas suaves

Este argumento es más general que el teorema B, y evita un objetivo imposible.

**Enunciado.** Para cada entero k≥1, ninguna aplicación continua desde la clase de cuerpos convexos C∞ de curvatura positiva, considerados módulo afinidades, hasta R^k puede ser inyectiva si está definida por k invariantes escalares continuos.

**Demostración.** Fijamos un número α>0 pequeño y construimos una familia con k+1 parámetros:

    h_t(θ) = 1+α cos(4θ)+Σ_{j=1}^{k+1} t_j cos(4(j+1)θ),

con el vector t sobre una esfera S^k de radio suficientemente pequeño. Todas las figuras son suaves y estrictamente convexas. La simetría de 90° obliga a que sus centroides sean 0 y sus matrices de covarianza sean escalares. Cualquier afinidad entre dos de ellas sería una semejanza. El coeficiente constante del soporte, fijado en 1, obliga a que el factor de escala sea 1. El coeficiente α>0 del armónico 4 obliga a que cualquier rotación admisible sea múltiplo de 90° (con la posibilidad de reflexión); esas transformaciones conservan todos los cosenos de frecuencia 4(j+1), y por tanto dos parámetros distintos no pueden ser afínmente equivalentes.

Así, S^k se inyecta en la clase de figuras módulo afinidades. Si hubiera k invariantes continuos que distinguieran todas las figuras, al restringirlos a esta S^k obtendríamos una aplicación continua inyectiva S^k→R^k. El teorema de Borsuk–Ulam garantiza dos puntos antipodales distintos t,-t con la misma imagen en R^k, contradicción. ∎

**Alcance.** Es una aplicación de un resultado topológico conocido y no prueba que una *sucesión infinita* de invariantes no pueda determinar la figura.

## 5. Teorema D: tres niveles de productos primos recuperan tres coeficientes de geometría afín

Supongamos ahora que K es C∞, estrictamente convexa y de curvatura positiva. Sea λ la longitud afín de ∂K y k(s) su curvatura afín, con s∈[0,λ]. Escribamos

    I1=∫₀^λ k(s)ds,
    I2=∫₀^λ k(s)² ds,
    A=A(K).

La expansión publicada de la mejor aproximación poligonal inscrita (Baracco, Bernardi y Nardi, 2023) puede reescribirse como

    a_n(K) = 1−d/n²+v/n⁴−w/n⁶+o(n⁻⁶),                (D1)

con los coeficientes

    d=λ³/(12A),
    v=λ⁴ I1/(240A),
    w= λ⁵ I1²/(3600A)−λ⁶ I2/(5600A).               (D2)

Definamos los coeficientes logarítmicos

    c1=d,
    c2=d²/2−v,
    c3=d³/3−dv+w.

Entonces

    log a_n(K) = −c1/n²−c2/n⁴−c3/n⁶+o(n⁻⁶).    (D3)

Para j=1,2,3 definimos el producto renormalizado hasta x:

    Q_j(K,x)=∏_{3≤p≤x, primo}
                {a_p(K) exp[Σ_{r=1}^{j−1} c_r/p^{2r}]}^{p^{2j−1}}.

**Teorema.** Para j=1,2,3,

    c_j=−lim_{x→∞} log Q_j(K,x)/log log x.          (D4)

**Demostración.** Sustituimos (D3) en el logaritmo del producto. Cada sumando queda −c_j/p + O(p⁻³) para j=1,2 y −c3/p+o(1/p) para j=3. El teorema de Mertens dice Σ_{p≤x}1/p=log log x + B+o(1). El resto de las sumas es O(1) en los dos primeros niveles y o(log log x) en el tercero. Dividiendo por log log x queda (D4). ∎

En las elipses, por sin(2π/n)/(2π/n),

    c1=2π²/3≈6.579736267392905,
    c2=4π⁴/45≈8.658585869689,
    c3=64π⁶/2835≈21.703318655668.

**Advertencia:** la existencia de la *constante multiplicativa* finita para Q_3 requiere más control sobre el resto que solo o(n⁻⁶). La tasa (D4) sí se desprende de la expansión publicada. Los niveles no producen tres números universales nuevos: producen tres coeficientes que dependen de cada figura.

## 6. Teorema E: los tres niveles detectan exactamente la varianza de la curvatura afín

Definamos

    R(K) = [10/(21d)]v² − w.                         (E1)

Sustituyendo (D2) y simplificando, se obtiene la identidad

    R(K)=λ⁵/(5600A) [λ I2−I1²]
        =λ⁷/(5600A) Var_{s∼Unif[0,λ]}[k(s)]≥0.   (E2)

La desigualdad es exactamente Cauchy–Schwarz; la igualdad ocurre si y solo si k(s) es constante, lo que caracteriza las elipses entre curvas cerradas estrictamente convexas.

En función exclusiva de los tres niveles primos (D4),

    R(K)=−c1³/21+(11/21)c1 c2
          +(10/21)c2²/c1−c3.                       (E3)

Así, los tres límites de productos primos recuperan el número R(K), que mide exactamente la dispersión de la curvatura afín y vale cero si y solo si K es elipse.

**Importante sobre originalidad.** Baracco–Bernardi–Nardi ya dedujeron una caracterización elíptica equivalente mediante los coeficientes β5 y β7 y la desigualdad de Cauchy–Schwarz (Corolario 5.2 de su trabajo de 2023). La novedad potencial aquí, que requiere revisión bibliográfica, está en la regla de selección por índices primos y en formular esa información mediante los tres límites de productos sobre primos, NO en la desigualdad fundamental (E2).

## 7. Verificaciones numéricas de E2 y A2

Se incluye el programa `verificar_espectro_primo_geometrico.py`. Construye h=1+ε cos(mθ), comprueba las derivadas a primer orden mediante optimización de polígonos pequeños y calcula los coeficientes c_j mediante cuadratura periódica de curvatura afín.

Resultados representativos:

| Curva | c1 | c2 | c3 | R(K) |
|---|---:|---:|---:|---:|
| h=1 (círculo) | 6.579736267 | 8.658585870 | 21.703318656 | 0 |
| h=1+0.01 cos 3θ | 6.575341764 | 8.661665014 | 21.519919807 | 0.208722182 |
| h=1+0.01 cos 4θ | 6.559904352 | 8.767682723 | 17.634129196 | 4.630810085 |
| h=1+0.025 cos 4θ | 6.452568391 | 9.542662487 | −36.542766153 | 62.723267537 |

La fórmula E1 coincidió con E2 con discrepancia numérica menor que 10⁻¹³ en las figuras analizadas. Las primeras variaciones para las deformaciones m=4 y n=3,5 tendieron a 0 al reducir ε a la mitad, mientras que la variación n=4 tendió a 4/π≈1.273239545.

Como control adicional, para el círculo se utilizaron los valores exactos b_p con alta precisión y se recuperaron los tres coeficientes mediante diferencias renormalizadas en un solo índice primo grande:

| p | Estimación de c1 | Estimación de c2 | Estimación de c3 |
|---:|---:|---:|---:|
| 11 | 6.652814451 | 8.842460247 | 22.248799609 |
| 31 | 6.588769816 | 8.681239783 | 21.770410244 |
| 101 | 6.580585274 | 8.660714055 | 21.709620102 |
| 1009 | 6.579744772 | 8.658607188 | 21.703381776 |
| límite | 6.579736267 | 8.658585870 | 21.703318656 |

Las estimaciones del control son evaluaciones finitas de la expansión local, no del producto crítico completo; ilustran que los coeficientes también pueden obtenerse mediante sucesiones de primos crecientes.

**Los cálculos numéricos no certifican óptimos globales; las afirmaciones teóricas se sustentan en las demostraciones anteriores.**

## 8. Qué falta para reclamar una investigación original importante

1. **Revisión específica de prioridad:** buscar formulaciones previas de la regla exacta (A1) para los máximos de áreas de polígonos inscritos y el núcleo 2-ádico del muestreo impar primo. El filtro de raíces de la unidad es clásico; el enunciado geométrico concreto no ha sido certificado como inédito.
2. **Análisis de segundo orden:** determinar si los modos 4,8,16,... son recuperables establemente a partir de la sucesión (a_p) y con qué tasas frente al ruido. La invisibilidad lineal NO implica invisibilidad completa.
3. **Rigidez local para datos escasos:** preguntar si la sucesión infinita de áreas óptimas para p primo impar determina la figura cerca de una elipse bajo simetrías precisas. No confundir con la rigidez del espectro de áreas *completo*, que cuenta con un trabajo publicado en julio de 2026.
4. **Estabilidad y complejidad:** estimar la precisión mínima de áreas requerida para detectar frecuencias 2^r; determinar si incorporar un número pequeño de índices compuestos (4,8,...) restaura la estabilidad.

## 9. Literatura verificada

- Ernst Sas (1939), «Über eine Extremumeigenschaft der Ellipsen», *Compositio Mathematica* 6, 468–470, https://www.numdam.org/item/CM_1939__6__468_0/ . La desigualdad a_n(K)≥b_n.
- Luca Baracco, Olga Bernardi y Alessandra Nardi (2023), «Higher order terms of Mather's β-function for symplectic and outer billiards», https://arxiv.org/html/2311.01121v1 . Coeficientes hasta n⁻⁶, rigidez vía varianza de curvatura afín, Corolario 5.2.
- Luca Baracco, Olga Bernardi y Alessandra Nardi (publicado el 24 de julio de 2026), «Area spectral rigidity for axially symmetric symplectic billiard tables», *Journal of Modern Dynamics* 22, 469–488, https://www.aimsciences.org/article/doi/10.3934/jmd.2026012 . **No equivale** a rigidez bajo solo los datos máximos para primos impares.
- Peter Albers y Serge Tabachnikov (2024), «Monotone twist maps and Dowker-type theorems», *Pacific Journal of Mathematics* 330(1), https://doi.org/10.2140/pjm.2024.330.1 .
- Mertens, segunda fórmula sobre recíprocos primos, https://mathworld.wolfram.com/MertensSecondTheorem.html .
- Borsuk–Ulam: teorema topológico clásico; se usa únicamente como obstrucción dimensional.

### Conclusión

Quedan demostrados aquí un **filtro geométrico-aritmético exacto** (A1–A2), una **obstrucción de primer orden** ligada precisamente a potencias de 2 y su **reparación exacta con solo agregar el índice 4** (Corolarios A.1–A.2), una **imposibilidad de clasificación mediante finitos invariantes continuos** (Teorema C) y una **extracción de tres coeficientes de geometría afín mediante límites sobre primos** (D4–E3). Ninguno debe presentarse como aporte matemático prioritario hasta verificar la bibliografía especializada; el candidato a trabajo original más claro es investigar la reconstrucción y la estabilidad del espectro de áreas **restringido a los primos impares**.
