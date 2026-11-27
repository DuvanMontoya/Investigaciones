# Guía de entrega y envío

**Manuscrito:** *Certified closure in integration by parts: Residual relations, singular cycles, and elementary obstructions*  
**Autor:** Robert Duan Montoya Cardona — Independent researcher  
**Versión:** 15 de septiembre de 2026. 18 páginas, 11 secciones y 2 apéndices.

## Qué archivo corresponde a cada uso

`cierre_certificado.pdf` es el artículo compilado. `cierre_certificado.tex` contiene íntegramente su fuente; dentro de los paquetes, ese mismo archivo se llama `main.tex`.

`cierre_certificado_arxiv.zip` es el paquete limpio de fuentes para cargar en arXiv. Contiene únicamente `main.tex` y el material complementario pertinente dentro de `anc/`. No incluye el PDF generado, archivos auxiliares, borradores ni esta guía.

`cierre_certificado_entrega_completa.zip` es la copia de trabajo y conservación: artículo, PDF, código, informe de comprobaciones, metadatos sugeridos, auditoría y guía. No es el archivo que se recomienda subir directamente a arXiv.

## Alcance de la reconstrucción

Se mantuvo la pregunta central del manuscrito original: qué puede certificarse a partir de la evolución de los restos de integración por partes. Los mecanismos A, B y C se conservaron como terminación nilpotente, resolución de relaciones cíclicas y descenso hacia bases conocidas. Se retiró el bicondicional universal que los declaraba una clasificación exhaustiva de toda integración elemental.

La nueva formulación registra identidades verificables y distingue tres salidas: primitiva certificada, obstrucción de elementalidad demostrada y problema no resuelto por las relaciones disponibles. El crecimiento de polos, las firmas de familias y los puntajes de complejidad sirven para orientar la búsqueda, no para demostrar por sí solos la inexistencia de una primitiva elemental.

Las fórmulas tabulares, el álgebra lineal utilizada y la reducción polinómica hiperexponencial tienen antecedentes explícitos. El artículo no los presenta como descubrimientos inéditos. La comparación bibliográfica realizada no equivale a una certificación exhaustiva de prioridad científica.

## Qué fue comprobado

El PDF fue generado mediante PDFLaTeX a partir del fuente entregado. El registro de compilación final no contiene referencias sin resolver, errores de LaTeX ni avisos de desbordamiento de cajas. Se revisaron las 18 páginas renderizadas. Las fuentes tipográficas del PDF están incrustadas; no se entregan archivos de fuentes.

El programa `anc/verify.py` completó **1.041 aserciones exactas**, con Python 3.13.5, SymPy 1.14.0 y semilla 20260915. Comprueba identidades por diferenciación, relaciones matriciales, fórmulas para bloques invertibles y nilpotentes, reducciones polinómicas y los perfiles del contraejemplo. No utiliza una rutina de antiderivación simbólica como autoridad para confirmar los resultados.

Las comprobaciones finitas no prueban por sí solas los teoremas universales: estos llevan sus demostraciones en el artículo. Las conclusiones negativas de elementalidad se apoyan en el teorema de Liouville y en argumentos algebraicos y locales de polos. No se ha realizado formalización en Lean, Isabelle, Coq u otro asistente de pruebas, ni revisión independiente por pares. Tampoco se garantiza la aceptación o prioridad del artículo.

## Compilar y reproducir

En una carpeta con el contenido del paquete de fuentes:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

Sin `latexmk`, ejecutar dos veces:

```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

La bibliografía está dentro de `main.tex`; no hacen falta BibTeX/Biber, figuras externas ni permisos de ejecución de comandos desde LaTeX.

Para repetir las comprobaciones en un entorno Python propio:

```bash
python -m pip install -r anc/requirements.txt
python anc/verify.py --output anc/verification.json
```

El script vuelve a generar el informe y se detiene si alguna aserción falla.

## Carga en arXiv

Cargar **`cierre_certificado_arxiv.zip`**, seleccionar **`main.tex`** como archivo principal y **PDFLaTeX** como procesador. Revisar el PDF que construya el servidor antes de completar el envío; la compilación local y la reconstrucción limpia de este paquete no equivalen a una prueba dentro del servidor de arXiv. Las instrucciones oficiales permiten paquetes de fuentes y exigen evitar los archivos auxiliares y resultados generados innecesarios [1]. El directorio `anc/` es el mecanismo oficial para código y datos complementarios [2].

El artículo se entrega íntegramente en inglés porque la política vigente exige una versión completa en ese idioma, no solo un resumen traducido [3]. El material de orientación para el autor permanece en español.

El archivo `METADATOS_ARXIV.txt` contiene título, autor, resumen y comentarios para copiar. Como recomendación editorial, `cs.SC` (Symbolic Computation) es la categoría primaria más directamente relacionada con la formulación de cálculo simbólico; `math.CA` (Classical Analysis and ODEs) puede considerarse para clasificación secundaria. Son sugerencias, no una clasificación ya concedida; la taxonomía y la moderación de arXiv son las referencias [4, 5]. No se asignaron DOI, revista ni aceptación editorial ficticios.

La afiliación se conserva como investigador independiente; no se atribuye el artículo a una universidad sin una decisión expresa del autor. El nombre utilizado es Robert Duan Montoya Cardona. La elección de licencia debe hacerla el autor en el formulario: no se ha elegido ni aceptado una licencia en su nombre [6].

El manuscrito incluye una declaración de uso de ChatGPT y SymPy. La política de arXiv exige informar usos significativos de herramientas generativas y mantiene la responsabilidad del contenido en los autores humanos [5]. La declaración no atribuye coautoría a una herramienta ni presenta sus comprobaciones como arbitraje independiente.

**No se ha realizado un envío ni una publicación.** El paquete proporciona los archivos y metadatos preparados; la revisión del autor, la selección de licencia y la confirmación del formulario siguen siendo decisiones suyas. La moderación de arXiv no es revisión por pares y la aceptación no está garantizada [5].

## Fuentes oficiales consultadas

Consulta: 15 de septiembre de 2026.

[1] arXiv, *Submit TeX/LaTeX*: https://info.arxiv.org/help/submit_tex.html  
[2] arXiv, *Ancillary Files*: https://info.arxiv.org/help/ancillary_files.html  
[3] arXiv, *Submissions in Languages Other Than English*: https://info.arxiv.org/help/faq/multilang.html  
[4] arXiv, *Category Taxonomy*: https://arxiv.org/category_taxonomy  
[5] arXiv, *Content Moderation*, incluidas las normas sobre herramientas generativas: https://info.arxiv.org/help/moderation/index.html  
[6] arXiv, *Licenses*: https://info.arxiv.org/help/license/index.html
