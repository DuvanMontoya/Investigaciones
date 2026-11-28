# Reproducir resultados de veintinueve proyectos

El programa reúne ocho verificadores originales y cuarenta y ocho controles de la revisión matemática en veintinueve proyectos. Coteja seis archivos JSON por su contenido científico, comprueba el código de salida de cada ejecución y escribe los resultados nuevos en una carpeta temporal. Los archivos de referencia permanecen disponibles para inspección.

| Proyecto | Comprobación | Evidencia de referencia |
|---|---|---|
| Beta-binomial, tres ensayos | Cuatro programas comprueban eliminación, existencia y unicidad, especializaciones y monodromía. Se regeneran tres certificados JSON. | [Guía original y condiciones](../proyectos/beta-binomial-mle/principal/README.txt) |
| Beta-binomial, inferencia y subfamilias | Colas condicionales exactas, rectas de EMV racional y cuárticas con grupos S₄ para cuatro y cinco ensayos simétricos. | [Verificador](../proyectos/beta-binomial-mle/revision/verificar_simetria_frontera.py) |
| Binomial negativa | Identidades simbólicas y cinco soluciones calculadas por dos métodos, con 80 dígitos solicitados. | [Resultados y precisiones](../proyectos/negative-binomial-mle/reproduccion_local/README.md) |
| Perfiles de distancia, multiplicidades | Actualización en matrices expandidas, ocho iteraciones en triángulos replicados y cotas racionales al añadir observaciones en las dinámicas libre y anclada. | [Verificador](../proyectos/distance-profile-dynamics/revision/verificar_replicacion.py) |
| Perfiles de distancia | Cobertura de las 2 556 hojas del certificado racional de contracción en el régimen local de cuatro puntos. | [Verificador exacto](../proyectos/distance-profile-dynamics/principal/experiments/verificar_certificado_exacto.py) |
| Órbitas de polígonos | Conservación numérica del baricentro en 24 polígonos y razón de áreas de 1/4 en el triángulo de prueba. Otros 56 polígonos contrastan ocho iteraciones con Fourier. Se verifican 56 bloques con pesos variables, 125 factores triangulares exactos y el producto espectral de pesos comunes variables. [Verificador espectral](../proyectos/nested-polygon-orbits/revision/verificar_espectro.py) | [Programa y semilla](../proyectos/nested-polygon-orbits/principal/src/content/articles/geometria-dinamica/code/verification.py) |
| Twists cuadráticos | Criba hasta un millón. El control adicional ejecutado en PARI/GP contrasta directamente 3042 curvas y 5611 lugares impares. [Programa GP](../proyectos/parity-resonance/revision/verificar_curvas.gp). | [Enumeración exacta](../proyectos/parity-resonance/revision/verificar_signos.py) |
| Desigualdad de independencia | Cifras del ejemplo, raíz por radicales para p = 1 y coeficiente simbólico de la brecha. | [Verificador DAOI](../proyectos/daoi-independence/revision/verificar_daoi.py) |
| Desigualdad de independencia, óptimo global | Contraste con la malla bidimensional, casos ganadores en cada rama y derivadas de cinco cubiertas racionales. | [Verificador](../proyectos/daoi-independence/revision/verificar_optimo.py) |
| Cierre certificado | 1041 comprobaciones originales, 27 formas normales racionales, pruebas de frecuencias con relaciones enteras y la ecuación del ejemplo con coseno. | [Verificador de la revisión](../proyectos/certified-integration-closure/revision/verificar_cierre.py) |
| Galileo, fase IV | Liberaciones retenidas con cinco cortes en distancia, 3125 remuestreos por objeto y reconstrucción racional a igual velocidad en dos y tres ángulos. | [Verificador y opción de cotejo con la fuente primaria](../proyectos/galileo-dynamics/revision/verificar_galileo.py) |
| Rigidez, cribas | Pesos racionales de Selberg en tres niveles, clases reducidas módulo 4d y factorización de salidas de entradas primas hasta diez mil. | [Verificador](../proyectos/inert-rigidity/revision/verificar_criba_parabolica.py) |
| Rigidez inerte | 1500 espectros por coordenadas y siete cortes de dos tablas hasta veinte millones mediante cribas independientes. | [Verificador](../proyectos/inert-rigidity/revision/verificar_rigidez.py) |
| Geometría de las medias | Derivadas de Gini, límites integrales, restos de interpolación de las dos envolventes y error de una iteración con límite exacto. | [Verificador simbólico](../proyectos/geometry-of-means/revision/verificar_medias.py) |
| Torre polar | Compresión característica, desigualdad armónica y eliminación en 80 listas. El control de mapas polares verifica también el cociente cuártico y 156 pasos de órbitas. | [Verificador exacto](../proyectos/polar-tower-of-means/revision/verificar_torre.py) |
| Cribas de normas | Once valores por dos métodos, 462 enumeraciones locales, 36 cajas y dos momentos sobre un período de 105 radios en cuatro campos. Cotejo de cinco radios gaussianos por sumas de dos cuadrados, tres áreas y cuatro identidades de pesos de criba. | [Verificador](../proyectos/spectral-sieve-constants/revision/verificar_criba.py) |
| Rotadores | Diez cuerpos, cinco politropos por integración inversa, período y masa de equilibrio de Haumea y 128 721 puntos del atlas. | [Verificador](../proyectos/self-gravitating-rotators/revision/verificar_rotadores.py) |
| Incertidumbre orbital | Hessianos de encuentro y gravedad, órdenes del error con dos clones, bases móviles, 256 contrastes de mezclas y cobertura de elipses en 24 000 réplicas gaussianas. | [Verificador](../proyectos/neo-orbital-uncertainty/revision/verificar_protocolo.py) |
| Gaia | 150 fuentes, correspondencia con las órbitas espectroscópicas, 319 miembros analizados y tres repeticiones de validación. | [Verificador y cotejo externo opcional](../proyectos/gaia-distance-profile-validation/revision/verificar_gaia.py) |
| Gaia | Dieciséis comparaciones inductivas en Pléyades con las mismas 319 estrellas y cotejo de los seis resultados transductivos de vecinos. | [Verificador de predicciones](../proyectos/gaia-distance-profile-validation/revision/verificar_prediccion.py) |
| Redes ecológicas | Quince comparaciones en 54 sitios, con exclusión por composición y por sorteo. | [Verificador](../proyectos/ecological-network-dynamics/revision/verificar_transferencia.py) |
| Redes ecológicas | Ajuste en 54 sitios y prueba en doce redes de AquaNet. Reproduce 28 resultados y coteja descriptores con ambos archivos históricos. La opción adicional `--fuentes` regenera las simulaciones de las 66 redes. | [Verificador](../proyectos/ecological-network-dynamics/revision/verificar_aquanet.py) |
| Redes ecológicas, componentes | Distribución exacta del mayor conteo superviviente, cotejo de 66 referencias racionales y veinte comparaciones en AquaNet. La opción --fuentes comprueba los componentes en los grafos de origen. | [Verificador](../proyectos/ecological-network-dynamics/revision/verificar_componentes.py) |
| Kendall | 360 rotaciones directas, 900 cocientes de distancias, dos momentos ciclotómicos y la cota racional de contracción. Con la opción adicional `--millon`, cuatro secuencias decimales y sus estadísticas. | [Verificador](../proyectos/kendall-shape-dynamics/revision/verificar_formas.py) |
| Espirales tautócronas | Diez órdenes analíticos, seis primitivas y comprobación del ejemplo de fuerza constante. Se verifican también el arco cúbico, su potencial y la identidad logarítmica. | [Verificador](../proyectos/tautochrone-spirals/revision/verificar_tautocronas.py) |
| Áreas máximas de polígonos primos | Áreas con 70 cifras para seis modos puros, acoplamiento entre frecuencias cuatro y ocho, y promedios de tres mezclas de seno y coseno. | [Verificador](../proyectos/prime-polygon-geometry/revision/verificar_areas.py) |
| Cálculo residual de escalas | Reconstrucción exacta de ambos signos, interpolación de orden uno a seis, dos cambios de escala y 808 experimentos de perturbación acotada. | [Verificador](../proyectos/residual-scale-calculus/revision/verificar_escalas.py) |
| Histonúmeros | Certificados polinómicos, 18 filas de correlaciones y cotas puntuales en 2 640 000 evaluaciones. El [reevaluador](../proyectos/histonumbers/revision/recalcular_errores.py) usa la opción `--cotas`. | [Verificador](../proyectos/histonumbers/revision/verificar_linajes.py) |
| Vida geométrica poligonal | Tiempos máximos y diámetros duales en 2055 triangulaciones hasta diez lados, con 187 792 pares de triangulación y estado inicial hasta siete lados. | [Verificador](../proyectos/polygonal-geometric-dynamics/revision/verificar_poligonos.py) |
| Teoría de Galois | Identidades de discriminantes, siete cuárticas modelo y una malla de 1005 irreducibles. También verifica la ramificación de la quíntica, 62 polinomios en característica dos y 6086 discriminantes cuadráticos. | [Verificador](../complementarios/galois-theory/revision/verificar_galois.py) |
| Evolución estelar | Presión y virial newtonianos, ecuación relativista de equilibrio, límite a baja compactación, divergencia central y diez respuestas cuantitativas. | [Verificador](../complementarios/stellar-evolution/revision/verificar_estrellas.py) |
| Medicina pública en Colombia | Siete registros, agregado por institución, selección en dos etapas y casos límite de denominadores. | [Verificador](../complementarios/public-medicine-colombia/revision/verificar_medicina.py) |
| Transporte intracelular | Doce ejecuciones de volúmenes finitos, dos series independientes para el sesgo temporal y 10 000 trayectorias brownianas reproducidas. | [Verificador](../complementarios/intracellular-transport/revision/verificar_difusion.py) |
| Trazo Board | Seis jacobianos, cota angular alcanzada, doce triangulaciones con desfase y tamaños de tolerancia por aritmética racional. | [Verificador](../complementarios/trazo-board-protocol/revision/verificar_trazo.py) |
| Auditoría del Baloto | Convolución hipergeométrica en cinco retardos, control por grafos y 100 000 permutaciones de los sorteos archivados. | [Verificador](../complementarios/baloto-audit/revision/verificar_baloto.py) |
| Anclaje de valuaciones | Cinco programas regeneran once tablas y se compara cada celda con la edición publicada. | [Verificador](../proyectos/valuation-anchoring/revision/verificar_tablas.py) |
| Binomial negativa, fase y extremos | 79 histogramas por aritmética racional, 15 aproximaciones por puntos medios y 18 raíces en familias de colas o de momentos fijos. | [Verificador](../proyectos/negative-binomial-mle/revision/verificar_fase_y_colas.py) |
| Binomial negativa, notas complementarias | Setenta cotas racionales, doce soluciones con soporte fijo y doce soluciones con colas en dos escalas. También se comprueba el umbral de masa uno. | [Extremos del contorno](../proyectos/negative-binomial-mle/revision/verificar_extremos.py) · [Frontera](../proyectos/negative-binomial-mle/revision/verificar_frontera.py) |
| Galileo, fases I a III | Se cotejan cuatro transcripciones, 1341 residuos, doce alturas históricas y tres medias fotométricas; se verifica la equivalencia local reloj–arrastre. | [Verificador](../proyectos/galileo-dynamics/revision/verificar_historia.py) |
| Configuraciones platónicas y normas binarias | Ramificación de los cinco mapas, 10 374 normas y geometría del triángulo parabólico. | [Mapas](../proyectos/polar-tower-of-means/revision/verificar_platonicos.py) · [Normas y geometría](../proyectos/inert-rigidity/revision/verificar_normas.py) |
| Anclaje, edición de julio | Reproduce las 45 celdas de la tabla en nueve campos y coteja 27 identidades de momentos por estratos. | [Verificador](../proyectos/valuation-anchoring/revision/verificar_edicion_julio.py) |
| Anclaje, descenso ramificado | Enumera las ocho formas cuadráticas hasta R = 1024, compara los conjuntos de cortes y comprueba la partición de ambos momentos. | [Verificador](../proyectos/valuation-anchoring/revision/verificar_descenso_ramificado.py) |
| Anclaje, lema histórico | 2495 conteos directos frente a la identidad digital, las diez filas del contraejemplo y 300 casos en potencias altas. | [Verificador](../proyectos/valuation-anchoring/revision/verificar_discrepancia.py) |
| Extensión de medias a operadores | Cotas de cuarto orden, casos de igualdad y 128 diferencias finitas de dos medidas de momentos. | [Verificador](../proyectos/geometry-of-means/revision/verificar_momentos.py) |
| Beta-binomial, número de ensayos arbitrario | Seis resultantes sobre los racionales de grados 1, 9, 22, 40, 63 y 91 tras retirar los factores de frontera. | [Verificador](../proyectos/beta-binomial-mle/revision/verificar_grado_general.py) |
| Beta-binomial, grupos en cuatro a seis ensayos | Seis factorizaciones finitas, recuperación de todas las ramas, anulación de ambos scores y jacobianos invertibles. | [Verificador](../proyectos/beta-binomial-mle/revision/verificar_grupos_simétricos.py) |
| Beta-binomial, 18 ensayos | Irreducibilidad sobre el cuerpo de 23 elementos, anulación de los dos scores y jacobiano invertible en la órbita de longitud 17. | [Certificado de la órbita](../proyectos/beta-binomial-mle/revision/verificar_orbita_18.py) |

