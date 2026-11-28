"""Verificación de las huellas de origen y de los tres controles de la torre polar."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent


def main():
    filas = (ROOT / "ORIGINALES.sha256").read_text(encoding="utf8").splitlines()
    for fila in filas:
        huella, ruta = fila.split("  ", 1)
        if hashlib.sha256((ROOT / ruta).read_bytes()).hexdigest() != huella:
            raise ValueError(f"No coincide la huella de {ruta}")
    print(f"{len(filas)} archivos de origen cotejados.", flush=True)
    env = dict(os.environ, PYTHONIOENCODING="utf8", PYTHONOPTIMIZE="0")
    with TemporaryDirectory() as temporal:
        for nombre in ("verificar_torre.py", "verificar_platonicos.py", "verificar_cuaternas.py"):
            subprocess.run([sys.executable, "-B", str(ROOT / "revision" / nombre)],
                           cwd=temporal, env=env, check=True)
    print("Tres verificadores completados.")


if __name__ == "__main__":
    main()
