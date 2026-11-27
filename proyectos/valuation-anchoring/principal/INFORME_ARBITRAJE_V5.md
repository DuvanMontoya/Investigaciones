# INFORME DE ARBITRAJE HOSTIL Y AUDITORÍA MATEMÁTICA — VERSIÓN 5

## 1. Veredicto ejecutivo

**Veredicto sobre la Versión 4:** **no es correcta en su forma actual**. La mayor parte de su núcleo matemático es recuperable, pero la exposición de dos dependencias profundas era insuficiente para sostener el nivel de certeza anunciado: el teorema de Loughran–Matthiesen se había parafraseado omitiendo hipótesis materiales, y Selberg–Delange se había invocado sin identificar una formulación exacta. Además, la Versión 4 exageraba el grado de explicitud de la constante del segundo momento, trataba un cálculo por FFT como “exacto” y no separaba con suficiente nitidez el signo de las normas de elementos en campos reales.

**Veredicto sobre la reconstrucción Versión 5:** **publicable con revisiones especializadas**, no “lista para publicar” de manera automática. Después de reconstruir las pruebas, verificar las hipótesis externas una por una, reemplazar los cálculos flotantes por auditorías exactas y efectuar una lectura adversarial adicional, sobreviven como teoremas el primer momento, la ley ponderada, la energía aditiva y el segundo momento no centrado. La varianza centrada, el momento mixto, las normas principales fuera de clase uno, las normas positivas en campos reales y la uniformidad en el discriminante permanecen abiertos.

El registro atómico contiene **115 afirmaciones**: **72 A**, **29 B**, **5 C**, **6 D** y **3 E**. Las categorías significan:

| Categoría | Número | Interpretación operativa |
|---|---:|---|
| A | 72 | Demostrada completamente o estándar con dependencia verificada |
| B | 29 | Correcta tras precisar dominio, hipótesis o prueba |
| C | 5 | Plausible pero abierta; no se presenta como teorema |
| D | 6 | Falsa, injustificada o editorialmente excesiva; retirada/reemplazada |
| E | 3 | Prioridad bibliográfica no certificada |

### Respuesta ejecutiva a la pregunta central

El teorema

\[
\sum_{R\le X}N^{\mathrm{id}}_\Delta(R)^2
\sim V_\Delta\frac{X^3}{\log^2 X}
\]

**se conserva** para cada discriminante cuadrático fundamental fijo \(\Delta\ne1\). La conservación no descansa en la Versión 4 tal como estaba redactada, sino en una reconstrucción que verifica los diez puntos mínimos exigidos: aplicabilidad exacta de Loughran–Matthiesen; energía de cuatro formas; paso ordenado/no ordenado; identidad por núcleos; correlaciones para \(d,e\) fijos; fórmula de \(V_{\Delta,D}\); cola \(L^2\); orden de límites; finitud/positividad; paridad y escala.

La constante final es **una serie doble convergente de constantes de correlación definidas por el teorema externo**. No se la llama producto de Euler único ni se afirma disponer de un algoritmo efectivo certificado para evaluarla con error numérico explícito.

## 2. Resultados que sobreviven sin cambios sustantivos

Sobreviven, con el mismo contenido matemático esencial:

1. El criterio de norma de ideal: un entero positivo es norma de un ideal integral no nulo si y solo si todo primo inerte aparece con exponente par.
2. El criterio de normas de elementos en campos imaginarios mediante el grupo de clases y su reducción a la paridad inerte en los nueve campos imaginarios de número de clase uno.
3. La identidad de núcleo \(b_\Delta(uv)=1\iff\kappa_\Delta(u)=\kappa_\Delta(v)\).
4. Las densidades locales exactas en primos impares inertes, en el primo \(2\) inerte, en primos ramificados impares y en \(\mathbf Q_2(i)\), \(\mathbf Q_2(\sqrt{-2})\).
5. La forma del corrector local finito \(H_\Delta^{\mathrm{loc}}(R)\), la constante de Mertens local y el valor medio de ese corrector.
6. La descomposición exacta
   \[
   N^{\mathrm{id}}_\Delta(R)=
   \sum_{\substack{d\in\mathscr D_\Delta\\d\mid2R}}
   q_\Delta(2R/d).
   \]
7. La relación exacta entre representaciones ordenadas y no ordenadas:
   \[
   r_\Delta(n)=2q_\Delta(n)+\mathbf1_{2\mid n}b_\Delta(n/2).
   \]
