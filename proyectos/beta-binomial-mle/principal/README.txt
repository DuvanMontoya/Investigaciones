EMV BETA-BINOMIAL CON TRES ENSAYOS
Informe de investigación y paquete reproducible — 20 de octubre de 2026

LECTURA PRINCIPAL

beta_binomial_m3_investigacion.pdf: manuscrito en español, con demostraciones,
clasificación de fronteras, eliminación, Galois, casos racionales y bibliografía.
beta_binomial_m3_investigacion.tex: fuente LaTeX editable y autónoma.
bibliografia_comprobada.txt: catálogo ampliado con fuentes y alcance de lectura.

RESULTADOS CENTRALES

Para m=3, N=sum(n_i), h=n1+n2, t=n1+2*n2+3*n3 y
Delta=3*N*(n2+3*n3)-t**2:

1. Si h>0, existe EMV finito si y solo si Delta>0; es único y global.
2. Si h>0 y Delta<=0, el supremo es binomial, con concentración infinita.
   Si h=0, el supremo está en una distribución sobre los extremos.
3. El sistema se reduce exactamente a una nonica Q(s), s=alpha+beta.
   Cada raíz positiva corresponde a un crítico admisible; en el caso interior
   existe exactamente una y ambos parámetros se recuperan racionalmente.
4. El ejemplo (3,1,2,5) tiene grupo de Galois S9; cada parámetro individual
   es no expresable por radicales sobre Q. El grupo genérico es también S9.
5. Muestras simétricas (a,b,b,a), b>0 y 3*a>b:
   alpha_hat=beta_hat=2*b/(3*a-b).
   Otra subfamilia racional viene dada por la cúbica de compatibilidad empírica.
6. La monodromía geométrica es S9, también para la familia (3,1,2,z).
   Por un teorema publicado de Khovanskii, no existe una fórmula funcional
   analítica del EMV en abiertos de frecuencias normalizadas dentro de la
   clase explícita de cuadraturas del manuscrito. La clase contiene aritmética,
   radicales, exp/log, trigonométricas e inversas y composición; no permite
   adjuntar soluciones de ecuaciones algebraicas arbitrarias.

La imposibilidad para números AISLADOS se limita a radicales sobre Q.
La imposibilidad más amplia es FUNCIONAL, sobre abiertos, y no se extrapola a
una expresión solo definida en la retícula de conteos enteros sin extensión
analítica. No se excluyen todas las funciones especiales. Las representaciones
por series e integrales son exactas y tienen
rama/convergencia justificadas; no se confunden con fórmulas elementales finitas.
Los grados observados 22 y 40 para m=4,5 son evidencia exploratoria, no un
teorema sobre la familia genérica. La originalidad de los resultados no está
establecida: faltan textos originales directamente pertinentes de 1991/1994
y el manuscrito anunciado por Berend, Chernyavsky y Sapir.

REPRODUCCIÓN DE LAS PRUEBAS EXACTAS

Configuración ejecutada: Python 3.12.14, SymPy 1.14.0 y mpmath 1.3.0.
Las exploraciones opcionales usan además NumPy 2.3.5 y SciPy 1.17.0.
Desde el directorio descomprimido, instalar en un entorno Python propio:

    python -m pip install -r requirements.txt

Después ejecutar:

    python verificar_beta_binomial.py
    python verificar_existencia_unicidad.py
    python algebra_certificates.py
    python verificar_monodromia.py

verificar_beta_binomial.py
  Reconstruye F,K,A,B,Q; comprueba divisibilidad exacta, grados y reflexión;
  verifica el resultante del ejemplo, la recuperación y el aislamiento;
  certifica las factorizaciones modulares mediante el criterio de Rabin;
  comprueba casos racionales, Rouché y los scores con 90 cifras de trabajo.
  Escribe certificados_resultados.json junto al programa.

verificar_existencia_unicidad.py
  Deriva scores y Hessianas racionales; resuelve las fibras estacionarias;
  demuestra los signos de los certificados polinómicos con aritmética exacta;
  comprueba la frontera Delta=0 y la fórmula simétrica.
  Escribe estadistica_certificates.json, con los polinomios completos.

algebra_certificates.py
  Derivación independiente de las identidades genéricas, incluido el resultante,
  la factorización simétrica, las exclusiones de polos y la cúbica con su inversa.

verificar_monodromia.py
  Para la familia (3,1,2,z), calcula el discriminante módulo 109 y certifica
  D(43)=0, D'(43)=86, además de la raíz doble transversal del polinomio.
  Guarda los 49 coeficientes del discriminante modular y las comprobaciones
  locales en certificados_monodromia.json. El argumento de que el grupo
  geométrico es S9 está completo en el manuscrito.

Los archivos JSON incluidos son salidas de ejecuciones reales. Los argumentos
de teoría de grupos, especialización, máxima verosimilitud y selección de rama
están en el manuscrito; una salida PASS no sustituye esos argumentos.
Las pruebas asistidas por SymPy no constituyen formalización en Lean ni una
verificación independiente mediante un segundo sistema de álgebra computacional.

EXPLORACIONES OPCIONALES

    python algebra_higher_m.py
    python exploracion_frecuencias.py
    python exploracion_perfil.py

algebra_higher_m.py calcula resultantes exactos para muestras concretas con
m=2,3,4,5. Sobrescribe resultantes_m4_m5.txt, incluido con las salidas obtenidas.
No afirma un grado genérico para m>=4 ni certifica sus grupos de Galois.

exploracion_frecuencias.py examina 14 520 frecuencias con 0<=n_i<=10 y h>0.
Escribe exploracion_frecuencias.json. Sus pruebas de signos/raíces son una
exploración numérica; la demostración de unicidad no depende de este barrido.

exploracion_perfil.py usa la semilla 762061 y 12 000 vectores Dirichlet para
buscar contraejemplos numéricos al perfil. Imprime hallazgos o su ausencia.
Puede tardar más que los verificadores. No se interpreta la ausencia de un
contraejemplo como una prueba universal.

COMPILACIÓN DEL MANUSCRITO

Con una instalación LaTeX que incluya babel, lmodern, amsmath, amsthm,
mathtools, booktabs, longtable, tcolorbox, hyperref, fancyhdr y microtype:

    pdflatex beta_binomial_m3_investigacion.tex
    pdflatex beta_binomial_m3_investigacion.tex

La segunda pasada actualiza índices y referencias. El PDF suministrado fue
compilado y se revisaron visualmente todas sus páginas. No necesita imágenes
externas ni archivos bibliográficos adicionales.

INTEGRIDAD

SHA256SUMS.txt contiene las huellas SHA-256 de los archivos del paquete,
exceptuando ese propio índice. Las huellas comprueban identidad de archivos;
no acreditan por sí solas la corrección de los teoremas.
