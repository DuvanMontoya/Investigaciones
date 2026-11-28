"""Transferencia Zúrich -> AquaNet. El modo --fuentes coteja los grafos de origen."""
import argparse
import base64
import csv
import hashlib
import io
import json
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from collections import deque
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "originales/reproducible/investigacion_redes_ecologicas_2026/data"
BASE = "n aristas densidad cv componentes distancia_media".split()
EXTRA = "o1_media o1_sd o1_cero o2_media o2_sd o2_o1".split()
SEEDS = (20261010, 20261127, 260919)
OUTCOMES = ["grado_inicial", *(f"azar_{seed}" for seed in SEEDS)]
CACHE = Path(tempfile.gettempdir()) / "transferencia-redes-objetos"
PERCENTAGES = (5, 10, 15, 20, 25, 30)
RESOURCES = {"Aquatic detritus","Terrestrial detritus","Plants","Algae","Plankton",
             "Fungi","Microbes","Scavenger","Haematophagous","Coprophagous"}


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def blob(repo, sha):
    CACHE.mkdir(exist_ok=True)
    path = CACHE / sha
    if path.exists():
        data = path.read_bytes()
    else:
        url = f"https://api.github.com/repos/{repo}/git/blobs/{sha}"
        with urllib.request.urlopen(url, timeout=60) as response:
            data = base64.b64decode(json.load(response)["content"])
    actual = hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    if actual != sha:
        raise ValueError(f"Huella inesperada para {repo}: {actual}")
    if not path.exists():
        path.write_bytes(data)
    return data


def graph(nodes, edges):
    index = {key:i for i,key in enumerate(nodes)}
    neighbors = [set() for _ in nodes]
    for a,b in edges:
        if a != b and a in index and b in index:
            i,j = index[a],index[b]
            neighbors[i].add(j)
            neighbors[j].add(i)
    return neighbors


def sources():
    def zurich(key):
        sha = json.loads((DATA/"provenance.json").read_text("utf8"))["primary_dataset"]["github_blob_shas"][key]
        return list(csv.DictReader(io.StringIO(blob("KPerrelet/Urban_food_webs",sha).decode("utf-8-sig"))))
    taxa = zurich("taxamat.csv")
    links = [(r["Source_Name"],r["Target_Name"]) for r in zurich("metaweb_processed.csv")]
    for site in range(1,55):
        present = set(RESOURCES)
        samples = [r for r in taxa if int(r["site_no"])==site]
        assert len(samples)==2
        for r in samples:
            present.update(k for k,v in r.items() if k not in ("site_no","type") and v not in ("","NA") and float(v)>=1)
        local = [(a,b) for a,b in links if a in present and b in present]
        nodes = sorted({s for pair in local for s in pair}-RESOURCES)
        yield "Zurich",str(site),"",graph(nodes,local)
    for row in read(DATA/"aquanet_12_redes.csv"):
        doc = ET.fromstring(blob("davtorre/AquaNet", row["sha"]))
        eco, = [k.get("id") for k in doc.findall("{*}key") if k.get("attr.name")=="ECO"]
        nodes = [n.get("id") for n in doc.findall(".//{*}node")
                 if float(n.findtext("{*}data[@key='"+eco+"']")) != 2]
        edges = [(e.get("source"),e.get("target")) for e in doc.findall(".//{*}edge")]
        yield "AquaNet",row["name"],row["biome"],graph(nodes,edges)