[Ver el historial de ejecuciones en GitHub](https://github.com/DuvanMontoya/Investigaciones/actions/workflows/verificacion.yml)

## Ejecución

Desde la raíz del repositorio, en un entorno Python 3.12 o posterior con su entorno virtual activo, ejecuta los siguientes comandos.

```sh
python -m pip install -r herramientas/requirements.txt
python herramientas/reproducir.py
```

Las dependencias fijadas incluyen SymPy, mpmath y NumPy. La generación del certificado de geometría y la verificación de un certificado ya generado son operaciones distintas. Esta ejecución realiza la segunda.

## Compilación y cotejo de los manuscritos

En la [edición 94f55f5](https://github.com/DuvanMontoya/Investigaciones/tree/94f55f59f9a3822aecc56ad7043978de98ccd88e) se recompilaron las **36 fuentes de las carpetas de revisión** desde una exportación limpia del repositorio. Se excluyeron los PDF de salida y los auxiliares de cada manuscrito. Se conservaron las figuras y bibliografías de entrada con sus rutas relativas. Con TeX Live 2026 se usó pdfLaTeX o LuaLaTeX según el preámbulo, Biber donde había bibliografía externa y MakeIndex donde había índice analítico.

Las 648 páginas recompiladas coincidieron con las publicadas al extraer el texto omitiendo espacios y al renderizar cada página en color con Poppler 26.11.0 a 96 puntos por pulgada. Para repetir el cotejo visual, el comando es `pdftoppm -r 96 -png manuscrito.pdf pagina` en ambas versiones, seguido de la comparación de cada par de PNG. Las comprobaciones matemáticas específicas de cada investigación figuran en la tabla anterior.

En la [edición 6e19081](https://github.com/DuvanMontoya/Investigaciones/tree/6e1908106cda9637e5f458320ec5e19892bb636f) se repitió el procedimiento después de las revisiones de la beta-binomial, las cribas cuadráticas, la esfera de Kendall y las tautócronas. Los 36 manuscritos sumaron 661 páginas. En todas coincidieron el texto extraído sin espacios y la imagen a 96 puntos por pulgada. Los registros finales de LaTeX quedaron sin citas ni referencias cruzadas pendientes.

Las correcciones tipográficas posteriores afectaron a 70 páginas repartidas entre Galileo III y IV, la cuadratura del EMV binomial negativo y Medicina pública. Se compiló cada una de estas cuatro fuentes en dos directorios independientes y se compararon sus páginas renderizadas a la misma resolución. Todos los pares coincidieron. Se leyó además el árbol de marcadores de los PDF para comprobar los nombres de las funciones y variables en las cabeceras corregidas.

## Integridad documental

```sh
python herramientas/verificar_edicion.py
```

Este segundo comando utiliza la biblioteca estándar. Comprueba las huellas de los materiales inventariados y los enlaces internos de la portada, las fichas y las guías editoriales. Cada control científico tiene el alcance indicado en la tabla. Las fichas de los 29 proyectos indican sus pruebas, datos y limitaciones.

[Volver al catálogo](../README.md)
