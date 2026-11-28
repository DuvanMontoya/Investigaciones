# Trazo Board: protocolo H0 AB

Ingeniería · Medición estereoscópica · Revisión del 27 de noviembre de 2026

[Leer el PDF](revision/trazo.pdf) · [Fuente LaTeX](revision/trazo.tex) · [Verificador](revision/verificar_trazo.py)

## Qué está demostrado

- Con separación calibrada, la incertidumbre axial y transversal tiene la misma ganancia bajo errores independientes e isotrópicos. Al normalizar el eje, la ganancia axial de primer orden pasa a uno. La revisión acota también el término angular exacto. Para una separación de 100 mm, una punta a 12 mm y un error diferencial de hasta 1 mm, ese término aporta como máximo 0,000601 mm en el eje y 0,12 mm en la dirección transversal.
- El desplazamiento durante un desfase entre cámaras puede amplificarse en la profundidad reconstruida. En el ejemplo de estéreo rectificado con base de 300 mm y profundidad de 1000 mm, un movimiento lateral de 1,5 m/s durante 0,2 ms puede producir 1,001 mm de error de profundidad. Para limitarlo a 0,3 mm, el desfase máximo es aproximadamente 0,060 ms en esa geometría.
- Para cubrir el percentil 95 con confianza del 95 %, el máximo muestral requiere 59 poses independientes de la distribución objetivo. Si se descarta de antemano el mayor error se requieren 93 poses. Si se descartan los dos mayores se requieren 124.

## Qué se comprobó

Las diferencias finitas reproducen los jacobianos en tres orientaciones. El verificador alcanza la cota angular en un caso tangente, coteja doce triangulaciones con desfase y calcula con fracciones exactas los tamaños muestrales y la cobertura simultánea de un ejemplo con nueve estratos.

## Qué sigue abierto

Faltan ensayos de hardware para medir precisión real de la punta, contacto, sincronización y variación entre remontajes. Los números de sincronía corresponden a la geometría rectificada del ejemplo.

## Material de trabajo

- [Abrir material](originales/protocolo/TRAZO_BOARD_PROTOCOLO_H0_AB_v0_2_1.md)

## Versión conservada

2026-11-21 v0.2.1

Material experimental/técnico original, no LaTeX localizado.

[Ficha de procedencia de la versión](VERSION.md) · [Volver al perfil científico](../../README.md)
