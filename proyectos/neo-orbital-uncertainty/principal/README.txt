ANTEPROYECTO NEO - FUENTES LATEX

Archivo principal: anteproyecto_neo.tex
Bibliografia: references.bib
PDF compilado: anteproyecto_neo.pdf

Compilacion recomendada:
  latexmk -pdf -interaction=nonstopmode -halt-on-error anteproyecto_neo.tex

El documento usa biblatex + biber. Si se compila manualmente:
  pdflatex anteproyecto_neo.tex
  biber anteproyecto_neo
  pdflatex anteproyecto_neo.tex
  pdflatex anteproyecto_neo.tex

Fecha de verificacion de fuentes web: 2026-09-21.
