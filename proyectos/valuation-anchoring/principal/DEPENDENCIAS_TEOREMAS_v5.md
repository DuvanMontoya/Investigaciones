# DEPENDENCIAS DE TEOREMAS — VERSIÓN 5

## 1. Convenciones

- Una flecha `A -> B` significa que B usa A.
- `EXT` identifica una dependencia externa.
- Todos los asintóticos globales fijan \(\Delta\) antes de enviar \(X\) o \(Y\) al infinito.
- Las correlaciones cruzadas fijan \(d,e\), y por tanto \(\alpha,\beta\), antes del límite.

## 2. Grafo lógico principal

```text
Álgebra de ideales y descomposición de primos
  -> criterio de norma de ideal
  -> b_Delta multiplicativa
  -> núcleo inerte kappa_Delta

Grupos locales de normas + valuaciones p-ádicas
  -> densidades lambda_{p,Delta}^{(m)}
  -> h_{p,Delta}(m)
  -> H_Delta^loc(R)
  -> medias M_Delta y M_{Delta,2}

b_Delta + producto de Euler
  -> EXT Selberg–Delange exacto
  -> B_Delta(x) ~ K_Delta x/sqrt(log x)
  -> estratos de paridad
  -> convolución triangular
  -> primer momento A_Delta X^2/log X
  -> ley ponderada y equidistribución

b_Delta(p^k) completo
  -> frobenianidad y media 1/2
  -> EXT Loughran–Matthiesen, Theorem 1.9
  -> energía aditiva de r_Delta
  -> correlaciones cruzadas fijas

identidad por núcleos + r_Delta <-> q_Delta
  -> segundo momento truncado V_{Delta,D}
energía aditiva
  -> cola L2 O(D^{-1})
segundo momento truncado + cola L2
  -> V_Delta y segundo momento completo
primer momento + segundo momento completo
  -> Paley–Zygmund y Markov

segundo momento completo + M_{Delta,2}
  -X-> varianza centrada
      (falta el momento mixto N_Delta H_Delta^loc R/log R)
```

## 3. Tabla de dependencias internas

| Resultado v5 | Dependencias internas necesarias | Dependencias externas | Riesgo residual |
|---|---|---|---|
| Criterio de norma de elemento (imaginario) | Factorización única de ideales, principalidad | Neukirch/Cox, teoría estándar | No extiende a signo real |
| Criterio de norma de ideal | Descomposición split/inert/ramified | Neukirch | Ninguno para \(\Delta\) fijo |
| Densidad impar inerte | Capa crítica + raíces simples | Grupos locales de normas | Ninguno |
| Densidad en 2 inerte | Estratificación 2-ádica | Extensión no ramificada | Factores verificados modularmente |
| Densidades ramificadas | Grupos locales + unidades residuales | Serre, capítulos V/XIV | Solo campos de clase uno listados para H |
| Mertens local | Factores base + Mertens + \(L(1,\chi)\) | Teoría clásica de caracteres | \(\Delta\) fijo |
| Conteo \(B_\Delta(x)\) | Producto de Euler y rama de \(G\) | de la Bretèche–Tenenbaum, Th. 2.1 | No uniformidad en \(\Delta\) |
| Primer momento | Conteo de normas + paridad + núcleo + convolución | BGT, variación regular | Error no efectivo uniforme en \(\Delta\) |
| Ley ponderada | Medidas de normas + suma sobre núcleos | BGT/medidas | Se prueba tightness |
| Media de H | Factores de H + convolución de Möbius | Teorema elemental de valor medio | Ninguno |
| Ley normalizada | Primer momento + media de H | Ninguna adicional | Solo comparación de primeros momentos |
| Frobenianidad de b | Valores completos \(p^k\) | Def. 2.1 LM | Ninguno |
| Energía aditiva | Frobenianidad + cuatro formas + región | LM Th. 1.9 | Constante no reducida a producto único |
| Energía par | Energía por clases residuales primitivas | LM Th. 1.9 | Reparametrización explícita |
| Identidad por núcleos | Núcleo + cambio \((R,c)\leftrightarrow(u,v)\) | Ninguna | Ninguno |
| Correlación \((\alpha,\beta)\) | \(r\leftrightarrow q\), cuatro formas | LM Th. 1.9 | Solo \(\alpha,\beta\) fijos |
| Segundo momento truncado | Correlaciones fijas + divisibilidad \(d,e\mid2R\) | LM indirectamente | \(D\) fijo |
| Cola L2 | Cauchy–Schwarz ponderada + energía global de q | Energía ya probada | Constante depende de \(\Delta,\eta\) |
| Segundo momento completo | Truncado + cola + Minkowski | Ninguna nueva | Orden de límites secuencial |
| Segundo momento de H | Media de \(H^2\) + sumación parcial | Wintner elemental | Ninguno |
| Varianza centrada | Segundo momento N + segundo momento H + momento mixto | Falta nuevo teorema | Abierta |

