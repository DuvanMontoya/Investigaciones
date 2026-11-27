# CHANGELOG — VERSIÓN 5

## Veredicto y alcance

- Se reclasificaron 115 afirmaciones en A–E: 72 A, 29 B, 5 C, 6 D y 3 E.
- La Versión 4 se declara incorrecta en su forma editorial/lógica original, aunque su núcleo principal se recupera.
- El segundo momento no centrado se conserva como teorema después de una reconstrucción completa.
- La varianza centrada y el momento mixto permanecen abiertos.

## Correcciones algebraicas

- Separación explícita de \(N(\alpha)\), \(N((\alpha))=|N(\alpha)|\) y \(N(\mathfrak a)\).
- Restricción del criterio de normas positivas de elementos al caso imaginario.
- Advertencia nueva sobre signos, unidades y grupo estrecho en campos reales.
- Definición del objeto local \(K\otimes\mathbf Q_p\) como álgebra étale, incluido el caso split.
- Revisión del ejemplo \(\mathbf Q(\sqrt{-5})\) y del criterio con grupo de clases.

## Correcciones locales

- Definición inicial de \(\lambda_{p,\Delta}(R)\) antes de demostrar su dependencia solo de \(v_p(R)\) en los casos estudiados.
- Reconstrucción de la capa crítica, masas y levantamiento de raíces.
- Revisión independiente de todos los factores para primos impares, \(2\) inerte, ramificación impar, \(\mathbf Q_2(i)\) y \(\mathbf Q_2(\sqrt{-2})\).
- Inclusión de factores exactos del segundo momento local \(M_{\Delta,2}\).

## Selberg–Delange y primer momento

- Referencia exacta: de la Bretèche–Tenenbaum, Théorème 2.1, p. 352.
- Verificación explícita de ramas, no anulación, \(\Gamma(1/2)\), factores ramificados y error.
- Control de ambos extremos en la convolución triangular.
- Aislamiento de la uniformidad legítima en \(d\le(\log X)^2\).
- Verificación simbólica de las nueve constantes de clase uno.

## Ley ponderada

- Se añade tightness cerca de \(R/X=0\).
- La independencia se demuestra para funciones continuas, no por momentos parciales.
- Fronteras y jacobianos se documentan de manera explícita.

## Segundo momento

- Sustitución de la paráfrasis de Loughran–Matthiesen por Theorem 1.9 exacto y tabla de hipótesis.
- Frobenianidad comprobada en toda la sucesión \(b_\Delta(p^k)\).
- Región, dimensión y cuatro formas de la energía escritas completamente.
- Corrección del criterio de positividad: se eliminó el principio falso basado solo en obstrucciones locales.
- Reparametrización explícita de clases de paridad.
- Correlaciones cruzadas declaradas solo para \(d,e\) fijos.
- Desarrollo completo de la pérdida \(D^{-1}\) en la cola \(L^2\).
- Orden de límites y desigualdad triangular en \(\ell^2\) explicitados.
- Descripción de \(V_\Delta\) rebajada a su nivel real de explicitud.

## Consecuencias probabilísticas

- Paley–Zygmund y Markov reescritos con normalización diádica.
- Densidad uno obtenida mediante minorante monótona de \(\omega\).
- Se evita convertir cotas de orden en equivalencias.

## Bibliografía

- Metadatos y DOI verificados para 22 referencias.
- Añadido el escrito de 2015 que corrige/refuerza un punto de Matthiesen (2012).
- Henriot (2012) se cita siempre con el erratum (2014).
- DOI de de la Bretèche (2001) corregido.
- Dependencias de prueba distinguidas de referencias históricas.
- Prioridad reducida a formulaciones prudentes.

## Computación y reproducibilidad

- Los scripts v5 se escribieron independientemente de los scripts v4.
- FFT flotante sustituida por NTT exacta.
- Contraste directo mediante factorización de \(R^2-c^2\) en rangos pequeños.
- 176 controles locales, 15 discriminantes globales, 21 identidades simbólicas y todos los nueve campos de clase uno para medias de \(H\) y \(H^2\).
- Registros de ejecución, versiones de software y SHA-256 incluidos.

## Editorial y preflight

- Título, resumen, introducción, tabla de alcance y conclusión armonizados con los resultados que sobreviven.
- Sección histórica integrada y lenguaje promocional eliminado.
- Registro atómico de afirmaciones incluido como CSV.
- Compilación con referencias resueltas, inspección visual página por página y preflight documentado.
