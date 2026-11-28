# La Ley de Resonancia de Paridad para twists de E

Teoría de números · Manuscrito con corrección editorial

Estudia cómo la paridad de la valuación de un parámetro de torsión afecta al signo local de una curva elíptica con multiplicación compleja.

## Signos locales y globales

La edición revisada del manuscrito histórico corrige el teorema local, el tipo de reducción y la interpretación de la tabla global.

[Artículo corregido](revision/signos_cuadraticos.pdf) · [Fuente LaTeX](revision/signos_cuadraticos.tex) · [Repetir la enumeración](revision/verificar_signos.py)

**Demostrado.** Para cualquier primo impar, una valuación par da signo local +1. Con valuación impar, el signo es el símbolo de Legendre de −1. En este último caso el polinomio auxiliar de Tate tiene tres raíces distintas y el tipo I₀* es escindido. El producto de los signos impares por sí solo no determina el signo global. Los twists por 3 y 7 dan un contraejemplo explícito.

**Comprobado en el intervalo.** Entre los 724 enteros libres de cuadrados entre 2 y 5000 compuestos exclusivamente de primos inertes, el predictor coincide en 357 casos (49,31 %). El conteo utiliza la fórmula clásica del signo global; no estima el rango algebraico.

**Densidades demostradas.** La proporción de coincidencias tiende a **2/3** entre todos los representantes positivos libres de cuadrados y a **1/2** al exigir que todos sus primos sean inertes. En esta segunda familia el signo medio del predictor es asintótico a −π/(4 log X). La prueba utiliza el teorema de Selberg–Delange para distinguir el sesgo del predictor de su tasa de acierto.

**Comprobación independiente.** PARI/GP calculó el signo directamente en 3042 curvas y la reducción en 5611 pares de curva y primo impar. Una criba separada hasta un millón da 405283 aciertos entre 607926 representantes y 56499 entre 113070 compuestos exclusivamente de primos inertes. Para repetir el cálculo de las curvas se ejecuta `gp -q -f verificar_curvas.gp` desde la carpeta de revisión. [Programa PARI/GP](revision/verificar_curvas.gp)

**Abierto.** Se desconoce qué muestra originó la cifra histórica superior al 99 %. Los resultados publicados se refieren al signo de la ecuación funcional. Determinar la distribución de los rangos algebraicos requiere argumentos adicionales.

## Material histórico

- [Fuente LaTeX](principal/main.tex)

- [PDF con la corrección en portada](principal/resonancia_paridad.pdf)
- [Fuente de la edición anotada](principal/lectura_publica.tex)

## Versión conservada

2025-12-10 (chat)

Bloque Final Unificado. Segunda versión del manuscrito en el chat, con correcciones de notación, del signo del discriminante y del alcance en p=2. Incluye apéndice y bibliografía. El script parity_resonance_experiment.sage y los datos históricos siguen pendientes.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
