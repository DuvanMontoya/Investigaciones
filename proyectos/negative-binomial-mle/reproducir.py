"""Reproduce los controles de la continuación y comprueba las copias históricas."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parent


def run(archivo, *args):
    print(f"Ejecutando {archivo.name}", flush=True)
    entorno = dict(os.environ, PYTHONOPTIMIZE="0", PYTHONIOENCODING="utf8")
    subprocess.run([sys.executable, "-B", str(archivo), *args], cwd=archivo.parent, env=entorno, check=True)


def main():
    for linea in (BASE / "ORIGINALES.sha256").read_text(encoding="utf8").splitlines():
        esperado, nombre = linea.split("  ", 1)
        if hashlib.sha256((BASE / nombre).read_bytes()).hexdigest() != esperado:
            raise ValueError(f"Huella histórica incorrecta en {nombre}")

    with TemporaryDirectory() as temporal:
        salida = Path(temporal) / "resultado.json"
        original = BASE / "verificacion_obstruccion"
        run(original / "verificacion_emv.py", "--dps", "80", "--salida", str(salida))
        if json.loads(salida.read_bytes()) != json.loads((original / "resultados.json").read_bytes()):
            raise ValueError("El JSON regenerado difiere de la referencia original")
    for nombre in ("verificar_continuacion.py", "verificar_ramificacion.py", "verificar_extremos.py",
                   "verificar_frontera.py", "verificar_fase_y_colas.py"):
        run(BASE / "revision" / nombre)
    print("Seis verificadores completados, huellas históricas y certificado JSON cotejados.")


if __name__ == "__main__":
    main()
