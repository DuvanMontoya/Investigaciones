.PHONY: all data test pdf clean
all: data test pdf

data:
	python src/analisis_fase4.py

test:
	python src/validar_reproduccion.py

pdf:
	lualatex -interaction=nonstopmode -halt-on-error articulo.tex
	biber articulo
	lualatex -interaction=nonstopmode -halt-on-error articulo.tex
	lualatex -interaction=nonstopmode -halt-on-error articulo.tex

clean:
	rm -f articulo.aux articulo.bcf articulo.bbl articulo.blg articulo.log articulo.out articulo.run.xml
