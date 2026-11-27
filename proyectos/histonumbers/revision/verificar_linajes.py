"""Comprueba los polinomios exactos y calcula correlaciones por familia con empates."""
import ast
import csv
import gzip
import json
import statistics
from fractions import Fraction
from functools import lru_cache
from itertools import groupby
from pathlib import Path


HERE=Path(__file__).resolve().parent


def trim(coeffs):
    while len(coeffs)>1 and not coeffs[-1]:
        coeffs.pop()
    return tuple(coeffs)


def polynomial(node):
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return (Fraction(node.value),)
    if isinstance(node, ast.Name) and node.id=="x":
        return (0,1)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op,ast.USub):
        return tuple(-a for a in polynomial(node.operand))
    assert isinstance(node,ast.BinOp)
    a,b=polynomial(node.left),polynomial(node.right)
    if isinstance(node.op,(ast.Add,ast.Sub)):
        sign=1 if isinstance(node.op,ast.Add) else -1
        co=[0]*max(len(a),len(b))
        for i,c in enumerate(a):co[i]+=c
        for i,c in enumerate(b):co[i]+=sign*c
        return trim(co)
    if isinstance(node.op,ast.Mult):
        co=[0]*(len(a)+len(b)-1)
        for i,c in enumerate(a):
            for j,v in enumerate(b):co[i+j]+=c*v
        return trim(co)
    assert isinstance(node.op,ast.Div)
    # Only these real-root-free divisors are used by the generator.
    assert (len(b)==1 and b[0]) or b==(1,0,1)
    rem=list(a)
    quotient=[Fraction(0)]*max(1,len(a)-len(b)+1)
    for shift in reversed(range(len(a)-len(b)+1)):
        quotient[shift]=Fraction(rem[shift+len(b)-1])/b[-1]
        for i,v in enumerate(b):rem[shift+i]-=quotient[shift]*v
    assert not any(rem)
    return trim(quotient)


@lru_cache(maxsize=None)
def check_expression(text):
    assert polynomial(ast.parse(text, mode="eval").body)==(-1,0,1)


def ranks(values):
    order=sorted(range(len(values)),key=values.__getitem__)
    answer=[0.0]*len(order)
    start=0
    for _,indices in groupby(order,key=values.__getitem__):
        group=list(indices)
        for j in group:answer[j]=start+(len(group)-1)/2
        start+=len(group)
    return answer


def study():
    sets=[]
    records=[]
    for fn in sorted((HERE.parent/"originales").rglob("linajes.csv.gz")):
        seed=json.loads((fn.parent/"resumen.json").read_bytes())["seed"]
        with gzip.open(fn,"rt",encoding="utf-8") as handle:
            data=list(csv.DictReader(handle))
        formulas={r["expresion"] for r in data}
        assert len(formulas)==len(data)==10000
        for term in formulas:check_expression(term)
        sets.append(formulas)
        for family in sorted({r["familia"] for r in data} | {"todas"}):
            selected=[r for r in data if family=="todas" or r["familia"]==family]
            y=ranks([float(r["error_test_rms"]) for r in selected])
            corr=[]
            for field in ("nodos","R_predicho_rms","d_ancla_rms"):
                x=ranks([float(r[field]) for r in selected])
                corr.append(f"{statistics.correlation(x,y):.8f}")
            records.append([str(seed),family,str(len(selected)),*corr])
    assert len(set.union(*sets))==27793 and len(set.intersection(*sets))==572
    return sorted(records)


if __name__=="__main__":
    with (HERE/"correlaciones.csv").open(encoding="utf-8",newline="") as f:
        assert list(csv.reader(f))[1:]==study()
    print("30 000 registros, 27 793 fórmulas distintas y 18 filas de correlaciones comprobados.")