8. La desigualdad \(A_\Delta^2\le V_\Delta\), una vez establecido el segundo momento completo.

Estos resultados fueron reprobados de forma independiente en los scripts de la Versión 5 y no dependen de evidencia numérica para su validez.

## 3. Resultados que sobreviven con correcciones

### 3.1 Normas de elementos y campos reales

La Versión 4 podía inducir a confundir
\[
N_{K/\mathbf Q}(\alpha),\qquad
N_{K/\mathbf Q}((\alpha))=|N_{K/\mathbf Q}(\alpha)|,
\qquad N_{K/\mathbf Q}(\mathfrak a).
\]
La Versión 5 restringe el criterio de clase ordinario para normas **positivas de elementos** al caso imaginario. Para campos reales se mantiene el teorema universal de normas de ideales, pero las normas positivas de elementos se dejan fuera del alcance: intervienen signos de unidades y, en una formulación ideal, el grupo estrecho.

### 3.2 Selberg–Delange

Se conserva
\[
B_\Delta(x)=K_\Delta\frac{x}{\sqrt{\log x}}
\left(1+O_\Delta\!\left(\frac1{\log x}\right)\right),
\]
pero se reemplaza la cita genérica por la formulación exacta de de la Bretèche–Tenenbaum, Théorème 2.1, p. 352. Se verifica no negatividad, media prima \(1/2\), control de las potencias primas, convergencia de la serie auxiliar, elección de ramas y el factor \(1/\Gamma(1/2)=1/\sqrt\pi\). No se afirma uniformidad en \(\Delta\).

### 3.3 Convolución triangular y primer momento

Se conserva
\[
\sum_{R\le X}N^{\mathrm{id}}_\Delta(R)
\sim A_\Delta\frac{X^2}{\log X}.
\]
La prueba fue reforzada en los dos extremos de la integral de Stieltjes. En particular, además del extremo \(u\to1\), se controla \(u\to0\); la diagonal es \(o(Y^2/\log Y)\); la condición de paridad se separa por estratos y la uniformidad en \(d\le(\log X)^2\) se obtiene de una función de error suprarregional, no de una uniformidad Selberg–Delange no probada.

### 3.4 Ley ponderada e independencia

Se conserva la convergencia vaga hacia \(2A_\Delta\,dr\,dc\) en \(0<c<r\), pero la independencia de \(R/X\) y \(c/R\) ya no se deduce solo de momentos. Se prueba para una clase determinante de funciones continuas y se añade una estimación de masa cerca de \(R/X=0\), evitando un escape de masa que la convergencia vaga por sí sola no excluye.

### 3.5 Teorema de Loughran–Matthiesen

Se conserva la aplicación, pero se sustituye el “teorema recordado” de la Versión 4 por una formulación fiel a Theorem 1.9 del artículo publicado, junto con Definitions 2.1, 2.6 y 2.7 y Lemma 2.4(3). Se verifican:

| Hipótesis externa | Objeto del artículo | Verificación |
|---|---|---|
| Multiplicativa, no negativa y no nula | \(b_\Delta\) | Indicador multiplicativo con \(b_\Delta(1)=1\) |
| Frobeniana | \(b_\Delta(p)\) | Depende de Frobenius en \(K/\mathbf Q\) fuera de los ramificados |
| Crecimiento en \(p^k\) | \(b_\Delta(p^k)\in\{{0,1}\}\) | Acotación uniforme; patrón completo: paridad inerte |
| Media frobeniana | \(m(b_\Delta)=1/2\) | Promedio sobre \(\operatorname{Gal}(K/\mathbf Q)\) |
| Formas afines primitivas y partes no constantes independientes | Cuatro formas de energía/correlación | Coeficientes primitivos tras parametrizar clases; ningún par proporcional |
| Región convexa acotada | Politopos de dimensión 3 | Se escriben explícitamente y todas las formas son positivas en el interior |
| Parámetros auxiliares fijos | \(\alpha,\beta\) | Se aplica para cada par fijo; no se usa uniformidad en ellos |
| Positividad de la constante | Sistema concreto | Se verifican las condiciones globales/locales del propio teorema; no se usa el falso principio “sin obstrucción local implica siempre positividad” |

### 3.6 Cola \(L^2\)

