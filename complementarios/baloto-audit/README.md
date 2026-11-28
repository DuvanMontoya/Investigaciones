# Auditoría estadística de sorteos Baloto

Probabilidad · Sorteos sin reemplazo · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/baloto.pdf) · [Fuente LaTeX](revision/baloto.tex) · [Verificador](revision/verificar_baloto.py)

## Qué está demostrado

Bajo sorteos independientes y uniformes, los solapamientos de las comparaciones son conjuntamente independientes si y solo si el grafo de pares comparados es un bosque. Para un retardo fijo se obtiene la ley exacta de la suma. Para un orden intercambiable, se calcularon la esperanza y la varianza de las coincidencias a un paso al mantener fijos los conjuntos observados.

## Qué muestran los datos

En 99 pares consecutivos hubo 51 coincidencias frente a 57,56 esperadas bajo sorteos uniformes e independientes. El valor bilateral exacto es 0,33983. El menor valor bilateral entre los retardos de uno a cinco fue 0,09942 en el cuarto retardo y 0,49708 después de la corrección por cinco contrastes. Al permutar el orden de los mismos 100 sorteos, el contraste a un paso dio aproximadamente 0,41219.

## Qué sigue abierto

Los contrastes describen la serie histórica y estas formas de coincidencia. Quedan por estudiar otras formas de dependencia, otros retardos y la validación física del mecanismo.

## Material de trabajo

- [Abrir material](originales/reproducible/baloto_100_sorteos_auditoria_2026-09-12.txt)

- [Resultados del cotejo](originales/reproducible/baloto_revision/resultado_verificacion.json)
- [Programa de verificación](originales/reproducible/baloto_revision/verificar.py)

## Versión conservada

2026-09-12

Material experimental/técnico original, no LaTeX localizado.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
