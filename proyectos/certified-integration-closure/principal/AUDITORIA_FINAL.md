# Auditoría de la reconstrucción matemática

15 de septiembre de 2026. Este informe explica las decisiones aplicadas al manuscrito original; no forma parte del paquete de envío a arXiv y no representa arbitraje externo.

## Cambio de fundamento

La identidad tabular original era válida, pero no sustentaba el operador residual sobre el cociente propuesto. Si cada paso firmado cumple r_k = D(b_k) + r_(k+1), las clases de todos los restos son iguales módulo las derivadas admitidas. Por ello, el crecimiento de una órbita de representantes no puede deducirse del crecimiento de las clases de esa misma cadena: estas generan a lo sumo una dirección. La Proposición 2.2 formula esta limitación. Se conservaron representantes, factorizaciones y políticas como estados de búsqueda, y el cociente se usa únicamente como invariante semántico.

Además, la imagen D(K) no es generalmente un subespacio sobre el campo diferencial K. El ejemplo K = C(x), D(1/x) = -1/x², y x D(1/x) = -1/x lo demuestra por residuos. El artículo distingue cuidadosamente espacios sobre constantes de módulos diferenciales sobre funciones racionales.

## Mapa de resultados y límites

| Resultado | Qué demuestra | Qué no demuestra |
|---|---|---|
| Proposición 2.1 | Identidad tabular finita con resto firmado y primitivas elegidas | Existencia automática de todas las primitivas requeridas |
| Proposición 2.2 | Colapso de las clases de una cadena firmada en el cociente por derivadas | Ausencia de crecimiento en los representantes o en el costo de cálculo |
| Teorema 3.2 | Un objetivo tiene certificado constante-lineal exactamente cuando su fila pertenece al espacio fila de B | Que todos los objetivos con primitiva elemental pertenecen a ese espacio fila |
| Corolario 3.3 | Dimensión formal de objetivos no resueltos n − rango(B) y aplicación sobreyectiva a las clases semánticas | Igualdad entre la dimensión formal y una obstrucción completa de elementalidad |
| Proposición 3.6 | Inversión sobre un espacio cíclico mediante p_f(1) ≠ 0 | Imposibilidad de otro certificado cuando p_f(1) = 0 |
| Teorema 4.1 | Construcción finita para bloques resolubles enlazados por un orden bien fundado | Exhaustividad universal de A/B/C |
| Corolario 4.2 | Resolución de objetivos particulares aun en bloques singulares | Resolución automática de todos los componentes |
| Teorema 5.1 | Inverso derecho polinómico explícito para q' + Bq = p, con parte invertible y nilpotente | Minimalidad universal del tamaño de la expresión escalar resultante |
| Lemas 6.1–6.2 | Reducción de elementalidad exponencial a una ecuación racional y eliminación de polos para fuerza polinómica | Una clasificación de cualquier suma de funciones trascendentes |
| Teorema 6.3 | Resto canónico y decisión completa para W exp(P), W y P polinomios, P no constante | Novedad de la reducción hiperexponencial, que se atribuye a la literatura |
| Teorema 7.1 y Corolario 7.3 | Dos integrandos de distinta elementalidad pueden tener perfiles tabulares completos idénticos, incluso para polos iniciales arbitrariamente grandes | Imposibilidad de distinguirlos mediante coeficientes o identidades exactas |
| Proposición 8.1 | Rango diferencial del producto ≤ rc y confinamiento bajo una política explícitamente compatible | Elementalidad de su primitiva |
| Corolario 8.2 | Rango diferencial ≤ rc + 1 tras adjuntar una primitiva | Rango ≤ rc para la primitiva sin hipótesis adicionales |
| Proposición 10.1 | Corrección condicionada a identidades verificadas y completitud del subproblema matricial finito | Un solucionador universal de integración elemental |

## Dependencias lógicas

La fórmula tabular depende de la regla del producto y de una suma telescópica finita. El criterio de certificados depende de álgebra lineal sobre constantes. El teorema de bloques añade inducción bien fundada y ramificación finita. El teorema matricial utiliza la descomposición de Fitting, cuya justificación se incluye, e identidades telescópicas de derivación/integración polinómica.

El resultado externo sustancial para las pruebas de no elementalidad es el teorema de Liouville, citado a través de Rosenlicht y situado en el contexto Liouville–Risch. Se explica su aplicación: las derivadas logarítmicas no tienen potencias positivas de t en la expansión en t = infinito, por lo que el coeficiente de t debe proceder de una derivada exacta. Las versiones sobre extensiones algebraicas se descienden mediante traza y norma. Después se usan argumentos explícitos de polos y grados.

