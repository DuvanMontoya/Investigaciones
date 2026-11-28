# Cierre certificado en integración por partes

El artículo estudia dos preguntas. ¿Cuándo basta un conjunto finito de identidades para construir una primitiva? ¿Cuándo puede probarse que ninguna primitiva elemental existe?

[Leer el manuscrito revisado (PDF)](revision/cierre_certificado.pdf) · [Fuente LaTeX](revision/cierre_certificado.tex)

## Qué está demostrado

- Para una matriz de relaciones verificadas, una combinación de integrandos admite un certificado lineal exactamente cuando su vector de coeficientes pertenece al espacio de filas. El núcleo proporciona testigos cuando las relaciones son insuficientes.
- Para una integral de la forma $r(x)e^{P(x)}$, con $r$ racional y $P$ polinómico no constante, la proposición 6.4 construye una forma normal. Cada polo finito permitido aporta una coordenada y la parte polinómica aporta $\deg P-1$. La primitiva es elemental exactamente cuando todas se anulan. Se explicita cómo se obtiene esta especialización de la reducción hiperexponencial clásica.
- El teorema 6.5 decide cuándo una suma finita de exponenciales de polinomios con pesos racionales tiene primitiva elemental. Primero se agrupan los exponentes que difieren en una constante. Cada grupo de exponente no constante debe tener resto cero, incluso cuando hay relaciones enteras entre exponentes distintos.
- La proposición 9.1 demuestra que $e^{x^2}\cos(2x)$ carece de primitiva elemental. La comparación de coeficientes conduce a una ecuación racional imposible. El artículo conserva también la representación exacta mediante la función erfi.

## Cálculos reproducidos

Se reprodujeron las **1041 comprobaciones** del paquete de septiembre. La revisión incorpora 27 casos de reducción racional, con denominadores como x² + 1 y x³ − 2, dos pruebas de agrupación y obstrucción en sumas, y una comprobación simbólica de la ecuación del coseno. [Verificador original](principal/anc/verify.py) · [Resultados archivados](principal/anc/verification.json) · [Verificador de la revisión](revision/verificar_cierre.py)

## Qué sigue abierto

Las garantías sobre la búsqueda de certificados dependen de las relaciones suministradas. La prueba cubre pesos racionales y exponentes polinómicos. La construcción sistemática de certificados mediante esta reducción para familias como las exponenciales anidadas queda abierta. El verificador usa aritmética racional y acepta polos algebraicos sin calcular sus raíces. El teorema admite coeficientes complejos.

[Auditoría de septiembre](auditoria/auditoria_cierre_certificado.md) · [Procedencia del manuscrito](VERSION.md) · [Volver al catálogo](../../README.md)
