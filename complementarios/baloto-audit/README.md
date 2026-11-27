# Auditoría estadística de sorteos Baloto

Probabilidad · Sorteos sin reemplazo · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/baloto.pdf) · [Fuente LaTeX](revision/baloto.tex) · [Verificador](revision/verificar_baloto.py)

**Demostrado.** Bajo sorteos independientes y uniformes, los números de coincidencias entre pares adyacentes son independientes y siguen una distribución hipergeométrica. La prueba permite calcular la distribución exacta de su suma.

**Observado.** En 99 pares hubo 51 repeticiones frente a 57,56 esperadas. La probabilidad bilateral exacta de una desviación al menos así de grande es 0,33983.

**Abierto.** Este contraste exploratorio deja sin resolver otras formas de dependencia y el comportamiento físico del mecanismo. La estadística describe los 100 sorteos del archivo histórico.

## Material de trabajo

- [Abrir material](originales/reproducible/baloto_100_sorteos_auditoria_2026-09-12.txt)

- [Resultados del cotejo](originales/reproducible/baloto_revision/resultado_verificacion.json)
- [Programa de verificación](originales/reproducible/baloto_revision/verificar.py)

## Versión conservada

2026-09-12

Material experimental/técnico original, no LaTeX localizado.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