La reducción canónica para exp(P) se construye por eliminación del término líder. El término dominante de (D + P')Q tiene grado grado(Q) + grado(P) − 1 para Q no nulo, también cuando P es lineal. Esto prueba terminación y unicidad; la elementalidad necesita adicionalmente Liouville y la eliminación de polos racionales.

El teorema de indistinguibilidad usa una primitiva explícita para el primer miembro, la obstrucción racional para el segundo y fórmulas exactas de las derivadas de los pesos. No deduce no elementalidad de una búsqueda fallida.

## Precisiones que evitan contraejemplos inmediatos

Se separaron los parámetros a = 0 de las derivaciones que dividen por a. En los ciclos se permite una matriz singular cuando el objetivo está en el espacio fila; no se exige innecesariamente resolver todo el sistema. En la reducción de tan^n se exige n entero y se obtiene piso(n/2), incluidas las potencias pares. Se explicitan las bases y los intervalos de validez de los logaritmos y de las funciones trigonométricas.

En el caso polinómico, la columna de derivadas llega por primera vez a cero en el orden n + 1, pero se permite cierre previo por otras identidades. El teorema matricial no presupone estabilidad bajo primitivas de todos los múltiplos racionales del núcleo. La cota n + s es una cota de grado del vector de coeficientes, no una medida de complejidad mínima de la función escalar.

La firma «exponencial de polinomio no lineal» no se usa para rechazar una integral: 2x exp(x²) es un contraejemplo inmediato. También se contempla cancelación entre restos de sumandos individualmente no integrables elementalmente. La expresión exp(x²) cos(2x) recibe una representación exacta mediante erfi compleja, sin una afirmación de no elementalidad que no haya sido probada para esa suma.

Se distingue la singularidad de una representación de la singularidad analítica de la función: sin(x)/x es regular en cero tras completar su valor, aunque una descomposición tabular produzca términos con polos. El detector nu mide novedades de una transición; el número acumulado de familias se define por separado. Los puntajes son heurísticos y no se llaman funciones de Lyapunov sin una prueba de monotonía.

Los espacios finitos sobre constantes no se identifican con módulos de Weyl finitos: la identidad de conmutación y la traza excluyen una representación no nula finito-dimensional en característica cero. El rango diferencial finito tampoco decide elementalidad. Por último, una primitiva de un integrando elemental puede ser no elemental y, al mismo tiempo, liouvilliana por adjunción de una cuadratura.

## Atribución y comparación bibliográfica

El trabajo cita Risch (1969), Rosenlicht (1972), Bronstein (2005), Bostan y colaboradores (2013 y 2018), Xu–Li–Zhan (2021) y Stanley (1980). Las referencias del borrador que no estaban verificadas o no respaldaban una afirmación utilizada se sustituyeron, en lugar de completar sus datos por conjetura.

La integración verificada tiene antecedentes explícitos: Xu–Li–Zhan reconstruyen pruebas en lógica de orden superior para cálculos de integrales definidas. Este artículo no afirma haber inaugurado la producción de certificados. Su presentación combina relaciones residuales constantes, objetivos particulares en ciclos singulares y limitaciones de perfiles estructurales. Tampoco reclama como nueva la reducción polinómica hiperexponencial.

Ninguna búsqueda bibliográfica acotada acredita por sí sola que una formulación, ejemplo o combinación no haya aparecido antes. Por esa razón se evita una reivindicación de prioridad mundial y se delimitan los resultados cuya demostración se ofrece aquí.

Fuentes primarias contrastadas:

- Rosenlicht, texto del artículo: https://www.cs.ru.nl/~freek/courses/mfocs-2012/risch/Integration%20in%20Finite%20Terms--Maxwell%20Rosenlicht.pdf
- Bronstein, ficha editorial: https://link.springer.com/book/10.1007/b138171
- Bostan et al. (2013): https://arxiv.org/abs/1301.5038
- Bostan et al. (2018): https://arxiv.org/abs/1805.03445
- Xu, Li y Zhan (2021): https://link.springer.com/chapter/10.1007/978-3-030-79876-5_28
- Stanley, artículo original: https://math.mit.edu/~rstan/pubs/pubfiles/45.pdf

## Verificación reproducible

El informe JSON enumera cada comprobación y su grupo. La ejecución registrada contiene 1.041 aserciones aprobadas: 37 sobre reducciones clásicas, 4 sobre el criterio polinómico cíclico, 11 primitivas explícitas, 4 ejemplos de reducción exponencial, 480 comprobaciones del resto canónico, 5 validaciones de entradas, 50 comprobaciones de cotas de grado matricial, 54 de núcleos matriciales, 228 del contraejemplo paramétrico, 79 del par inicial, 54 de certificados de relaciones y 35 de la identidad tabular.

No se presenta el número de pruebas como nivel de confianza probabilístico. Los casos polinómicos con coeficientes se generan con semilla fija y se calculan exactamente. El conjunto es una prueba de regresión del código y de ejemplos, no un examen exhaustivo de todas las entradas posibles.

El paquete limpio se vuelve a compilar desde una carpeta nueva. El control técnico comprueba coincidencia del texto y de la paginación con el PDF entregado, ausencia de referencias pendientes y ausencia de mensajes de desbordamiento. No garantiza igualdad binaria entre distintas compilaciones, ya que los metadatos y fechas internas del PDF pueden variar.

## Límite de esta auditoría

Las demostraciones se reconstruyeron y revisaron durante esta preparación, y las fórmulas computables descritas se contrastaron con aritmética simbólica exacta. No se afirma que este trabajo haya pasado arbitraje externo, validación formal ni examen por un segundo investigador independiente. La publicación debe acompañarse de la lectura y responsabilidad del autor; la aceptación en arXiv y la recepción científica no se pueden certificar mediante maquetación o pruebas de software.