El punto crítico sí produce la potencia anunciada. Para \(0<\eta<1\), Cauchy–Schwarz ponderada da un factor inicial \(D^{-\eta}\), pero la suma restante en el rango \(d\le X^{1/2}\) aporta
\[
\sum_{d>D}d^{-2+\eta}\asymp D^{-1+\eta},
\]
y el producto es \(D^{-1}\). En el rango \(d>X^{1/2}\), la contribución normalizada tiende a cero para \(D\) fijo. Por tanto,
\[
\limsup_{X\to\infty}\frac{\log^2X}{X^3}
\sum_{R\le X}T_{\Delta,D}(R)^2
\ll_\Delta D^{-1}.
\]
No se intercambian límites simultáneamente: primero \(X\to\infty\), luego \(D\to\infty\).

### 3.7 Segundo momento del modelo local

Se conserva
\[
\sum_{R\le X}\mu_\Delta(R)^2
\sim \frac{C_\Delta^2M_{\Delta,2}}3
\frac{X^3}{\log^2X},
\]
con los factores locales ahora escritos y verificados. Para referencia:

| Lugar | Factor de \(M_{\Delta,2}\) |
|---|---|
| \(p\ge3\) inerte | \(\dfrac{p^4-p^3+4p^2-p+1}{p^4-p^3-p+1}\) |
| \(p\ge3\) ramificado | \(\dfrac{p^2}{p^2+p+1}\) |
| \(2\) inerte | \(39/28\) |
| \(\Delta=-4\), \(p=2\) | \(4/7\) |
| \(\Delta=-8\), \(p=2\) | \(8/7\) |

La constante \(1/3\) proviene de la suma ponderada por \(R^2/\log^2R\), no de una heurística.

## 4. Resultados retirados o degradados

Se retiraron o reemplazaron las siguientes afirmaciones:

| ID | Afirmación de la v4 | Decisión v5 |
|---|---|---|
| R01 | “La constante de LM es positiva siempre que no exista obstrucción local” | Retirada: el teorema contempla obstrucciones globales; la positividad se verifica para cada sistema concreto |
| R02 | “\(V_\Delta\) es explícita y computable” sin matiz | Sustituida por una descripción exacta de su nivel de explicitud, sin error efectivo certificado |
| R03 | Extensión automática a normas de elementos en campos reales | Retirada; solo normas de ideales son universales |
| R04 | FFT presentada como aritmética exacta | Reemplazada por NTT exacta y verificaciones directas |
| R05 | Cita genérica de Selberg–Delange | Reemplazada por teorema, página e hipótesis exactas |
| R06 | Paráfrasis incompleta de LM | Reemplazada por enunciado y tabla de aplicación exactos |

La varianza centrada y la ley puntual para casi todo \(R\) no se retiran porque la Versión 4 ya las declaraba abiertas; se mantienen explícitamente como conjetura y consecuencia condicional.

## 5. Lagunas críticas

No subsiste una laguna interna identificada en la prueba del segundo momento no centrado. Sí subsisten dependencias y límites que impiden un veredicto editorial incondicional:

1. **Dependencia profunda externa.** El resultado usa Theorem 1.9 de Loughran–Matthiesen. La auditoría verifica sus hipótesis, pero un árbitro especialista debe revisar de nuevo la compatibilidad exacta de normalizaciones y de clases residuales.
2. **No efectividad de \(V_\Delta\).** La serie es convergente, pero la constante implícita de la cola y las constantes de correlación no se convierten aquí en un algoritmo certificado de precisión arbitraria.
3. **Prioridad.** La búsqueda bibliográfica documentada no certifica prioridad absoluta.
4. **Varianza centrada.** Falta el momento mixto con \(H_\Delta^{\mathrm{loc}}\).
5. **Campos reales y principalidad.** No hay teorema para el soporte de normas positivas de elementos en campos reales ni para normas principales con \(h(\Delta)>1\).
6. **Uniformidad.** Todos los asintóticos fijan \(\Delta\) antes de hacer \(X\to\infty\).

## 6. Auditoría del segundo momento

### 6.1 Energía aditiva

Al expandir \(\sum_{n\le Y}r_\Delta(n)^2\), se cuentan cuádruplas positivas
\[
a+b=c+d\le Y.
\]
Eliminando \(d\), quedan tres variables libres y cuatro formas
\[
a,\quad b,\quad c,\quad a+b-c
\]
en el politopo
\[
\{(x,y,z):x,y,z>0,\ z<x+y,\ x+y\le1\}.
\]
La dimensión es tres; todas las formas son positivas en el interior; las partes no constantes son dos a dos independientes; la frontera tiene volumen nulo. El exponente logarítmico es
\[
4\left(\frac12-1\right)=-2,
\]
de modo que la escala correcta es \(Y^3/\log^2Y\).

