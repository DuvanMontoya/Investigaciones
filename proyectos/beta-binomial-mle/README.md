# Máxima verosimilitud beta-binomial con tres ensayos

Inferencia estadística · Manuscrito

Con tres ensayos por observación, el informe reduce el problema de máxima verosimilitud a un polinomio de grado nueve. Examina la existencia de soluciones y las obstrucciones de Galois a una fórmula por radicales.

## Resultados demostrados y comprobados

Para tres ensayos, la clasificación interior requiere h > 0 y Δ > 0. La prueba cubre también las fronteras. Para los conteos (3, 1, 2, 5), la concentración y ambos parámetros generan un cuerpo de grado nueve con clausura normal de grupo S₉. Para (3, 0, 2, 0), la revisión prueba grado cinco y grupo S₅ para los tres estimadores. El grado cae aunque persiste la obstrucción por radicales.

## Número de puntos críticos para cualquier número de ensayos

Para m ≥ 2 y frecuencias genéricas, el sistema tiene exactamente **m(5m − 9)/2 pares críticos complejos simples**. La prueba resuelve los polos en el plano proyectivo, comprueba el rango del sistema sobre las curvas excepcionales y cuenta los ceros por la característica de Euler. Un cálculo independiente con resultantes reproduce los grados 1, 9, 22, 40, 63 y 91 para m de 2 a 7. [Verificador de los seis grados](revision/verificar_grado_general.py)

## Cuestiones abiertas

La prioridad bibliográfica y la clasificación de las especializaciones resolubles siguen abiertas. Para cuatro o más ensayos falta determinar el grupo de Galois general y establecer cuándo una sola coordenada distingue todos los pares. El grado complejo por sí solo tampoco cuenta los máximos físicos.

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
