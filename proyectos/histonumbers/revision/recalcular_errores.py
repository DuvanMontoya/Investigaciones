"""Reevalúa los árboles y comprueba cotas binary64 frente al objetivo racional."""
import argparse
import ast
import csv
import gzip
import json
import math
import operator
import re
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE=Path(__file__).resolve().parent
OPS={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv}


def evaluate(node,x):
    if isinstance(node,ast.Name) and node.id=="x":
        return x
    if isinstance(node,ast.Constant) and type(node.value) is int:
        return np.float64(node.value)
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):
        return -evaluate(node.operand,x)
    if isinstance(node,ast.BinOp) and type(node.op) in OPS:
        return OPS[type(node.op)](evaluate(node.left,x),evaluate(node.right,x))
    raise ValueError("Nodo inesperado")



def upward(value):
    return np.nextafter(value, np.inf)


def evaluate_bound(node, inputs):
    """Valor, cota absoluta y fragilidad lineal con valores de nodo binary64."""
    if isinstance(node, ast.Name) and node.id == "x":
        return inputs, np.float64(0), np.float64(0)
    if isinstance(node, ast.Constant) and type(node.value) is int:
        value = np.float64(node.value)
        if int(value) != node.value:
            raise ValueError("Constante inicial no representable exactamente")
        return value, np.float64(0), np.float64(0)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        value, bound, linear = evaluate_bound(node.operand, inputs)
        return -value, bound, linear
    if not isinstance(node, ast.BinOp) or type(node.op) not in OPS:
        raise ValueError("Nodo inesperado")

    a, ea, ra = evaluate_bound(node.left, inputs)
    b, eb, rb = evaluate_bound(node.right, inputs)
    op = type(node.op)
    value = OPS[op](a, b)
    magnitude = np.abs(value)
    gap = upward(magnitude)-magnitude
    local = upward(gap*np.float64(0.5))
    linear_local = np.ldexp(magnitude, -53)
    if op in (ast.Add, ast.Sub):
        propagated = upward(ea+eb)
        linear = ra+rb
    elif op is ast.Mult:
        propagated = upward(upward(upward(np.abs(a)*eb)+upward(np.abs(b)*ea))
                            +upward(ea*eb))
        linear = np.abs(a)*rb+np.abs(b)*ra
    else:
        abs_b = np.abs(b)
        lower = np.nextafter(abs_b-eb, -np.inf)
        if np.any(lower <= 0):
            raise ArithmeticError("La cota del denominador contiene cero")
        numerator = upward(ea+upward(upward(magnitude+local)*eb))
        propagated = upward(numerator/lower)
        linear = (ra+magnitude*rb)/abs_b
    return value, upward(local+propagated), linear+linear_local


def exact_upper_errors(values, targets):
    ceilings = []
    for val, target in zip(values, targets):
        delta = abs(Fraction.from_float(float(val))-target)
        nearest = float(delta)
        if Fraction.from_float(nearest) < delta:
            nearest = math.nextafter(nearest, math.inf)
        ceilings.append(nearest)
    return np.array(ceilings)


def check_subnormal_example():
    x = np.float64(2.0**-52)
    scale = 2**1023
    expression = f"(x-1)*(x+1) + 1024*((x/{scale})*{scale}-x)"
    rational_x = Fraction.from_float(float(x))
    exact = rational_x**2-1
    exact_linear = (4*abs(exact)+2*1024*rational_x)/2**53
    with np.errstate(over="raise", invalid="raise", divide="raise", under="ignore"):
        out, bound, linear = evaluate_bound(ast.parse(expression, mode="eval").body, np.array([x]))
    comparison = exact_upper_errors(out, [exact])[0]
    assert out[0] == -1-2.0**-42
    assert abs(Fraction.from_float(float(out[0]))-exact) == Fraction(1, 2**42)+Fraction(1, 2**104)
    assert Fraction(1, 2**42)+Fraction(1, 2**104) > 500*exact_linear
    assert comparison > 500*linear[0]
    assert comparison <= bound[0]


def certify():
    check_subnormal_example()
    for fn in sorted((HERE.parent/"originales").rglob("linajes.csv.gz")):
        seed = json.loads((fn.parent/"resumen.json").read_bytes())["seed"]
        inputs = read_inputs(fn.parent)
        targets = [Fraction.from_float(float(x))**2-1 for x in inputs]
        exact = {}
        ratios = []
        points = misses = 0
        with gzip.open(fn, "rt", encoding="utf-8") as handle:
            with np.errstate(over="raise", invalid="raise", divide="raise", under="ignore"):
                for row in csv.DictReader(handle):
                    node = ast.parse(row["expresion"], mode="eval").body
                    result, bound, linear = evaluate_bound(node, inputs)
                    encoded = result.tobytes()
                    if encoded not in exact:
                        exact[encoded] = exact_upper_errors(result, targets)
                    errors = exact[encoded]
                    assert np.all(np.isfinite(bound)) and np.all(errors <= bound), (seed, row["id"])
                    assert np.all(np.isfinite(linear))
                    points += len(errors)
                    misses += np.count_nonzero(errors > linear)
                    ratios.append(np.linalg.norm(bound)/np.linalg.norm(errors))
        assert len(ratios) == 10000 and points == 880000
        assert len(exact) == {2026:322, 2027:235, 2028:231}[seed]
        yield seed, points, misses, float(np.median(ratios)), float(max(ratios))


def rms(y, exact_targets):
    # Identical output arrays recur across algebraically distinct trees.
    errors=[float(Fraction.from_float(float(v))-target) for v,target in zip(y,exact_targets)]
    return math.hypot(*errors)/math.sqrt(len(errors))


def read_inputs(folder):
    lines = (folder/"puntos_test.txt").read_text().splitlines()
    return np.array([float(re.fullmatch(r"np\.float64\(([^)]+)\)", line)[1]) for line in lines])


def recalculate():
    for fn in sorted((HERE.parent/"originales").rglob("linajes.csv.gz")):
        seed=json.loads((fn.parent/"resumen.json").read_bytes())["seed"]
        inputs = read_inputs(fn.parent)
        targets=[Fraction.from_float(float(x))**2-1 for x in inputs]
        cache={}
        max_change=0
        with gzip.open(fn,"rt",encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                pred=evaluate(ast.parse(row["expresion"],mode="eval").body,inputs)
                key=pred.tobytes()
                if key not in cache:
                    cache[key]=rms(pred,targets)
                observed=float(row["error_test_rms"])
                max_change=max(max_change,abs(cache[key]-observed)/observed)
        yield seed,len(cache),max_change


if __name__ == "__main__":
    command = argparse.ArgumentParser(description=__doc__)
    command.add_argument("--cotas", action="store_true", help="Comprueba las cotas puntuales de binary64")
    if command.parse_args().cotas:
        for seed, points, misses, median, maximum in certify():
            print(seed, points, misses, f"{median:.3f}", f"{maximum:.3f}", flush=True)
    else:
        for seed, count, change in recalculate():
            print(seed, count, f"{change:.10g}")