## 4. Verificación atómica de Loughran–Matthiesen

| Hipótesis de Theorem 1.9 | Objeto | Verificación completa | Referencia exacta |
|---|---|---|---|
| Funciones multiplicativas no negativas | Cuatro copias de \(b_\Delta\) | Indicador \(0/1\), multiplicativo, \(b(1)=1\) | LM, Th. 1.9, pp. 4783–4784 |
| Frobenianidad | \(b_\Delta(p)\) | Clase identidad -> 1; clase no trivial -> 0; ramificados excepcionales finitos | LM, Def. 2.1, p. 4787 |
| Crecimiento moderado | \(b_\Delta(p^k)\) | Siempre \(0\) o \(1\); inerte vale 1 iff k par | LM, Defs. 2.6–2.7, p. 4790 |
| Media \(m(\rho)>0\) | \(1/2\) | Promedio de \(1,0\) en grupo de orden 2 | LM, Def. 2.1 |
| Formas afines enteras | Energía/correlaciones | Tras clases residuales, coeficientes y términos constantes enteros | LM, Th. 1.9 |
| Primitividad | Formas reparametrizadas | Se divide el contenido cuando procede; las clases admisibles evitan un divisor fijo común | LM, hipótesis de Th. 1.9 |
| Partes no constantes independientes dos a dos | \(a,b,c,a+b-c\) y \(a,\alpha m-a,c,\beta m-c\) | Ningún par es proporcional sobre \(\mathbf Q\) | LM, Th. 1.9 |
| Región convexa y acotada | Politopos en \(\mathbf R^3\) | Inecuaciones lineales; volumen positivo; frontera nula | LM, Th. 1.9 |
| Positividad de todas las formas | Interior de la región | Incorporada en las desigualdades definitorias | LM, Th. 1.9 |
| Criterio de positividad de la constante | Sistema concreto | Se verifican condiciones locales/globales requeridas; existe clase admisible con valores 1 | LM, Remark 1.11 y criterio del teorema |
| Uniformidad | No requerida | \(d,e,D\) se fijan antes del límite | Alcance explícito del manuscrito |

## 5. Orden de límites

1. Para cada \(D\) fijo, \(X\to\infty\) produce \(V_{\Delta,D}\).
2. La cola satisface una cota de `limsup` uniforme en el límite de \(X\): \(O_\Delta(D^{-1})\).
3. Solo entonces se hace \(D\to\infty\).
4. No se usa una asintótica de LM uniforme en \(d,e\).
5. En el primer momento se permite \(D=(\log X)^2\) porque la uniformidad procede de la convergencia unidimensional ya establecida y de una cola elemental, no de LM.

## 6. Dependencias abiertas

| Objetivo | Insumo faltante | Por qué no se sigue de lo probado |
|---|---|---|
| Varianza centrada | Asintótica del momento mixto | \(\sum N^2\) y \(\sum\mu^2\) no determinan \(\sum N\mu\) |
| Fórmula puntual para densidad uno | Varianza centrada \(o(X^3/\log^2X)\) | Markov sobre el segundo momento no centrado solo da una cota superior |
| Normas principales \(h>1\) | Control del soporte de ideales principales | Ortogonalidad cuenta multiplicidades, no existencia |
| Campos reales | Signos/unidades/grupo estrecho | La norma de un ideal principal es el valor absoluto de la norma del generador |
| Uniformidad en \(\Delta\) | Selberg–Delange uniforme y control de ceros | Las constantes actuales dependen de \(\Delta\) sin control uniforme |