### 6.2 Paso de \(r_\Delta\) a \(q_\Delta\)

La diagonal es exactamente \(\mathbf1_{2\mid n}b_\Delta(n/2)\). Al correlacionar \(q_\Delta(\alpha m)q_\Delta(\beta m)\), los términos cruzados están dominados por sumas de \(r_\Delta(\alpha m)\) o \(r_\Delta(\beta m)\), que son \(O_{\alpha,\beta}(M^2)\); esto es
\[
o(M^3/\log^2M).
\]
No se oculta una pérdida uniforme en \(\alpha,\beta\), porque estos se fijan antes de \(M\to\infty\).

### 6.3 Correlaciones cruzadas

Para \(d,e\in\mathscr D_\Delta\),
\[
\ell=[d,e],\quad s=(\ell,2),\quad
R=\frac\ell s m,\quad
\alpha=\frac{2\ell}{sd},\quad
\beta=\frac{2\ell}{se}.
\]
Como \(d,e\mid\ell\) y \(s\mid2\), \(\alpha,\beta\in\mathbf Z_{>0}\). La equivalencia \(d,e\mid2R\iff R=(\ell/s)m\) se verificó algebraicamente y por enumeración en los casos \(d=e\), \(d\mid e\), \((d,e)=1\), y con \(2\) inerte. El factor de escala es \((s/\ell)^3\), correspondiente al rango \(m\le sX/\ell\).

### 6.4 Truncamiento y límite

Para \(D\) fijo,
\[
\sum_{R\le X}N_{\Delta,D}(R)^2
\sim V_{\Delta,D}\frac{X^3}{\log^2X}.
\]
Los sumandos son no negativos, de modo que \(V_{\Delta,D}\) es no decreciente. La desigualdad triangular en \(\ell^2\) y la cola \(O(D^{-1})\) dan
\[
\left|\sqrt{\mathcal M_X}-\sqrt{\mathcal M_{D,X}}\right|
\ll_\Delta D^{-1/2}+o_D(1).
\]
Esto prueba la existencia del límite completo. La positividad estricta se obtiene de Cauchy–Schwarz y del primer momento, no de una afirmación genérica sobre productos locales.

## 7. Auditoría de las constantes

Se verificaron simbólicamente 21 identidades. Los puntos de mayor riesgo fueron:

- \(K_\Delta=G_\Delta(1)/\sqrt\pi\);
- el factor de paridad \(\eta_\Delta=1/2\) o \(7/10\);
- la contribución par cuando \(2\) es inerte: \(5/8+1/4=7/8\), seguida de la normalización por \(1+2^{-2}=5/4\);
- los factores ramificados en \(C_\Delta\);
- \(\tau_{2,\Delta}\) en los cuatro comportamientos del primo \(2\);
- la constante \(1/3\) del segundo momento del modelo local;
- el factor \(1/4\) al pasar de correlaciones de \(r_\Delta\) a las de \(q_\Delta\);
- el factor \((s/\ell)^3\) de las correlaciones cruzadas.

Las nueve constantes elementales \(C_\Delta\) de clase uno sobreviven y se vuelven a derivar en la Versión 5. Los valores decimales son únicamente comprobaciones de esas expresiones exactas.

## 8. Auditoría bibliográfica y de novedad

### 8.1 Dependencias utilizadas

- **Loughran–Matthiesen (JEMS 2024):** Theorem 1.9, pp. 4783–4784; Definitions 2.1, 2.6 y 2.7, pp. 4787 y 4790; Lemma 2.4(3), p. 4789; Remark 1.11, p. 4784.
- **de la Bretèche–Tenenbaum (Acta Arith. 2021):** Théorème 2.1, p. 352.
- **Henriot (2012) y erratum (2014):** se citan juntos; no se extrae de ellos una asintótica uniforme.
- **Matthiesen (2012):** se registra el fortalecimiento/corrección posterior de 2015; el presente segundo momento no depende del teorema corregido de 2012.

No se encontró una errata editorial publicada para Loughran–Matthiesen. La fórmula mostrada en su Lemma 2.8 plantea una posible cuestión de normalización respecto del factor gamma; por prudencia, la constante de Selberg–Delange del manuscrito se deriva exclusivamente de de la Bretèche–Tenenbaum y no de ese lema.

### 8.2 Novedad

