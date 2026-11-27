# Cambios principales de la versión 4.0

## Avance matemático

- Demostración de la energía aditiva
  `sum_{n<=Y} r_Delta(n)^2 ~ E_Delta Y^3/log^2 Y`.
- Demostración de la versión con restricción de paridad propuesta para `T_Delta(n)`.
- Aplicación explícita del teorema de correlaciones frobenianas de Loughran–Matthiesen.
- Identidad exacta
  `N_Delta^id(R) = sum_{d|2R} q_Delta(2R/d)`.
- Análisis de todas las correlaciones cruzadas entre núcleos `d,e`.
- Lema de cola `L^2` con pérdida `O(1/D)` en la escala normalizada.
- Asintótica completa
  `sum_{R<=X} N_Delta^id(R)^2 ~ V_Delta X^3/log^2 X`.
- Extensión inmediata a normas de elementos en los nueve campos imaginarios de clase uno.
- Corolario de proporción positiva en la escala `R/log R`.
- Cota superior de escala natural para casi todo radio, salvo un factor arbitrariamente lento.
- Cálculo del segundo momento del modelo local `H_Delta^loc`.

## Correcciones al plan inicial de varianza

- La energía `sum T_Delta(n)^2` no es por sí sola el segundo momento de `N_Delta(R)`; faltan todas las correlaciones cruzadas de núcleos.
- La identidad de Parseval debe distinguir la truncación en los sumandos de la truncación en la suma total.
- `b_Delta` no es una función de media cero.
- Una cota menor de supremo con exponente arbitrario `delta>0` no basta, usando solo Parseval cuadrático; se requeriría `delta>1/4`.
- El segundo momento no centrado no implica la varianza centrada alrededor de `C_Delta H_Delta^loc(R)R/log R`.
- La ortogonalidad de caracteres de clase da el número de ideales principales de norma `n`, no el indicador de que exista alguno.
- No se afirma una asintótica uniforme en `Delta`; Henriot proporciona cotas superiores uniformes, no la fórmula propuesta.

## Mejoras editoriales

- Nuevo resumen y abstract centrados en el segundo momento.
- Mapa lógico y tabla de alcance actualizados.
- Nueva sección completa de energía, truncamiento, cola y consecuencias.
- Nueva sección que identifica el momento mixto como frontera exacta.
- Bibliografía verificada y ampliada con JEMS 2024, PLMS 2020 y el erratum de Henriot.
- Eliminación de una referencia no necesaria y no verificada.
- Auditoría numérica específica para `Delta=-4` hasta `X=30000`.
