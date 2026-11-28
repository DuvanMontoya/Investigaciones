"""Comprueba los originales y reproduce las cinco verificaciones de la edición."""
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parent
PROGRAMAS = (
    "verificar_momento_mixto.py",
    "verificar_tablas.py",
    "verificar_descenso_ramificado.py",
    "verificar_discrepancia.py",
    "verificar_edicion_julio.py",
)


def main():
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONOPTIMIZE="0")
    registros = (ROOT / "ORIGINALES.sha256").read_text(encoding="utf-8").splitlines()
    for fila in registros:
        huella, nombre = fila.split("  ", 1)
        if sha256((ROOT / nombre).read_bytes()).hexdigest() != huella:
            raise ValueError(f"Huella histórica distinta en {nombre}")
    print(f"{len(registros)} archivos de origen cotejados.", flush=True)
    with TemporaryDirectory() as tmp:
        for nombre in PROGRAMAS:
            print(f"Ejecutando {nombre}", flush=True)
            subprocess.run([sys.executable, "-B", str(ROOT / "revision" / nombre)],
                           cwd=tmp, env=env, check=True)
    print("Cinco controles completados.")


if __name__ == "__main__":
    main()
