"""Comprueba los cruces por identificador, cuantización, agrupamiento y puntuaciones."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import mean
from urllib.request import urlopen


HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / "originales"
HI = ORIGINAL / "hiades/gaia_hyades"
PL = ORIGINAL / "pleyades/gaia_pleiades_hallazgo_v03"
JOURNAL = "https://content.cld.iop.org/journals/0067-0049/283/2/81/revision1/"
HASHES = {
    1: "fec55608b5be69753d3f1c1c59987aa6feb73dc51bc7b57777eb2a87a4b3d1c3",
    5: "eb17c518ac2eb293306b77dd65cc9a8719862c0a335a546f8ae91be7295a9405",
    6: "34cd8743d857cefd7feb6bcb3acf17a1fd5155fca70ed962fe849c92968410a1",
}


def rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def by_id(path):
    data = rows(path)
    index = {row["source_id"]: row for row in data}
    assert len(index) == len(data)
    return index


def check_journal(cross):
    tables = {}
    for i, fingerprint in HASHES.items():
        with urlopen(JOURNAL + f"apjsae4fbbt{i}_mrt.txt", timeout=40) as response:
            raw = response.read()
        assert hashlib.sha256(raw).hexdigest() == fingerprint
        tables[i] = [s for s in raw.decode().splitlines()
                     if s[:3].strip().isdigit() and s[3:4] == " " and s[4:5].strip()]
    targets = {s[39:58].strip(): s[:3].strip() for s in tables[1]}
    orbits = {i: {s[:3].strip() for s in tables[i]} for i in (5, 6)}
    for sid, row in cross.items():
        number = targets.get(sid, "")
        assert row["torres_id"] == number
        for i in (5, 6):
            assert row[f"tabla_{i}"] == (str(int(number in orbits[i])) if number else "")


def check_hyades(online):
    archived = by_id(HI / "catalogo_resultados.csv")
    exact = by_id(HERE / "gaia_source.csv")
    cross = by_id(HERE / "cruce_espectroscopico.csv")
    assert len(exact) == 150 and archived.keys() == exact.keys() == cross.keys()
    schema = json.loads((HI / "data/packed_schema.json").read_bytes())
    for i, field in enumerate(schema["fields"]):
        bound = (schema["max"][i]-schema["min"][i])/(2*65534)
        for sid, row in exact.items():
            old, new = archived[sid][field], row[field]
            assert bool(old) == bool(new)
            if new:
                assert abs(float(old)-float(new)) <= bound + 1e-14
    assert all((float(archived[k]["ruwe"])>1.4) == (float(v["ruwe"])>1.4) for k,v in exact.items())
    group = {k for k,r in archived.items() if r["operator_minority"] == "True"}
    assert group == set(sorted(archived, key=lambda k: float(archived[k]["score_radial_kinematics"]), reverse=True)[:27])
    for sample, n_targets, n_orbits in ((group,27,11), (set(exact)-group,116,20)):
        seen = [cross[k] for k in sample if cross[k]["torres_id"]]
        assert len(seen) == n_targets
        assert sum("1" in (r["tabla_5"], r["tabla_6"]) for r in seen) == n_orbits
    solutions = rows(HERE / "nss_two_body_orbit.csv")
    ids = {r["source_id"] for r in solutions}
    assert ids <= exact.keys() and (len(solutions),len(ids),len(group & ids)) == (16,15,4)
    if online:
        check_journal(cross)


def check_pleiades():
    data = by_id(HERE/"pleyades_grupos.csv")
    for g, expected in (("0",(112,44,14)), ("1",(207,19,1))):
        sample = [r for r in data.values() if r["grupo"]==g]
        assert (len(sample),sum(float(r["ruwe"])>1.4 for r in sample),
                sum(int(r["non_single_star"])>0 for r in sample)) == expected
    filtered = {k for k,r in data.items() if r["pasa_filtros"]=="1"}
    historical = set(by_id(PL/"candidatos_priorizados.csv"))
    assert len(filtered)==23 and len(historical)==5 and historical <= filtered
    scores = rows(HERE/"pleyades_validacion.csv")
    for name, expected in (("original_knn15",(0.753545,0.133054)), ("operador_knn15",(0.761450,0.123503))):
        scores_method = [r for r in scores if r["metodo"]==name]
        assert len({r["semilla"] for r in scores_method}) == len(scores_method) == 3
        for field, value in zip(("AUC","Brier"),expected):
            assert math.isclose(mean(float(r[field]) for r in scores_method),value,abs_tol=5e-7)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--cotejar-publicacion",action="store_true")
    check_hyades(parser.parse_args().cotejar_publicacion)
    check_pleiades()
    print("150 fuentes de Híades, cruce espectroscópico y 319 fuentes de Pléyades comprobados.")
