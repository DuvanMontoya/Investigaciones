"""Comprueba por formas cuadráticas el descenso y la partición de los momentos."""

from fractions import Fraction
from math import isqrt


RADIO_MAXIMO = 1024
CAMPOS = ((-4, 2), (-3, 3), (-7, 7), (-11, 11), (-19, 19),
          (-43, 43), (-67, 67), (-163, 163))


def tabla_de_normas(delta, limite):
    """Enumera 4n = z² + |delta| y² con la paridad de la base integral."""
    representado = bytearray(limite + 1)
    for y in range(isqrt(4 * limite // abs(delta)) + 1):
        termino = abs(delta) * y * y
        paridad = (delta * y) % 2
        for z in range(paridad, isqrt(4 * limite - termino) + 1, 2):
            representado[(z * z + termino) // 4] = 1
    return representado


def verificar(delta, primo):
    normas = tabla_de_normas(delta, RADIO_MAXIMO ** 2)
    cortes = [set()]
    for radio in range(1, RADIO_MAXIMO + 1):
        admitidos = {c for c in range(1, radio) if normas[radio ** 2 - c ** 2]}
        cortes.append(admitidos)
        if radio % primo == 0:
            assert admitidos == {primo * c for c in cortes[radio // primo]}, (delta, radio)
    if delta == -4:
        for base, esperados in ((1, set()), (5, {3, 4})):
            escala = 1
            while base * escala <= RADIO_MAXIMO:
                assert cortes[base * escala] == {escala * c for c in esperados}
                escala *= 2

    for orden in (1, 2):
        acumulados = [0]
        for admitidos in cortes[1:]:
            acumulados.append(acumulados[-1] + len(admitidos) ** orden)
        for techo in (127, 256, 997, RADIO_MAXIMO):
            potencia = 1
            while potencia <= techo:
                observado = sum(len(cortes[r]) ** orden
                                for r in range(potencia, techo + 1, potencia)
                                if r % (potencia * primo))
                predicho = acumulados[techo // potencia] - acumulados[techo // (potencia * primo)]
                assert observado == predicho, (delta, orden, techo, potencia)
                potencia *= primo
    inverso = Fraction(1, primo)
    factor = Fraction(4, 3) * (1 - inverso ** 2) ** 2 / ((1 - inverso) * (1 - inverso ** 3))
    assert factor == Fraction(4 * (primo + 1) ** 2, 3 * (primo ** 2 + primo + 1))
    if delta == -4:
        assert factor == Fraction(12, 7)


if __name__ == "__main__":
    for discriminante, p in CAMPOS:
        verificar(discriminante, p)
    print("Descenso y momentos verificados en ocho campos, para radios hasta 1024.")
