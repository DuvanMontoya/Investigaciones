# Medicina pública en Colombia: informe de datos

Estadística aplicada · Admisión a Medicina · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/medicina.pdf) · [Fuente LaTeX](revision/medicina.tex) · [Verificador](revision/verificar_medicina.py)

**Comprobado.** Las tablas 11 y 16 del anuario de Nariño dan 199 admitidos entre 2 740 inscritos en tres cohortes. Elegir al azar una inscripción da un 7,2628 %. Dar el mismo peso a cada año da un 7,2565 %. En Atlántico el comunicado institucional confirma 4 242 inscritos, 100 preseleccionados y 50 admitidos.

**Corrección.** El [programa revisado](revision/calculos.py) admite una cohorte positiva con cero admitidos y deja el recíproco sin definir. Reproduce exactamente la salida archivada para los siete registros reales.

**Abierto.** Persisten vacíos para estimar la tasa nacional o la probabilidad individual. La cobertura administrativa corresponde al corte documental del 24 de septiembre de 2026.

## Material de trabajo

- [Leer PDF](principal/Informe_Medicina_Publica_Colombia.pdf)
- [Fuente LaTeX](principal/Informe_Medicina_Publica_Colombia.tex)

- [Fuentes del informe](principal/fuentes.csv)
- [Cohortes verificadas](principal/cohortes_verificadas.csv)
- [Cálculos](principal/calculos.py)

## Versión conservada

2026-09-25

Informe aplicado con datos y fuentes, recuperado en la segunda búsqueda. No equivale a una publicación arbitrada.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
