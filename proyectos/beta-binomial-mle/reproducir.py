"""Reproduce los certificados en una carpeta temporal y conserva el paquete recibido."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parent
RESULTADOS = {
    "verificar_beta_binomial.py": "certificados_resultados.json",
    "verificar_existencia_unicidad.py": "estadistica_certificates.json",
    "algebra_certificates.py": None,
    "verificar_monodromia.py": "certificados_monodromia.json",
}
REVISION = (
    "verificar_quintica.py", "verificar_simetria_frontera.py",
    "verificar_grado_general.py", "verificar_orbita_18.py",
    "verificar_grupos_simétricos.py", "verificar_comparacion.py",
)


def ejecutar(carpeta, programa):
    print(f"Ejecutando {programa}", flush=True)
    entorno = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONOPTIMIZE="0")
    subprocess.run([sys.executable, "-B", programa], cwd=carpeta, env=entorno, check=True)


def main():
    origen = BASE / "principal"
    for fila in (origen / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        huella, nombre = fila.split(maxsplit=1)
        if hashlib.sha256((origen / nombre).read_bytes()).hexdigest() != huella:
            raise ValueError(f"La huella de {nombre} difiere de la archivada")
    with TemporaryDirectory() as temporal:
        copia = Path(temporal) / "principal"
        shutil.copytree(origen, copia)
        revision = Path(temporal) / "revision"
        shutil.copytree(BASE / "revision", revision)
        for programa, resultado in RESULTADOS.items():
            if resultado:
                (copia / resultado).unlink()
            ejecutar(copia, programa)
            if resultado:
                if json.loads((copia / resultado).read_bytes()) != json.loads((origen / resultado).read_bytes()):
                    raise ValueError(f"Discrepancia con la referencia {resultado}")
                print(f"Certificado regenerado y cotejado: {resultado}", flush=True)
        for programa in REVISION:
            ejecutar(revision, programa)
    print("Diez verificadores superados y tres certificados JSON reproducidos.", flush=True)


if __name__ == "__main__":
    main()
