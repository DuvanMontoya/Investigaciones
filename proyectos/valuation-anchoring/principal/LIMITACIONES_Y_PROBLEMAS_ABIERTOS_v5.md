# LIMITACIONES Y PROBLEMAS ABIERTOS — VERSIÓN 5

## 1. Varianza centrada

Para \(\Delta\in\mathscr H\), el modelo local es
\[
\mu_\Delta(R)=C_\Delta H_\Delta^{\mathrm{loc}}(R)\frac{R}{\log R}.
\]
La identidad
\[
\sum_{R\le X}(N_\Delta(R)-\mu_\Delta(R))^2
=\sum N_\Delta(R)^2-2\sum N_\Delta(R)\mu_\Delta(R)+\sum\mu_\Delta(R)^2
\]
muestra que falta una asintótica para
\[
\sum_{R\le X}N_\Delta(R)H_\Delta^{\mathrm{loc}}(R)\frac{R}{\log R}.
\]
El segundo momento no centrado y el segundo momento del modelo local no determinan esa correlación. Por ello no se afirma concentración alrededor de \(\mu_\Delta\), equivalencia puntual ni fórmula para densidad uno.

### Problema abierto 1

Probar, al menos para \(\Delta=-4\), el momento mixto con la constante que produzca la cancelación principal. El peso \(H_{-4}^{\mathrm{loc}}(R)\) es especialmente simple en el primo ramificado, pero sigue acoplando las valuaciones del parámetro que entra en las cuatro formas lineales.

## 2. Normas principales fuera de clase uno

Para una clase \(\mathcal C\), la ortogonalidad de caracteres expresa el número de ideales de norma \(n\) en la clase, pero
\[
a_1(n)=\#\{\mathfrak a:N\mathfrak a=n,[\mathfrak a]=1\}
\]
no tiene el mismo soporte que una combinación lineal simple de caracteres. La operación \(\mathbf1_{a_1(n)>0}\) es no lineal.

### Problema abierto 2

Desarrollar una teoría del soporte de normas principales para grupos de clases de orden 2, comenzando por \(\Delta=-15\) y \(-20\). Posibles rutas: momentos de \(a_1(n)\), criba de soporte, o una identidad estructural que controle multiplicidades.

## 3. Campos reales

El teorema de normas de ideales sigue siendo válido. Para elementos,
\[
N((\alpha))=|N(\alpha)|,
\]
y el signo de \(N(\alpha)\) depende de unidades y de la aritmética estrecha. El grupo de clases ordinario no basta para caracterizar normas positivas.

### Problema abierto 3

Formular el conteo correcto de normas positivas de elementos en campos reales usando el grupo estrecho, la firma de las unidades y posibles condiciones locales en el infinito. Solo después debe intentarse una ley global análoga.

## 4. Uniformidad en el discriminante

Todas las constantes y errores de la Versión 5 permiten dependencia en el discriminante fijo. Una región como \(|\Delta|\le(\log X)^A\) exigiría:

- Selberg–Delange uniforme en el conductor;
- control de \(L(1,\chi_\Delta)\);
- tratamiento de ceros excepcionales;
- cotas uniformes para productos ramificados y funciones de error;
- una versión suficientemente uniforme de las correlaciones lineales si \(\Delta\) entra en la función frobeniana.

Henriot y su erratum proporcionan herramientas de cota superior, no la asintótica necesaria.

## 5. Efectividad de \(V_\Delta\)

El teorema define
\[
V_\Delta=\lim_{D\to\infty}V_{\Delta,D}
\]
y controla la cola en la escala normalizada por \(O_\Delta(D^{-1})\). Sin embargo, el valor de la constante implícita y las constantes de correlación de LM no se convierten aquí en un procedimiento numérico certificado. “Explícita” significa “especificada por datos locales y una serie convergente”, no “evaluada con error efectivo”.

### Problema abierto 4

Extraer una fórmula efectiva, o una aproximación rigurosa con cotas de error, para \(V_{-4}\) y después para los demás discriminantes.

## 6. Prioridad bibliográfica

La búsqueda documentada no halló el paquete exacto de resultados, pero no prueba prioridad absoluta. Pueden existir formulaciones equivalentes no indexadas con la terminología de “formas cuadráticas”, “norm forms”, “support of representation functions” o “linear correlations”.

### Limitación editorial

Toda declaración de novedad debe mantener una de las fórmulas prudentes fijadas en el manuscrito. La prioridad debe ser revisada nuevamente al elegir revista, especialmente mediante MathSciNet y búsquedas de referencias/citaciones institucionales.

## 7. Alcance probabilístico

El segundo momento completo implica:

- una proporción positiva de radios en la escala \(R/\log R\);
- una cota superior para casi todo radio, salvo un factor \(\omega(R)\to\infty\).

No implica:

- que \(N_\Delta(R)/(H_\Delta^{\mathrm{loc}}(R)R/\log R)\) converja;
- una distribución límite de las fluctuaciones;
- una equivalencia puntual para densidad uno;
- una cota inferior para casi todo radio.

## 8. Alcance local

Las densidades de Haar describen la respuesta local de la familia. En clase uno, los lugares ramificados no son obstrucciones globales adicionales al criterio inerte; sus factores modifican el perfil local de \(R\). Un producto finito de densidades es una densidad producto legítima. Un producto infinito no sustituye el conteo global.

## 9. Alcance computacional

Los experimentos verifican identidades finitas y detectan factores erróneos. No prueban:

- límites de Haar;
- constantes asintóticas;
- positividad de una constante abstracta;
- intercambio de límites;
- prioridad bibliográfica.

Los rangos y complejidades están documentados en `README_REPRODUCIBILIDAD_v5.md`.

## 10. Programa inmediato recomendado

1. Momento mixto gaussiano.
2. Forma efectiva de \(V_{-4}\).
3. Varianza centrada en los nueve campos de clase uno.
4. Soporte de normas principales en grupos de clases de orden 2.
5. Formulación estrecha para campos reales.
6. Uniformidad en \(\Delta\), solo después de estabilizar los pasos anteriores.