def robustness(neighbors, order):
    """Largest components after six removal depths, by reversing one ordering."""
    n = len(order)
    parent = list(range(n))
    size = [0]*n
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    largest = 0
    curve = [0]*n
    for pos in range(n-1,-1,-1):
        i = order[pos]
        size[i] = 1
        r = i
        for j in neighbors[i]:
            if size[j]:
                other = root(j)
                if r != other:
                    if size[r] < size[other]:
                        r,other = other,r
                    parent[other] = r
                    size[r] += size[other]
        largest = max(largest,size[r])
        curve[pos] = largest
    return sum(curve[max(1,n*f//100)] for f in PERCENTAGES)/(n*len(PERCENTAGES))


def check_removals():
    """Contrasta el orden inverso con un recorrido directo tras cada retirada."""
    nodes = list(range(15))
    edges = [(0, i) for i in range(1, 7)] + [(i, i + 1) for i in range(7, 12)]
    neighbors = graph(nodes, edges)
    rng = np.random.default_rng(1324)
    for _ in range(40):
        order = rng.permutation(nodes).tolist()
        total = 0
        for percent in PERCENTAGES:
            unseen = set(order[max(1, len(nodes) * percent // 100):])
            largest = 0
            while unseen:
                pending = [unseen.pop()]
                count = 0
                while pending:
                    i = pending.pop()
                    count += 1
                    new = neighbors[i] & unseen
                    unseen.difference_update(new)
                    pending.extend(new)
                largest = max(largest, count)
            total += largest
        assert robustness(neighbors, order) == total / (len(nodes) * len(PERCENTAGES))


def features(neighbors):
    n = len(neighbors)
    distances = np.full((n,n),-1,dtype=int)
    for i in range(n):
        distances[i,i] = 0
        queue = deque([i])
        while queue:
            j = queue.popleft()
            for k in neighbors[j]:
                if distances[i,k] < 0:
                    distances[i,k] = distances[i,j]+1
                    queue.append(k)
    components = sum(not np.any(distances[i,:i]>=0) for i in range(n))
    distances[distances<0] = distances.max()+1
    degree = np.array([len(v) for v in neighbors])
    pairs = np.triu_indices(n,1)
    def operator(d):
        result = np.empty_like(d,dtype=float)
        for i in range(n):
            result[i] = (np.abs(d-d[i]).sum(axis=1)-2*d[i])/(n-2)
        np.fill_diagonal(result,0)
        return result
    avg = distances[pairs].mean()
    first = operator(distances)
    second = operator(first)[pairs]
    first = first[pairs]
    edges = int(degree.sum())//2
    return [n,edges,2*edges/(n*(n-1)),degree.std()/degree.mean(),components,avg,
            first.mean()/avg,first.std()/avg,np.mean(abs(first)<1e-10),
            second.mean()/avg,second.std()/avg,second.mean()/first.mean()]


def regenerate():
    out = []
    for cohort,site,habitat,neighbors in sources():
        n = len(neighbors)
        order = sorted(range(n),key=lambda i:(-len(neighbors[i]),i))
        outcomes = [robustness(neighbors,order)]
        for seed in SEEDS:
            # The site hash keeps streams independent of input file ordering.
            stream = int.from_bytes(hashlib.sha256(f"{cohort}/{site}/{seed}".encode()).digest()[:8],"big")
            rng = np.random.default_rng(stream)
            outcomes.append(np.mean([robustness(neighbors,rng.permutation(n).tolist()) for _ in range(80)]))
        values = features(neighbors)+outcomes
        out.append([cohort,site,habitat,*[format(v,".12g") for v in values]])
    return out


def predictions(train, test, columns, target):
    def matrix(rows, keys):
        return np.array([[float(r[c]) for c in keys] for r in rows])
    x = matrix(train,columns)
    y = matrix(train,[target])[:,0]
    xt = matrix(test,columns)
    scale = x.std(axis=0)
    scale[scale==0] = 1
    center = x.mean(axis=0)
    x,xt = (x-center)/scale,(xt-center)/scale
    beta = np.linalg.solve(x.T@x+30*np.eye(len(columns)),x.T@(y-y.mean()))
    return xt@beta+y.mean()


def evaluate(rows):
    train = [r for r in rows if r["coleccion"]=="Zurich"]
    test = [r for r in rows if r["coleccion"]=="AquaNet"]
    assert len(train)==54 and len(test)==12 and len({r["habitat"] for r in test})==6
    sizes = np.array([int(r["n"]) for r in test])
    upper = np.array([np.mean([1-max(1,n*f//100)/n for f in PERCENTAGES]) for n in sizes])
    lower = 1/sizes
    for target in OUTCOMES:
        y = np.array([float(r[target]) for r in test])
        assert np.all((y >= lower-1e-10) & (y <= upper+1e-10))
        avg = np.mean([float(r[target]) for r in train])
        base = predictions(train,test,BASE,target)
        added = predictions(train,test,BASE+EXTRA,target)
        base_clipped = np.clip(base,lower,upper)
        full_clipped = np.clip(added,lower,upper)
        for label,pred,reference in (
            ("media",np.full(len(y),avg),None),("techo",upper,None),
            ("solo_n",predictions(train,test,["n"],target),None),
            ("clasico",base,None),("con_firma",added,base),
            ("clasico_acotado",base_clipped,None),("con_firma_acotado",full_clipped,base_clipped),
        ):
            err = (y-pred)**2
            wins = "" if reference is None else str(int(np.sum(err<(y-reference)**2)))
            yield [target,label,format(np.sqrt(err.mean()),".9f"),
                   format(1-err.sum()/((y-y.mean())**2).sum(),".9f"),wins,
                   str(int(np.sum((pred<lower-1e-10)|(pred>upper+1e-10))))]


def check_archived(rows):
    for cohort,source,id_col in (("Zurich","metricas_54_sitios.csv","site_no"),
                                 ("AquaNet","aquanet_12_redes.csv","name")):
        archive = {r[id_col]:r for r in read(DATA/source)}
        group = [r for r in rows if r["coleccion"]==cohort]
        assert {r["red"] for r in group} == set(archive)
        target = "robustness" if cohort=="AquaNet" else "target_robustness"
        ratio = "o2_o1_ratio" if cohort=="AquaNet" else "o2_o1_mean_ratio"
        old = ["n", "density", "degree_cv", target, "o1_mean_ratio","o1_sd_ratio",
               "o1_zero","o2_mean_ratio","o2_sd_ratio",ratio]
        for r in group:
            for name, original in zip(["n","densidad","cv","grado_inicial"]+EXTRA,old):
                assert abs(float(r[name])-float(archive[r["red"]][original])) < 2e-6


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fuentes",action="store_true",help="Cotejar grafos públicos y las 240 permutaciones aleatorias por red.")
    args = parser.parse_args()
    inputs = read(HERE/"transferencia_66_redes.csv")
    check_removals()
    check_archived(inputs)
    if args.fuentes:
        assert regenerate() == [list(r.values()) for r in inputs]
    assert list(evaluate(inputs)) == [list(r.values()) for r in read(HERE/"transferencia_aquanet.csv")]
    print("Ajuste en 54 sitios y evaluación en 12 redes de seis hábitats. Veintiocho resultados comprobados.")
