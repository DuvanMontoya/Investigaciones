"""Reproducción exacta con Python estándar. Los programas trabajan en copias temporales."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parent


def run(program):
    print(f"Ejecutando {program.name}", flush=True)
    env = dict(os.environ, PYTHONOPTIMIZE="0", PYTHONIOENCODING="utf8")
    subprocess.run([sys.executable,"-B",str(program)],cwd=program.parent,check=True,env=env)


def main():
    for line in (BASE/"ORIGINALES.sha256").read_text(encoding="utf8").splitlines():
        expected, name = line.split("  ",1)
        if hashlib.sha256((BASE/name).read_bytes()).hexdigest()!=expected:
            raise ValueError(f"No coincide la huella histórica de {name}")
    with TemporaryDirectory() as temp:
        root=Path(temp)
        for name in ("principal","revision"):
            shutil.copytree(BASE/name,root/name)
        path=Path("principal/resultados/verificacion_exacta.json")
        (root/path).unlink()
        run(root/"principal/experiments/verificar_certificado_exacto.py")
        if json.loads((root/path).read_bytes())!=json.loads((BASE/path).read_bytes()):
            raise ValueError("La salida del certificado difiere del archivo histórico")
        for name in ("verificar_tabla.py","verificar_replicacion.py","verificar_limites.py"):
            run(root/"revision"/name)
    print("Cuatro verificadores concluidos y certificado JSON regenerado.")


if __name__=="__main__":
    main()
