"""Ejecuta los verificadores seleccionados sobre copias de los paquetes científicos."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

PROJECTS = Path(__file__).resolve().parents[1] / "proyectos"


def run(folder, script, *args):
    subprocess.run(
        [sys.executable, "-B", script, *args],
        cwd=folder,
        env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONOPTIMIZE": "0"},
        check=True,
    )


def compare(actual, reference, *, ignore_python_version=False):
    current = json.loads(actual.read_bytes())
    expected = json.loads(reference.read_bytes())
    if ignore_python_version:
        current.pop("python")
        expected.pop("python")
    if current != expected:
        raise ValueError(f"La salida difiere de {reference.name}")
    print(f"Coincide con la referencia: {reference.name}", flush=True)


def main():
    with TemporaryDirectory() as temp:
        work = Path(temp)
        original = PROJECTS / "beta-binomial-mle/principal"
        beta = work / "beta"
        shutil.copytree(original, beta)
        for script, output in [
            ("verificar_beta_binomial.py", "certificados_resultados.json"),
            ("verificar_existencia_unicidad.py", "estadistica_certificates.json"),
            ("algebra_certificates.py", None),
            ("verificar_monodromia.py", "certificados_monodromia.json"),
        ]:
            if output:
                (beta / output).unlink()
            run(beta, script)
            if output:
                compare(beta / output, original / output)

        original = PROJECTS / "negative-binomial-mle/verificacion_obstruccion"
        result = work / "binomial_negativa.json"
        run(original, "verificacion_emv.py", "--dps", "80", "--salida", str(result))
        compare(result, original / "resultados.json")

        original = PROJECTS / "distance-profile-dynamics/principal"
        distances = work / "distancias"
        shutil.copytree(original, distances)
        expected = Path("resultados/verificacion_exacta.json")
        (distances / expected).unlink()
        run(distances, "experiments/verificar_certificado_exacto.py")
        compare(distances / expected, original / expected)

        polygon = PROJECTS / "nested-polygon-orbits/principal/src/content/articles/geometria-dinamica/code"
        run(polygon, "verification.py")
        run(PROJECTS / "nested-polygon-orbits/revision", "verificar_espectro.py")

        run(PROJECTS / "beta-binomial-mle/revision", "verificar_comparacion.py")
        run(PROJECTS / "beta-binomial-mle/revision", "verificar_quintica.py")
        run(PROJECTS / "beta-binomial-mle/revision", "verificar_simetria_frontera.py")
        run(PROJECTS / "beta-binomial-mle/revision", "verificar_grado_general.py")
        run(PROJECTS / "beta-binomial-mle/revision", "verificar_orbita_18.py")
        run(PROJECTS / "beta-binomial-mle/revision", "verificar_grupos_simétricos.py")
        run(PROJECTS / "negative-binomial-mle/revision", "verificar_continuacion.py")
        run(PROJECTS / "negative-binomial-mle/revision", "verificar_ramificacion.py")
        run(PROJECTS / "negative-binomial-mle/revision", "verificar_extremos.py")
        run(PROJECTS / "negative-binomial-mle/revision", "verificar_frontera.py")
        run(PROJECTS / "negative-binomial-mle/revision", "verificar_fase_y_colas.py")
        run(PROJECTS / "distance-profile-dynamics/revision", "verificar_tabla.py")
        run(PROJECTS / "distance-profile-dynamics/revision", "verificar_replicacion.py")
        run(PROJECTS / "distance-profile-dynamics/revision", "verificar_limites.py")
        run(PROJECTS / "valuation-anchoring/revision", "verificar_tablas.py")
        run(PROJECTS / "valuation-anchoring/revision", "verificar_edicion_julio.py")
        run(PROJECTS / "valuation-anchoring/revision", "verificar_descenso_ramificado.py")
        run(PROJECTS / "valuation-anchoring/revision", "verificar_discrepancia.py")
        run(PROJECTS / "valuation-anchoring/revision", "verificar_momento_mixto.py")
        run(PROJECTS / "parity-resonance/revision", "verificar_signos.py")
        run(PROJECTS / "daoi-independence/revision", "verificar_daoi.py")
        run(PROJECTS / "daoi-independence/revision", "verificar_optimo.py")
        run(PROJECTS / "daoi-independence/revision", "verificar_serie.py")

        closure = PROJECTS / "certified-integration-closure"
        checks = closure / "principal/anc"
        result = work / "cierre.json"
        run(checks, "verify.py", "--output", str(result))
        compare(result, checks / "verification.json", ignore_python_version=True)
        run(closure / "revision", "verificar_cierre.py")
        run(PROJECTS / "galileo-dynamics/revision", "verificar_galileo.py")
        run(PROJECTS / "galileo-dynamics/revision", "verificar_historia.py")
        run(PROJECTS / "inert-rigidity/revision", "verificar_rigidez.py", "--completo")
        run(PROJECTS / "inert-rigidity/revision", "verificar_criba_parabolica.py")
        run(PROJECTS / "inert-rigidity/revision", "verificar_normas.py")
        run(PROJECTS / "inert-rigidity/revision", "verificar_ley_inerte.py")
        run(PROJECTS / "geometry-of-means/revision", "verificar_medias.py")
        run(PROJECTS / "geometry-of-means/revision", "verificar_momentos.py")
        run(PROJECTS / "polar-tower-of-means/revision", "verificar_torre.py")
        run(PROJECTS / "polar-tower-of-means/revision", "verificar_platonicos.py")
        run(PROJECTS / "polar-tower-of-means/revision", "verificar_cuaternas.py")
        run(PROJECTS / "spectral-sieve-constants/revision", "verificar_criba.py")
        run(PROJECTS / "spectral-sieve-constants/revision", "verificar_radios.py")
        run(PROJECTS / "self-gravitating-rotators/revision", "verificar_rotadores.py")
        run(PROJECTS / "neo-orbital-uncertainty/revision", "verificar_protocolo.py")
        run(PROJECTS / "gaia-distance-profile-validation/revision", "verificar_gaia.py")
        run(PROJECTS / "gaia-distance-profile-validation/revision", "verificar_prediccion.py")
        run(PROJECTS / "ecological-network-dynamics/revision", "verificar_transferencia.py")
        run(PROJECTS / "ecological-network-dynamics/revision", "verificar_aquanet.py")
        run(PROJECTS / "ecological-network-dynamics/revision", "verificar_componentes.py")
        run(PROJECTS / "ecological-network-dynamics/revision", "verificar_arroyos.py")
        run(PROJECTS / "kendall-shape-dynamics/revision", "verificar_formas.py")
        run(PROJECTS / "tautochrone-spirals/revision", "verificar_tautocronas.py")
        run(PROJECTS / "prime-polygon-geometry/revision", "verificar_areas.py")
        run(PROJECTS / "residual-scale-calculus/revision", "verificar_escalas.py")
        run(PROJECTS / "histonumbers/revision", "verificar_linajes.py")
        run(PROJECTS / "histonumbers/revision", "recalcular_errores.py", "--cotas")
        run(PROJECTS / "polygonal-geometric-dynamics/revision", "verificar_poligonos.py")
        run(PROJECTS.parent / "complementarios/galois-theory/revision", "verificar_galois.py")
        run(PROJECTS.parent / "complementarios/stellar-evolution/revision", "verificar_estrellas.py")
        run(PROJECTS.parent / "complementarios/public-medicine-colombia/revision", "verificar_medicina.py")
        run(PROJECTS.parent / "complementarios/intracellular-transport/revision", "verificar_difusion.py")
        run(PROJECTS.parent / "complementarios/trazo-board-protocol/revision", "verificar_trazo.py")
        run(PROJECTS.parent / "complementarios/baloto-audit/revision", "verificar_baloto.py")


if __name__ == "__main__":
    main()
