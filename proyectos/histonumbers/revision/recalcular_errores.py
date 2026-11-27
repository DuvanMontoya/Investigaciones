"""Reevalúa los árboles en binary64 frente a un objetivo calculado en racionales."""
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


def rms(y, exact_targets):
    # Identical output arrays recur across algebraically distinct trees.
    errors=[float(Fraction.from_float(float(v))-target) for v,target in zip(y,exact_targets)]
    return math.hypot(*errors)/math.sqrt(len(errors))


def recalculate():
    for fn in sorted((HERE.parent/"originales").rglob("linajes.csv.gz")):
        seed=json.loads((fn.parent/"resumen.json").read_bytes())["seed"]
        lines=(fn.parent/"puntos_test.txt").read_text().splitlines()
        inputs=np.array([float(re.fullmatch(r"np\.float64\(([^)]+)\)",v)[1]) for v in lines])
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


if __name__=="__main__":
    for seed,count,change in recalculate():
        print(seed,count,f"{change:.10g}")
