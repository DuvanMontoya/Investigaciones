#!/usr/bin/env python3
"""Reproduce los cálculos del informe; no estima probabilidades personales.

Uso:
    python calculos.py
    python calculos.py --salida resultados_calculados.json

Lee únicamente los CSV del paquete. No descarga datos ni completa faltantes.
Python 3.10 o posterior; no necesita paquetes de terceros.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Any

BASE = Path(__file__).resolve().parents[1] / "principal"
TIPO_COMPARABLE = "inscritos_a_admitidos_programa"


def numero(valor: str, campo: str, fila: int) -> int | None:
    if not valor.strip():
        return None
    try:
        n = int(valor)
    except ValueError as exc:
        raise ValueError(f"Fila {fila}, {campo}: se esperaba un entero o vacío.") from exc
    if n < 0:
        raise ValueError(f"Fila {fila}, {campo}: no se admiten negativos.")
    return n


def cociente(a: int, b: int, escala: int = 1) -> str:
    if b <= 0:
        raise ValueError("El denominador debe ser positivo.")
    resultado = Decimal(a) * escala / Decimal(b)
    return str(resultado.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def calcular(ruta: Path) -> dict[str, Any]:
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encuentra la base: {ruta}")
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        requeridos = {"institucion", "periodo", "tipo", "inscritos", "admitidos",
                      "cupos", "denominador_condicional", "fuente"}
        if not requeridos.issubset(set(lector.fieldnames or [])):
            raise ValueError("El CSV no contiene todas las columnas requeridas.")
        filas = list(lector)
    resultados: dict[str, Any] = {
        "advertencia": "Tasas descriptivas, no probabilidades personales ni ranking nacional.",
        "cohortes_comparables": [], "agregados_por_institucion": [],
        "etapas_condicionales": [], "datos_sin_denominador_completo": []
    }
    grupos: dict[str, list[tuple[int, int, str]]] = defaultdict(list)
    claves: set[tuple[str, str, str]] = set()
    for nfila, fila in enumerate(filas, start=2):
        clave = (fila["institucion"], fila["periodo"], fila["tipo"])
        if clave in claves:
            raise ValueError(f"Registro duplicado en fila {nfila}: {clave}")
        claves.add(clave)
        valores = {c: numero(fila[c], c, nfila) for c in (
            "inscritos", "admitidos", "cupos", "denominador_condicional")}
        i, a = valores["inscritos"], valores["admitidos"]
        base = {"institucion": fila["institucion"], "periodo": fila["periodo"],
                "fuente": fila["fuente"], "tipo": fila["tipo"]}
        if fila["tipo"] == TIPO_COMPARABLE:
            if i is None or a is None or i <= 0:
                raise ValueError(f"Fila {nfila}: se requieren inscritos positivos y un conteo de admitidos.")
            if a > i:
                raise ValueError(f"Fila {nfila}: admitidos mayores que inscritos; revisar poblaciones.")
            base.update(inscritos=i, admitidos=a, tasa_porcentaje=cociente(a, i, 100),
                        solicitudes_por_admitido=cociente(i, a) if a else None)
            resultados["cohortes_comparables"].append(base)
            grupos[fila["institucion"]].append((i, a, fila["periodo"]))
        elif fila["tipo"] in ("cupos_frente_a_convocados_examen",
                               "admitidos_entre_finalizadores_premedico"):
            d = valores["denominador_condicional"]
            n = valores["cupos"] if fila["tipo"].startswith("cupos_") else a
            if d is None or n is None or d <= 0:
                raise ValueError(f"Fila {nfila}: faltan cantidades para el cociente condicional.")
            if "finalizadores" in fila["tipo"] and n > d:
                raise ValueError(f"Fila {nfila}: admitidos superiores a finalizadores.")
            base.update(numerador=n, denominador=d, cociente_porcentaje=cociente(n, d, 100),
                        comparable_con_tasa_desde_inscripcion=False)
            if "premedico" in fila["tipo"]:
                base["advertencia"] = ("La fuente dice admisión a la Facultad de Medicina y "
                    "Ciencias de la Salud, sin desagregar por programa. No acredita A/I de Medicina.")
            resultados["etapas_condicionales"].append(base)
        elif fila["tipo"] == "solo_inscritos":
            if i is None or a is not None:
                raise ValueError(f"Fila {nfila}: se requieren inscritos conocidos y admitidos ausentes.")
            base.update(inscritos=i, tasa_porcentaje=None)
            resultados["datos_sin_denominador_completo"].append(base)
        else:
            raise ValueError(f"Tipo no reconocido en fila {nfila}: {fila['tipo']}")
    for institucion, pares in grupos.items():
        total_i = sum(i for i, a, periodo in pares)
        total_a = sum(a for i, a, periodo in pares)
        t = len(pares)
        resultados["agregados_por_institucion"].append({
            "institucion": institucion, "periodos": [p[2] for p in pares],
            "numero_cohortes": t, "inscritos_totales": total_i,
            "admitidos_totales": total_a, "promedio_inscritos": cociente(total_i, t),
            "promedio_admitidos": cociente(total_a, t),
            "tasa_agrupada_porcentaje": cociente(total_a, total_i, 100),
            "solicitudes_por_admitido": cociente(total_i, total_a) if total_a else None,
            "promedio_multianual": t > 1
        })
    return resultados


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datos", type=Path, default=BASE / "cohortes_verificadas.csv")
    parser.add_argument("--salida", type=Path, help="Archivo JSON opcional para guardar los resultados.")
    args = parser.parse_args()
    try:
        resultado = calcular(args.datos)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Error: {exc}\n")
    contenido = json.dumps(resultado, ensure_ascii=False, indent=2)
    print(contenido)
    if args.salida:
        args.salida.write_text(contenido + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
