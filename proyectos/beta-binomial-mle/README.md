# Máxima verosimilitud beta-binomial con tres ensayos

Inferencia estadística · Manuscrito

Con tres ensayos por observación, el informe reduce el problema de máxima verosimilitud a un polinomio de grado nueve. Examina la existencia de soluciones y las obstrucciones de Galois a una fórmula por radicales.

## Resultados demostrados y comprobados

Para tres ensayos, la clasificación interior requiere h > 0 y Δ > 0. La prueba cubre también las fronteras. Para los conteos (3, 1, 2, 5), la concentración y ambos parámetros generan un cuerpo de grado nueve con clausura normal de grupo S₉. Para (3, 0, 2, 0), la revisión prueba grado cinco y grupo S₅ para los tres estimadores. El grado cae aunque persiste la obstrucción por radicales.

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

## Cuestiones abiertas

La prioridad bibliográfica y la clasificación de las especializaciones resolubles siguen abiertas. Para siete o más ensayos sigue abierta la identificación exacta del grupo genérico. Las especializaciones pueden disminuir el grado. El grado complejo por sí solo tampoco cuenta los máximos físicos.

[Leer la edición revisada](revision/beta_binomial_m3_investigacion.pdf) · [Fuente LaTeX](revision/beta_binomial_m3_investigacion.tex) · [Verificación de la revisión](revision/verificar_quintica.py)

## Lectura científica

El informe clasifica el máximo interior y la frontera. Para los conteos (3, 1, 2, 5), estudia una ecuación de grado nueve con grupo de Galois S₉. Distingue la obstrucción por radicales en esa muestra de la obstrucción funcional en abiertos de frecuencias. El paquete deja abierta la revisión de prioridad bibliográfica.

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
