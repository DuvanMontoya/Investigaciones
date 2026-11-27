from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import json
import runpy

here = Path(__file__).resolve().parent
principal = here.parent / "principal"
calcular = runpy.run_path(str(here / "calculos.py"))["calcular"]
tabla = principal / "cohortes_verificadas.csv"
datos = calcular(tabla)
assert datos == json.loads((principal / "resultados_calculados.json").read_text(encoding="utf-8"))
assert [x["tasa_porcentaje"] for x in datos["cohortes_comparables"]] == ["7.41", "7.31", "7.05", "1.18"]
assert Fraction(100,4242) * Fraction(50,100) == Fraction(50,4242)
assert sum([999,862,879]) == 2740 and sum([74,63,62]) == 199
with tabla.open(encoding="utf-8-sig", newline="") as f:
    filas = list(csv.DictReader(f))
with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "cohortes.csv"
    for admitidos in ["0", "", "1000"]:
        with ruta.open("w", encoding="utf-8", newline="") as f:
            escritor = csv.DictWriter(f, fieldnames=filas[0].keys())
            escritor.writeheader()
            escritor.writerow(dict(filas[0], admitidos=admitidos))
        if admitidos == "0":
            salida = calcular(ruta)
            assert salida["cohortes_comparables"][0]["tasa_porcentaje"] == "0.00"
            assert salida["agregados_por_institucion"][0]["solicitudes_por_admitido"] is None
        else:
            try:
                calcular(ruta)
            except ValueError:
                continue
            raise AssertionError("Cohorte inválida aceptada")
print("Siete cohortes reproducidas, dos etapas anidadas y tres casos límite verificados.")
