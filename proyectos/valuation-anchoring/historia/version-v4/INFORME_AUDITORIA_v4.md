# Informe de auditoría matemática, lógica y editorial — versión 4.0

## Dictamen

La versión 4.0 cierra rigurosamente la brecha de un factor `log X` en el segundo momento no centrado, bajo la aplicación del teorema publicado de Loughran–Matthiesen para funciones multiplicativas frobenianas evaluadas sobre sistemas de formas lineales.

No se afirma que la varianza centrada esté resuelta. El manuscrito distingue explícitamente:

1. energía aditiva de las normas de ideales;
2. segundo momento completo de `N_Delta^id(R)`;
3. segundo momento del modelo local;
4. momento mixto todavía abierto;
5. fórmula para casi todo `R`, condicionada a la cancelación centrada.

El dictamen no sustituye el arbitraje especializado y no certifica prioridad absoluta.

## 1. Correcciones esenciales al planteamiento recibido

### 1.1 La energía aditiva no es todo el segundo momento

El conteo original tiene la descomposición exacta

```text
N_Delta^id(R) = sum_{d in D_Delta, d|2R} q_Delta(2R/d).
```

Al elevar al cuadrado aparecen todos los pares de núcleos `(d,e)`. Por ello

```text
sum_R N_Delta^id(R)^2
```

no es esencialmente una sola energía `sum_n T_Delta(n)^2`; es una serie doble de correlaciones cruzadas. La versión 4.0 conserva todas esas interacciones.

### 1.2 Parseval y truncaciones

Para

```text
S(alpha;Y)=sum_{n<=Y} b_Delta(n)e(n alpha),
```

se tiene

```text
int |S|^4 = sum_{n<=2Y} r_{Delta,Y}(n)^2,
```

donde cada sumando de la convolución está truncado por `Y`. Esto no es idéntico, sin una corrección, a imponer solo `n<=Y`.

La condición `a congruent b mod 2` junto con `a+b=n` equivale a `n` par. La energía par sí tiene la misma escala y se demuestra separando clases de residuos módulo 2.

### 1.3 Arcos menores

Si solo se combina

```text
sup_minor |S| <= Y/log^(1/2+delta) Y
```

con

```text
int |S|^2 ~ Y/sqrt(log Y),
```

el cuarto momento menor queda acotado por

```text
Y^3/log^(3/2+2delta) Y.
```

Para que sea `o(Y^3/log^2 Y)` se necesita `delta>1/4`, no meramente `delta>0`.

La versión 4.0 evita esta ruta: aplica directamente un teorema de correlaciones de cuatro formas lineales.

### 1.4 Segundo momento no centrado frente a varianza

La identidad exacta es

```text
sum (N-mu)^2 = sum N^2 - 2 sum N mu + sum mu^2.
```

Conocer `sum N^2` no determina el término mixto. La versión 4.0 calcula el primer y tercer término en la escala principal e identifica el segundo como el obstáculo exacto.

### 1.5 Grupos de clases

La ortogonalidad de caracteres da

```text
a_1(n) = (1/h) sum_psi sum_{N(a)=n} psi([a]),
```

que cuenta ideales principales de norma `n` con multiplicidad. No es igual al indicador `1_{a_1(n)>0}`. Por ello la extensión a normas principales con `h(Delta)>1` no puede obtenerse por una linealización inmediata.

### 1.6 Uniformidad en el discriminante

El trabajo de Henriot y su erratum dan cotas de tipo Nair–Tenenbaum uniformes en el discriminante. No proporcionan automáticamente la asintótica uniforme propuesta. El manuscrito no afirma tal resultado.

## 2. Verificación del nuevo argumento

### 2.1 Función frobeniana

Para primos no ramificados,

```text
b_Delta(p)=1  si p es split,
b_Delta(p)=0  si p es inerte.
```

Por Chebotarev, su media frobeniana es `1/2`. Los valores en potencias primas están acotados.

### 2.2 Energía

La igualdad `a+b=c+d` se parametriza mediante las cuatro formas

```text
a, b, c, a+b-c
```

en tres variables. Son dos a dos no proporcionales. El exponente logarítmico es

```text
4(1/2-1)=-2.
```

El criterio de positividad del teorema externo se verifica con un punto entero donde las cuatro formas valen 1 y un punto interior donde todas sus partes lineales son positivas.

### 2.3 Correlaciones cruzadas

Para núcleos fijos `d,e`, con `l=lcm(d,e)` y `s=gcd(l,2)`, la condición `d,e|2R` se parametriza por

```text
R=(l/s)m.
```

Aparecen las formas

```text
a, alpha m-a, c, beta m-c,
```

también dos a dos no proporcionales. Esto determina cada coeficiente de la constante truncada `V_{Delta,D}`.

### 2.4 Cola

Cauchy–Schwarz ponderada y la energía aditiva dan

```text
limsup_X (log^2 X/X^3) sum_R (N-N_D)^2 <= C_Delta/D.
```

Esto permite pasar de cada truncamiento fijo al conteo completo.

### 2.5 Paso al límite

La desigualdad triangular en `ell^2` compara las normas normalizadas de `N` y `N_D`. Las constantes `V_{Delta,D}` son crecientes y acotadas, por lo que convergen a `V_Delta`, y la cola hace converger el segundo momento completo.

## 3. Auditoría computacional

Para `Delta=-4` se calcularon:

- energía aditiva por FFT y verificación directa inicial;
- `N_{-4}(R)` por núcleos y comprobación contra la definición;
- segundo momento hasta `X=30000`;
- momento centrado experimental;
- colas `L^2` para siete truncamientos.

Valores normalizados de `sum N^2`:

- `X=2000`: `0.30988259`
- `X=5000`: `0.29464139`
- `X=10000`: `0.28488238`
- `X=20000`: `0.27691006`
- `X=30000`: `0.27295823`

La cola normalizada para `D=100` es aproximadamente `1.3e-5` en `X=30000`.

Estos datos no prueban la asintótica; sirven para detectar errores de índices, paridad y factores.

## 4. Auditoría editorial y de PDF

- 40 páginas A4.
- Compilación con `latexmk` sin referencias o citas indefinidas.
- Sin cajas `overfull` o `underfull` en el log final.
- PDF no cifrado, texto seleccionable y 40 páginas detectadas.
- Renderizado completo a PNG e inspección visual de todas las páginas.
- Inspección ampliada de las páginas con energía, cola, segundo momento, experimento, frontera y bibliografía.
- Preflight estructural superado.

## 5. Riesgos y tareas antes de enviar

1. Revisión línea por línea por un especialista familiarizado con el teorema 1.9 de Loughran–Matthiesen.
2. Verificación de prioridad en MathSciNet y zbMATH.
3. Decidir si el resultado de segundo momento debe publicarse como artículo separado o como ampliación del primero.
4. Calcular numéricamente aproximaciones de `V_Delta` a partir de las constantes de correlación, no solo del momento finito.
5. Añadir afiliación, correo, ORCID y adaptar el estilo editorial.
6. Revisar la política de la revista sobre declaraciones de uso de IA.

## 6. Frontera exacta

El siguiente objetivo no es otro segundo momento no centrado. Es demostrar la asintótica del momento mixto

```text
sum_{R<=X} N_Delta(R) H_Delta^loc(R) R/log R
```

con la constante que haga desaparecer el término principal de la varianza. Ese resultado convertiría el corrector local en una ley para casi todo radio.