La formulación aceptable es:

- primer momento y ley ponderada: **aparentemente nuevos como especialización explícita de la familia**;
- energía y segundo momento: **consecuencia de un teorema general, no identificada previamente en esta familia**;
- cálculos locales: **estándares en sus ingredientes y aparentemente nuevos en el ensamblaje dependiente de \(v_p(R)\)**;
- prioridad absoluta: **no determinada**.

Las búsquedas negativas en bases e índices no prueban inexistencia de antecedentes.

## 9. Auditoría computacional

La auditoría de la Versión 5 es independiente del código suministrado con la Versión 4.

| Programa | Propósito | Método exacto | Rango | Resultado | Limitación |
|---|---|---|---|---|---|
| `auditoria_local_exacta_v5.py` | Densidades \(p\)-ádicas | Enumeración modular exacta | 176 filas; varios \(p,k,m\) y unidades | Máximo error en nivel más fino: \(9.765625\times10^{-4}\), compatible con truncación modular | Verifica cocientes finitos, no demuestra límites de Haar |
| `auditoria_global_exacta_v5.py` | Núcleos, primer momento, \(r\leftrightarrow q\), medias de \(H\) | Tamices enteros y NTT | 15 discriminantes; \(X\le5000\) en tablas principales | Cero discrepancias en identidades exactas; las razones asintóticas se acercan lentamente a 1 | Rango finito |
| `auditoria_segundo_momento_v5.py` | Energía, segundo momento y colas para \(\Delta=-4\) | NTT módulo 998244353, con cota de no envoltura | \(X\le30000\) | Reproduce la escala y muestra cola pequeña para \(D=100\) | No calcula \(V_{-4}\) con error certificado |
| `auditoria_cambios_variables_v5.py` | Bijección triangular y parámetros \(d,e\) | Enumeración entera | 12 familias de pruebas | Cero discrepancias | Rango finito |
| `auditoria_constantes_simbolica_v5.py` | Constantes y factores | Álgebra exacta de SymPy | 21 identidades | 21 verificadas | No sustituye la derivación teórica |

No se usan semillas aleatorias. La NTT elimina el riesgo de redondear una FFT de punto flotante. Cada salida y cada programa quedan cubiertos por SHA-256 en el paquete.

## 10. Recomendación editorial realista

### Tipo de revista

El trabajo es adecuado para una revista especializada en teoría analítica/algebraica de números de nivel medio-alto, siempre que el arbitraje incluya al menos una persona familiarizada con correlaciones de funciones multiplicativas frobenianas. El resultado no debe presentarse como una nueva teoría general: su interés reside en una familia concreta, en la combinación local-global y en la extracción de un segundo momento a partir de un teorema general profundo.

### Nivel del resultado

El primer momento y la ley ponderada son autosuficientes una vez aceptado Selberg–Delange. El segundo momento es sustantivo, pero depende de Loughran–Matthiesen. Editorialmente puede mantenerse en el mismo artículo si se conserva la tabla de hipótesis y la separación estricta entre el teorema general y la especialización; otra opción razonable es dividir el manuscrito en una parte local/primer momento y una segunda parte dedicada a energía y segundo momento.

### Trabajo todavía necesario antes de un envío real

1. Revisión externa independiente de la aplicación de Theorem 1.9.
2. Verificación de prioridad en bases de acceso institucional —en particular MathSciNet y búsquedas de citación completa— por una persona con acceso directo.
3. Decisión editorial sobre longitud y posible separación del segundo momento.
4. Añadir afiliación, correo, ORCID, declaraciones de datos y política de IA conforme a la revista elegida.
5. Idealmente, derivar una forma más efectiva o numéricamente evaluable de \(V_\Delta\), aunque esto no es necesario para la validez del teorema.

## Apéndice: resumen del registro de afirmaciones

El archivo `CLAIM_LEDGER_v5.csv` es la fuente exhaustiva. Las entradas que no quedaron en A son:

