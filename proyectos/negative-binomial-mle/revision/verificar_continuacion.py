"""Certificados de la continuación sobre el EMV binomial negativo."""
from fractions import Fraction as F
import sympy as sp


def score_bounds(r):
    mu = F(2, 3)
    x = mu / r
    z = x / (2 + x)
    lower_log = 2 * sum(z**(2*j + 1) / (2*j + 1) for j in range(60))
    tail = 2 * z**121 / (121 * (1 - z*z))
    rational = mu/(2*r) + mu/(2*(r + 1))
    return rational - lower_log - tail, rational - lower_log


def main():
    u, mu, theta = sp.symbols("u mu theta", positive=True)
    h = theta*u + (1-theta)*mu*u/(mu+u) - sp.log(1+u)
    p = theta*u**2 + (2*theta*mu + theta - 1)*u + mu*(mu - 2*(1-theta))
    assert sp.factor(sp.diff(h, u)*(1+u)*(mu+u)**2 - u*p) == 0
    assert sp.factor(sp.diff(h, mu)*(mu+u)**2 - (1-theta)*u**2) == 0
    lower = F("0.73613089542402800093671959563895")
    upper = F("0.73613089542402800093671959563896")
    assert upper - lower == F(1, 10**32)
    assert score_bounds(lower)[0] > 0 and score_bounds(upper)[1] < 0
    print("Derivadas exactas y encierro racional de anchura 10^-32 verificados.")


if __name__ == "__main__":
    main()
