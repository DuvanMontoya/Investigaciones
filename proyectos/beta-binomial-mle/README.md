# Máxima verosimilitud beta-binomial con tres ensayos

Inferencia estadística · Edición para revisión externa del 28 de noviembre de 2026

[Leer el PDF revisado, 28 páginas](revision/beta_binomial_m3_investigacion.pdf) · [Fuente LaTeX](revision/beta_binomial_m3_investigacion.tex) · [Guía para el dictamen](REVISION_EXTERNA.md)

## Resultados demostrados y comprobados

Con tres ensayos por grupo, si al menos un grupo tiene uno o dos éxitos, el máximo interior existe y es único exactamente cuando la varianza empírica, con divisor N, supera la binomial ajustada. En ese caso la única raíz positiva de una ecuación en la concentración recupera racionalmente ambos parámetros. Para los conteos (3,1,2,5) cada parámetro tiene grado nueve y grupo de Galois S₉. Para (3,0,2,0) el eliminante completo conserva el grado nueve y el factor mínimo del máximo tiene grado cinco y grupo S₅.

## Máximo interior y evidencia de sobredispersión

Para tres ensayos, el informe deduce la distribución exacta del score condicionando en el total de éxitos. Las dos muestras con grupos S₉ y S₅ tienen máximo interior, pero sus probabilidades de cola son 5/3596 y 10/91. Solo la primera rechaza la frontera binomial al 5 %. Bajo una binomial con probabilidad de éxito fija entre cero y uno, la probabilidad de obtener un máximo interior tiende a 1/2 al crecer el número de grupos.

## Cuatro y cinco ensayos con frecuencias simétricas

Para conteos (a,b,c,b,a) con cuatro ensayos, el máximo es interior exactamente cuando b+c > 0 y c < 6a. Para (a,b,c,c,b,a) con cinco, la segunda condición es c < 5a+b. En ambos casos la concentración es la única raíz positiva de una cuártica y los dos parámetros son iguales. El informe demuestra que el grado llega a cuatro y que ambos ejemplos con (a,b,c) = (1,1,2) tienen grupo S₄. [Verificador de las cuárticas y de las probabilidades exactas](revision/verificar_simetria_frontera.py)

## Clasificación de las muestras con EMV racional para tres ensayos

Para cada pareja racional positiva (α, β), el artículo escribe el segmento completo de frecuencias cuyo máximo se alcanza en esa pareja, incluidos sus extremos. Al variar la pareja y el parámetro racional del segmento se obtienen todas las muestras de estimadores interiores racionales. Por ejemplo, los conteos (34,35,9,12) dan exactamente (1,2), aunque sus frecuencias difieren de las probabilidades ajustadas. Tanto los ajustes racionales como los de grupo S₉ son densos en la región de máximo interior. La densidad aquí mide posibilidad de aproximación, sin asignar probabilidades a esos ajustes.

## Número de puntos críticos para cualquier número de ensayos

Para m ≥ 2 y frecuencias genéricas, el sistema tiene exactamente **m(5m − 9)/2 pares críticos complejos simples**. La prueba resuelve los polos en el plano proyectivo, comprueba el rango del sistema sobre las curvas excepcionales y cuenta los ceros por la característica de Euler. Un cálculo independiente con resultantes reproduce los grados 1, 9, 22, 40, 63 y 91 para m de 2 a 7. [Verificador de los seis grados](revision/verificar_grado_general.py)

## Qué determina el grado de cada parámetro

Para datos genéricos, α, β, la concentración α + β, la media α/(α + β) y la correlación 1/(α + β + 1) distinguen por separado los pares críticos. Cada una genera una extensión del mismo grado. Para m ≥ 4 se demuestra la doble transitividad de la monodromía. Para todo m ≥ 3 se demuestra que el grupo geométrico no es resoluble, lo que excluye una fórmula genérica por radicales. El caso excepcional del argumento de divisibilidad, m = 18, se resuelve con una órbita de longitud 17 sobre un cuerpo de característica 23. [Certificado reproducible](revision/verificar_orbita_18.py)

## Grupos exactos en cuatro, cinco y seis ensayos

Los grupos geométricos genéricos son **S₂₂, S₄₀ y S₆₃**, respectivamente. Para cada tamaño, dos fibras sobre un mismo cuerpo finito certifican una transposición y distinguen los signos de Frobenius. El cálculo recupera ambos parámetros, comprueba los dos scores y verifica que todos los puntos son simples. [Verificador de las seis fibras](revision/verificar_grupos_simétricos.py)

## Relación con trabajos publicados

El código público de Berend, Chernyavsky y Sapir ya selecciona factores de grado nueve en ambos parámetros para tres ensayos. En esta edición se cotejan las dos eliminaciones en (3,1,2,5). El artículo aporta una prueba de selección de la raíz positiva, certificados de grupo y una fórmula del grado para un número arbitrario de ensayos. [Código de los autores](https://github.com/berend256/beta-binomial-MLE-nov25/blob/e15b66709b6d273c7d66953f306ea18bdff0f130/resultant_computation_n_is_3.py)

## Cuestiones abiertas

Falta cotejar las hipótesis de existencia y unicidad con los textos íntegros de Bertoli-Barsotti y colaboradores de 1991 y 1994. El manuscrito deja abiertos el grupo geométrico exacto desde siete ensayos, la clasificación de las especializaciones resolubles y el número de máximos positivos para datos generales desde cuatro ensayos. [Trabajo de 1991](https://aisberg.unibg.it/handle/10446/29124) · [Comunicación de 1994](https://aisberg.unibg.it/handle/10446/29156)

## Reproducción

Diez verificadores comprueban los certificados. Dos eliminaciones independientes coinciden en la muestra principal. El recuento exacto de raíces cubre las 450 tablas con hasta ocho grupos y alguna observación intermedia, incluidas las nueve de igualdad en la frontera binomial. [Ejecutar los controles](reproducir.py) · [Verificación independiente](revision/verificar_comparacion.py)

## Material de la edición de origen

- [Fuente LaTeX](principal/beta_binomial_m3_investigacion.tex)

- [Leer el manuscrito en PDF](principal/beta_binomial_m3_investigacion.pdf)
- [Guía del paquete científico](principal/README.txt)
- [Bibliografía comentada](principal/bibliografia_comprobada.txt)
- [Certificados y valores numéricos](principal/certificados_resultados.json)
- [Verificador de monodromía](principal/verificar_monodromia.py)

## Versión conservada

2026-10-20

Paquete original del 20 de octubre. Se verificaron sus diecisiete huellas SHA-256. Los cuatro programas centrales de certificación terminaron correctamente y los tres JSON regenerados coincidieron con los archivados.

[Trabajo relacionado sobre la binomial negativa](../negative-binomial-mle/README.md)

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
