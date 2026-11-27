"""Histonúmeros: árboles aritméticos, evaluación y fragilidad de primer orden.

Los árboles preservan orden y multiplicidad de las operaciones. Las constantes
son enteros exactamente representables en float64 en el experimento.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import Union
import numpy as np

Scalar = Union[int, 'H']
U64 = 2.0 ** -53


@dataclass(frozen=True, slots=True)
class H:
    op: str
    children: tuple['H', ...] = ()
    literal: int | None = None

    @staticmethod
    def var() -> 'H':
        return H('x')

    @staticmethod
    def const(k: int) -> 'H':
        if not isinstance(k, int):
            raise TypeError('Las constantes iniciales deben ser enteras.')
        return H('const', literal=k)

    @staticmethod
    def _as_h(y: Scalar) -> 'H':
        return y if isinstance(y, H) else H.const(y)

    def _binary(self, name: str, other: Scalar) -> 'H':
        return H(name, (self, H._as_h(other)))

    def __add__(self, other: Scalar) -> 'H':
        return self._binary('+', other)

    def __radd__(self, other: Scalar) -> 'H':
        return H._as_h(other) + self

    def __sub__(self, other: Scalar) -> 'H':
        return self._binary('-', other)

    def __rsub__(self, other: Scalar) -> 'H':
        return H._as_h(other) - self

    def __mul__(self, other: Scalar) -> 'H':
        return self._binary('*', other)

    def __rmul__(self, other: Scalar) -> 'H':
        return H._as_h(other) * self

    def __truediv__(self, other: Scalar) -> 'H':
        return self._binary('/', other)

    def __rtruediv__(self, other: Scalar) -> 'H':
        return H._as_h(other) / self

    def exact(self, x: Fraction) -> Fraction:
        if self.op == 'x':
            return x
        if self.op == 'const':
            return Fraction(self.literal)
        a, b = (ch.exact(x) for ch in self.children)
        if self.op == '+': return a + b
        if self.op == '-': return a - b
        if self.op == '*': return a * b
        if self.op == '/': return a / b
        raise ValueError(self.op)

    def eval64(self, x: np.ndarray) -> np.ndarray:
        x = np.asarray(x, dtype=np.float64)
        if self.op == 'x': return x
        if self.op == 'const': return np.full_like(x, float(self.literal))
        a, b = (ch.eval64(x) for ch in self.children)
        with np.errstate(all='ignore'):
            if self.op == '+': return a + b
            if self.op == '-': return a - b
            if self.op == '*': return a * b
            if self.op == '/': return a / b
        raise ValueError(self.op)

    def size(self) -> int:
        return 1 + sum(t.size() for t in self.children)

    def operation_count(self) -> int:
        return int(self.op in ('+', '-', '*', '/')) + sum(t.operation_count() for t in self.children)

    def render(self) -> str:
        if self.op == 'x': return 'x'
        if self.op == 'const': return str(self.literal)
        a, b = self.children
        return f'({a.render()} {self.op} {b.render()})'

    def fragility(self, x: np.ndarray) -> np.ndarray:
        """R(G,x) = u sum_{nodo operacion k} |adjunto_k * valor_k|.

        Usa np.longdouble para los valores de referencia (sin prometer exactitud).
        Adjunto = sensibilidad de la salida exacta a perturbación absoluta en el
        resultado del nodo. Los términos relativos son |adjunto * valor del nodo|.
        Es una estimación lineal, no una cota rigurosa de errores acumulados.
        """
        xx = np.asarray(x, dtype=np.longdouble)
        records: list[tuple[str, tuple[int, ...], np.ndarray]] = []

        def forward(t: H) -> int:
            chids = tuple(forward(ch) for ch in t.children)
            if t.op == 'x':
                z = xx
            elif t.op == 'const':
                z = np.full(xx.shape, np.longdouble(t.literal), dtype=np.longdouble)
            else:
                a, b = (records[k][2] for k in chids)
                with np.errstate(all='ignore'):
                    if t.op == '+': z = a + b
                    elif t.op == '-': z = a - b
                    elif t.op == '*': z = a * b
                    elif t.op == '/': z = a / b
                    else: raise ValueError(t.op)
            records.append((t.op, chids, z))
            return len(records) - 1

        root_id = forward(self)
        adj = [np.zeros(xx.shape, dtype=np.longdouble) for _ in records]
        adj[root_id][:] = 1
        R = np.zeros(xx.shape, dtype=np.longdouble)

        for k in range(len(records) - 1, -1, -1):
            op, ids, z = records[k]
            if op not in ('+', '-', '*', '/'):
                continue
            aidx, bidx = ids
            a = records[aidx][2]
            b = records[bidx][2]
            da = adj[k]
            R += np.abs(da * z)
            with np.errstate(all='ignore'):
                if op == '+':
                    adj[aidx] += da
                    adj[bidx] += da
                elif op == '-':
                    adj[aidx] += da
                    adj[bidx] -= da
                elif op == '*':
                    adj[aidx] += da * b
                    adj[bidx] += da * a
                else:  # '/'
                    adj[aidx] += da / b
                    adj[bidx] -= da * a / (b*b)
        return np.asarray(R * np.longdouble(U64), dtype=np.float64)


def distance(y1: np.ndarray, y2: np.ndarray) -> float:
    """Pseudodistancia d_mu empírica, mu uniforme en los puntos dados."""
    d = np.asarray(y1, dtype=np.longdouble) - np.asarray(y2, dtype=np.longdouble)
    return float(np.sqrt(np.mean(d * d)))