| ID | Afirmación | Categoría | Corrección/decisión |
|---|---|---:|---|
| D04 | Norma de elemento | B | Se restringe el criterio positivo a Δ<0. |
| D08 | Conteo N^el_Δ(R) | B | Se define solo para Δ<0. |
| D09 | Álgebra local K_p | B | Se define como álgebra étale. |
| D10 | Densidad λ_{p,Δ}^{(m)} | B | Se define primero λ^{(m)}(R) y luego se demuestra independencia de la unidad. |
| D14 | Núcleo inerte κ_Δ(n) | B | Se declara κ:N→N y κ(1)=1. |
| D17 | Constante K_Δ | B | Se fija rama holomorfa positiva y 1/√π. |
| D31 | V_Δ | B | Se define como límite monótono y se cuantifica en raíz con D^{-1/2}. |
| A01 | Proposición: criterio con grupo de clases | B | Hipótesis Δ<0 incorporada y prueba ideal→elemento positiva. |
| A04 | Advertencia: campos reales y signo | B | Se retira toda inferencia de normas positivas de elementos reales. |
| L01 | Proposición: grupos locales de normas | B | Se añade prueba directa por unidades, Hensel y formas de norma. |
| L16 | Teorema: Mertens local | B | Constante renombrada y derivación primo a primo. |
| G02 | Factorización ζ^{1/2}G | B | Se elige disco sin ceros y raíz positiva en 1. |
| G03 | Teorema: conteo de normas de ideal | B | Se verifican no negatividad, suma prima, potencias y Γ(1/2) una por una. |
| G05 | Lema: convolución triangular | B | Se controlan ambos extremos δ y ε con regular variation. |
| G07 | Proposición: reducción triangular | B | Se incluye R=(u+v)/2,c=(v-u)/2 y extremos. |
| G10 | Teorema: primer momento universal | B | Se define error sup_{Y≥T} y cola O(X²/D). |
| W02 | Teorema: equidistribución macroscópica | B | Se usa sup de error para Y≥X/D y soporte compacto. |
| W04 | Corolario: independencia de R/X y c/R | B | Se demuestra tightness con primer momento y franjas de frontera. |
| S01 | Teorema externo LM 1.9 | B | Se reproduce formulación exacta y tabla de hipótesis. |
| S02 | Lema: frobenianidad completa de b_Δ | B | Se verifica toda sucesión p^k y crecimiento n^ε. |
| S03 | Teorema: energía aditiva | B | Se eliminan d, se exhiben cuatro vectores, región y dos puntos de positividad. |
| S04 | Forma de 𝔈_Δ | B | Lenguaje degradado a descripción estructural. |
| S05 | Corolario: energía con paridad | B | Se escriben cuatro cosets, formas afines y criterio de positividad. |
| S09 | Lema: correlación cruzada fija | B | Se declara “fijos”, se reescala por constante y se controla diagonal O(M²). |
| S11 | Lema: cola L² | B | Se fija 0<η<1; D^{-η}Σ_{d>D}d^{-2+η}=O(D^{-1}); se separa d≤X^{1/2} y d>X^{1/2}. |
| S12 | Teorema: segundo momento completo | B | Se usa desigualdad triangular en ℓ², límites en orden y Cauchy–Schwarz. |
| S15 | Corolario Markov casi-todo | B | Se permite sustituir por minorante monótona divergente. |
| S16 | Proposición: segundo momento del modelo local | B | Se calculan cinco factores y se aplica sumación parcial. |
| O01 | Momento mixto | C | Se declara explícitamente abierto. |
| O02 | Conjetura de varianza centrada | C | Se mantiene como conjetura, no teorema. |
| O03 | Consecuencia condicional de densidad uno | B | Se excluyen valuaciones ramificadas grandes y luego L→∞. |
| O04 | Normas principales h(Δ)>1 | C | Se retira linealización por caracteres. |
| O05 | Uniformidad en Δ | C | Alcance fijo-Δ repetido. |
| O06 | Normas positivas en campos reales | C | Se separa de normas de ideales. |
| R01 | Positividad por ausencia de obstrucción local | D | Se reemplaza por criterio iff de Theorem 1.9 y puntos explícitos. |
| R02 | “V_Δ explícita y computable” sin matiz | D | Se usa “descripción estructural”; no producto de Euler único. |
| R03 | Extensión automática a elementos reales | D | Retirada en todo el texto. |
| R04 | FFT como aritmética exacta | D | V5 usa NTT exacta y cota de coeficientes. |
| R05 | Paráfrasis genérica de Selberg–Delange | D | Sustituida por teorema, página y comprobación. |
| R06 | Paráfrasis incompleta de LM | D | Sustituido por formulación exacta. |
| N01 | Novedad del paquete completo | E | Lenguaje cauteloso integrado. |
| N02 | Novedad del segundo momento | E | Se evita “primero” o “prioridad absoluta”. |
| N03 | Antecedentes locales | E | Se distingue estándar/aparentemente nuevo. |
