"""Predicción de RUWE alto con estrellas de referencia fijadas en el entrenamiento."""
import argparse
import csv
import hashlib
import io
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
ASTROMETRY = ("ra", "dec", "parallax", "pmra", "pmdec")
SEEDS = (20261020, 20261021, 20261022)
METHODS = ("prevalencia", "radio", "euclidea", "perfiles")
KINEMATICS = HERE / "pleyades_astrometria_pliegues.csv"
SCORES = HERE / "pleyades_prediccion_inductiva.csv"


def read(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def reconstruct_inputs(gaia, members):
    """La opción de cotejo utiliza el lector y el filtro científico originales."""
    from sklearn.model_selection import StratifiedKFold
    sys.path.insert(0, str(HERE.parent / "originales/pleyades/gaia_pleiades_hallazgo_v03"))
    from reproducir_gaia import load_catalog

    for path, fingerprint in ((gaia, "b2bcf8784c2c6a9217522f8b9d7f5dd28080ab8a"),
                              (members, "f615bd3887952b149cebea1c95bbf5dc70277cdc")):
        data = path.read_bytes()
        header = f"blob {len(data)}".encode() + bytes([0])
        assert hashlib.sha1(header + data).hexdigest() == fingerprint
    crossed = load_catalog(gaia, members)
    frame = crossed.loc[crossed["bp_rp"] <= 2].reset_index(drop=True)
    assert len(crossed) == 1143 and len(frame) == 319
    ids = frame["source_id"].astype(str).tolist()
    assert ids == [r["source_id"] for r in read(HERE / "pleyades_grupos.csv")]
    columns = ["source_id", *ASTROMETRY]
    for seed in SEEDS:
        folds = np.full(len(frame), -1)
        splitter = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
        for fold, (_, test) in enumerate(splitter.split(ids, frame["ruwe"] > 1.4)):
            folds[test] = fold
        name = f"pliegue_{seed}"
        frame[name] = folds
        columns.append(name)
    return list(csv.DictReader(io.StringIO(frame[columns].to_csv(index=False))))


def standardize(training, queries):
    def design(a):
        return np.column_stack((np.ones(len(a)),
                                (a[:, 0] - 56.6) * np.cos(np.deg2rad(24.11)),
                                a[:, 1] - 24.11, a[:, 2] - 7.41))

    beta = np.linalg.lstsq(design(training), training[:, 3:], rcond=None)[0]

    def coordinates(a):
        return np.column_stack((a[:, 2], a[:, 3:] - design(a) @ beta))

    coords = coordinates(training)
    q1, median, q3 = np.quantile(coords, [.25, .5, .75], axis=0)
    scale = np.where(q3 - q1 < 1e-12, 1.0, q3 - q1)
    return (coords - median) / scale, (coordinates(queries) - median) / scale


def euclidean(a, b):
    return np.linalg.norm(a[:, None, :] - b[None, :, :], axis=2)


def profiles(train_distances, distances_to_train):
    # En la fila del candidato j, la columna j aporta d(x,j) y se excluye.
    return np.stack([
        (np.abs(train_distances - query).sum(axis=1) - query) / (len(query) - 1)
        for query in distances_to_train
    ])


def nearest(labels, distances):
    indices = np.argsort(distances, axis=1, kind="stable")[:, :15]
    return (labels[indices].sum(axis=1) + .5) / 16


def scores(labels, predictions):
    margin = predictions[labels == 1, None] - predictions[labels == 0]
    auc = np.mean((margin > 0) + .5 * (margin == 0))
    return auc, np.mean((predictions - labels) ** 2)


def check_operator():
    training = np.array([[0., 0.], [1., 0.], [2., 1.], [1., 3.]])
    queries = np.array([[1., 1.], [8., 11.], [0., 0.]])
    all_rows = np.vstack((training, queries))
    train_dist = euclidean(training, training)
    cross_dist = euclidean(queries, training)
    observed = profiles(train_dist, cross_dist)
    for i, q in enumerate(queries):
        augmented = np.vstack((training, q))
        d = euclidean(augmented, augmented)
        for j in range(len(training)):
            direct = np.mean([abs(d[-1, k] - d[j, k]) for k in range(len(training)) if k != j])
            assert np.isclose(observed[i, j], direct)
        assert np.allclose(observed[i], profiles(train_dist, cross_dist[i:i+1])[0])
    assert np.all(observed <= cross_dist + 1e-12)
    # La detrendencia y las escalas de una consulta tampoco dependen de las demás.
    astrometry = np.column_stack((all_rows, np.arange(7.) ** 2, all_rows ** 2))
    first = standardize(astrometry[:5], astrometry[5:])[1][:1]
    assert np.allclose(first, standardize(astrometry[:5], astrometry[5:6])[1])


def batch_effect(refs, queries, cross, individual, labels):
    m = len(refs)
    h = len(queries) - 1
    among_queries = euclidean(queries, queries)
    counts = np.zeros(4, dtype=int)
    for i, score in enumerate(individual):
        order = np.argsort(score, kind="stable")
        chosen = order[:15]
        cutoff = (m - 1) * score[order[15]]
        # Una holgura positiva evita declarar el certificado en empates numéricos.
        upper = (m - 1) * score[chosen]
        one = np.max(upper + cross[i, chosen]) < cutoff - 1e-10
        all_new = np.max(upper + h * cross[i, chosen]) < cutoff - 1e-10
        witnesses = np.arange(len(queries)) != i
        extra = np.abs(among_queries[i, witnesses, None] - cross[witnesses]).sum(axis=0)
        joint = ((m - 1) * score + extra) / (m - 1 + h)
        if i == 0:
            # Cotejo directo en la matriz conjunta, sin la descomposición de testigos.
            both = np.vstack((refs, queries))
            d = euclidean(both, both)
            for j in range(m):
                witness = np.arange(len(both))
                witness = witness[(witness != j) & (witness != m)]
                direct = np.mean(np.abs(d[m, witness] - d[j, witness]))
                assert abs(direct - joint[j]) < 1e-10
        assert np.all(np.abs(joint - score) <= h * cross[i] / (m - 1 + h) + 1e-10)
        joint_chosen = np.argsort(joint, kind="stable")[:15]
        same_set = np.array_equal(np.sort(chosen), np.sort(joint_chosen))
        same_prediction = labels[chosen].sum() == labels[joint_chosen].sum()
        assert not all_new or same_set
        counts += [one, all_new, same_set, same_prediction]
    return counts


def evaluate(data, labels, batch_results):
    raw = np.array([[float(r[k]) for k in ASTROMETRY] for r in data])
    historical = read(HERE / "pleyades_validacion.csv")
    # Esta rama transductiva sirve para cotejar cada partición con la publicación previa.
    full = standardize(raw, raw)[0]
    full_d = euclidean(full, full)
    full_op = np.stack([(np.abs(full_d - row).sum(axis=1) - 2 * row) / (len(raw) - 2)
                        for row in full_d])
    x = (raw[:, 0] - 56.6) * np.cos(np.deg2rad(24.11))
    y = raw[:, 1] - 24.11
    angle = np.mod(np.arctan2(y, x), 2 * np.pi)
    partitions = [(str(seed), np.array([int(r[f"pliegue_{seed}"]) for r in data])) for seed in SEEDS]
    partitions.append(("sectores", np.floor(5 * angle / (2 * np.pi)).astype(int)))
    for protocol, folds in partitions:
        assert set(folds) == set(range(5))
        totals = np.zeros(4, dtype=int)
        pred = {method: np.zeros(len(raw)) for method in METHODS}
        archive_pred = {name: np.zeros(len(raw)) for name in ("original_knn15", "operador_knn15")}
        for fold in range(5):
            train = np.flatnonzero(folds != fold)
            test = np.flatnonzero(folds == fold)
            refs, queries = standardize(raw[train], raw[test])
            cross = euclidean(queries, refs)
            reference_radii = np.linalg.norm(refs, axis=1)
            radii = np.abs(np.linalg.norm(queries, axis=1)[:, None] - reference_radii)
            pred["prevalencia"][test] = labels[train].mean()
            individual = profiles(euclidean(refs, refs), cross)
            totals += batch_effect(refs, queries, cross, individual, labels[train])
            for method, dist in (("radio", radii), ("euclidea", cross),
                                 ("perfiles", individual)):
                pred[method][test] = nearest(labels[train], dist)
            if protocol != "sectores":
                for method, dist in (("original_knn15", full_d), ("operador_knn15", full_op)):
                    archive_pred[method][test] = nearest(labels[train], dist[np.ix_(test, train)])
        batch_results.append(dict(zip(("protocolo", "garantia_uno", "garantia_lote",
                                       "vecinos_identicos", "prediccion_identica"),
                                      (protocol, *map(str, totals)))))
        for method, values in archive_pred.items():
            if protocol != "sectores":
                old, = [r for r in historical if r["semilla"] == protocol and r["metodo"] == method]
                assert np.allclose(scores(labels, values), [float(old["AUC"]), float(old["Brier"])],
                                   rtol=0, atol=1e-12)
        for method, values in pred.items():
            auc, brier = scores(labels, values)
            yield dict(protocolo=protocol, metodo=method, AUC=f"{auc:.9f}", Brier=f"{brier:.9f}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fuentes", nargs=2, type=Path, metavar=("GAIA_CSV", "MEMBER_TXT"))
    args = parser.parse_args()
    check_operator()
    data = read(KINEMATICS)
    if args.fuentes:
        assert reconstruct_inputs(*args.fuentes) == data
    groups = read(HERE / "pleyades_grupos.csv")
    assert [r["source_id"] for r in data] == [r["source_id"] for r in groups]
    labels = np.array([int(float(r["ruwe"]) > 1.4) for r in groups])
    assert len(set(r["source_id"] for r in data)) == 319 and labels.sum() == 63
    batch_results = []
    assert list(evaluate(data, labels, batch_results)) == read(SCORES)
    assert batch_results == read(HERE / "pleyades_efecto_lote.csv")
    print("319 estrellas, tres particiones estratificadas y cinco sectores del cielo comprobados.")


if __name__ == "__main__":
    main()
