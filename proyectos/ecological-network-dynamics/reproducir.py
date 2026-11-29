"""Comprueba los originales y ejecuta los controles de las dos ediciones."""
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parent


def main():
    filas = (BASE / "ORIGINALES.sha256").read_text(encoding="utf8").splitlines()
    for fila in filas:
        huella, ruta = fila.split("  ", 1)
        if sha256((BASE / ruta).read_bytes()).hexdigest() != huella:
            raise ValueError(f"Huella histórica distinta en {ruta}")
    print(f"{len(filas)} archivos de origen cotejados.", flush=True)
    env = dict(os.environ, PYTHONIOENCODING="utf8", PYTHONOPTIMIZE="0", OPENBLAS_NUM_THREADS="1")
    with TemporaryDirectory() as temporal:
        for programa in ("verificar_transferencia.py", "verificar_aquanet.py", "verificar_componentes.py", "verificar_arroyos.py"):
            print(programa, flush=True)
            subprocess.run([sys.executable, "-B", str(BASE / "revision" / programa)],
                           cwd=temporal, env=env, check=True)
    print("Cuatro verificadores completados.")


if __name__ == "__main__":
    main()
