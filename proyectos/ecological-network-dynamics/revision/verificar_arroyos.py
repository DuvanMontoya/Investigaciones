"""Validación de modelos de Zúrich en los diez arroyos de pHWebs."""
import argparse
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

import numpy as np
import verificar_aquanet as aq
import verificar_componentes as comp
import control_pareado as paired

HERE = Path(__file__).resolve().parent
URL = ('https://raw.githubusercontent.com/quicklizard99/cheddar/'
       'c2fea5ff5b22e95d46d5c63baffe4b2301b80ad2/data/pHWebs.RData')
DIGEST = 'cd1ed36a190c3477c57a1b82375b78d2d73f9c549bac49d6e62aaf6fe674164c'
PROTOCOL = 'c4810bde94884cd843962dab847100237142932abb27f7c38c5ae2551d9817bb'
NONLIVING_RESOURCES = {'detritus', 'detrital material', 'fine particulate organic matter',
             'coarse particulate organic matter', 'fpom', 'cpom', 'pom', 'doc'}
MODELS = ('referencia','directo_clasico','directo_perfiles','deficit_clasico','deficit_perfiles')
EPS = 1e-12


def source_graphs(path):
    import rdata

    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError('El objeto pHWebs no coincide con la fuente fijada.')
    def identity(value, attributes):
        return value
    mapping = dict(rdata.conversion.DEFAULT_CLASS_MAP, Community=identity, CommunityCollection=identity)
    webs = rdata.read_rda(path, constructor_dict=mapping, default_encoding="ascii")['pHWebs']
    assert len(webs) == 10
    for name, web in webs.items():
        nodes = list(map(str, web['nodes']['node']))
        assert len(set(nodes)) == len(nodes)
        eligible = [a for a in nodes if ' '.join(a.casefold().split()) not in NONLIVING_RESOURCES]
        links = list(web['trophic.links'][['resource','consumer']].itertuples(index=False,name=None))
        assert all(a in nodes and b in nodes for a,b in links)
        yield str(name), len(nodes)-len(eligible), aq.graph(eligible,links)


def generate(path):
    for site, removed, neighbors in source_graphs(path):
        n = len(neighbors)
        values = aq.features(neighbors)
        if n < 3 or not np.all(np.isfinite(values)):
            raise ValueError(f'Predictores sin definir en {site}')
        record = dict(red=site, recursos_excluidos=removed)
        record.update(zip(aq.BASE+aq.EXTRA, (format(v,'.12g') for v in values)))
        labels, sizes = comp.initial_components(neighbors)
        order = sorted(range(n),key=lambda i:(-len(neighbors[i]), i))
        ks = [max(1,n*f//100) for f in aq.PERCENTAGES]
        uniform = initial = expected = 0
        for k in ks:
            remaining = sizes.copy()
            for index in order[:k]:
                remaining[labels[index]] -= 1
            initial += max(remaining)
            uniform += min(max(sizes),n-k)
            expected += comp.expected_maximum(sizes,k)
        denominator = n*len(ks)
        record.update(tamanos_componentes=' '.join(map(str,sorted(sizes,reverse=True))),
                      cota_uniforme=str(Fraction(uniform,denominator)),
                      cota_grado=str(Fraction(initial,denominator)),
                      referencia_azar=str(expected/denominator))
        record['grado_inicial'] = format(aq.robustness(neighbors,order),'.12g')
        assert abs(float(record['grado_inicial'])-float(paired.largest_by_search(neighbors,order))) < 1e-11
        for seed in aq.SEEDS:
            stream = int.from_bytes(sha256(f'pHWebs/{site}/{seed}'.encode()).digest()[:8],'big')
            rng = np.random.Generator(np.random.PCG64(stream))
            score, bound, corrected = paired.paired_sample(neighbors,rng,ks,labels,sizes,
                                                           float(expected/denominator),aq.robustness)
            record[f'azar_{seed}'] = format(score,'.12g')
            record[f'cota_muestral_{seed}'] = format(bound,'.12g')
            record[f'pareado_{seed}'] = format(corrected,'.12g')
        yield record


def vector(rows, key):
    return np.array([float(Fraction(str(row[key]))) for row in rows])


def training():
    rows = comp.join_references(aq.read(HERE/'transferencia_66_redes.csv'),
                                aq.read(HERE/'referencias_componentes_66.csv'))
    return [r for r in rows if r['coleccion']=='Zurich']


def evaluate(test):
    assert len(test) == len({row['red'] for row in test}) == 10
    train = training()
    for target in aq.OUTCOMES:
        key = 'cota_grado' if target=='grado_inicial' else 'referencia_azar'
        upper_key = 'cota_grado' if target=='grado_inicial' else 'cota_uniforme'
        y, b = vector(test,target), vector(test,key)
        upper,lower = vector(test,upper_key), 1/vector(test,'n')
        assert np.all((lower-EPS <= y) & (y <= upper+EPS))
        sample = [dict(r, ref=float(Fraction(r[key])), deficit=float(Fraction(r[key]))-float(r[target]))
                  for r in train]
        predicted = {'referencia':b}
        for cols, tag in ((aq.BASE,'clasico'),(aq.BASE+aq.EXTRA,'perfiles')):
            direct = aq.predictions(sample,test,cols,target)
            offset = b - aq.predictions(sample,test,cols,'deficit')
            delta = b - aq.predictions(sample,test,cols,'ref')
            assert np.allclose(offset-direct,delta,atol=1e-12,rtol=0)
            identity = np.mean(2*(y-direct)*delta-delta**2)
            assert abs(np.mean((y-direct)**2)-np.mean((y-offset)**2)-identity)<1e-12
            predicted['directo_'+tag] = np.clip(direct,lower,upper)
            predicted['deficit_'+tag] = np.clip(offset,lower,upper)
        for i,r in enumerate(test):
            yield dict(red=r['red'], respuesta=target, observado=f'{y[i]:.12f}',
                       **{k:f'{predicted[k][i]:.12f}' for k in MODELS})


def comparisons(predictions):
    for target in aq.OUTCOMES:
        rows = [r for r in predictions if r['respuesta']==target]
        y = vector(rows,'observado')
        for name in MODELS:
            err = (vector(rows,name)-y)**2
            row = dict(respuesta=target,modelo=name,rmse=f'{np.sqrt(err.mean()):.9f}',
                       mejoras='',empates='',empeoran='',omisiones_con_mejora='')
            if name.endswith('perfiles'):
                baseline = (vector(rows,name.replace('perfiles','clasico'))-y)**2
                diff = err-baseline
                row.update(mejoras=int(np.sum(diff < -EPS)),empates=int(np.sum(abs(diff)<=EPS)),
                           empeoran=int(np.sum(diff>EPS)),
                           omisiones_con_mejora=int(np.sum((diff.sum()-diff)/(len(diff)-1)<-EPS)))
            yield row


def compare_rows(actual, saved):
    actual = list(actual)
    assert len(actual) == len(saved)
    for a,b in zip(actual,saved):
        assert set(a)==set(b)
        for key in a:
            if str(a[key]) != str(b[key]):
                assert np.isclose(float(a[key]),float(b[key]),rtol=2e-12,atol=2e-12), (key,a[key],b[key])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fuentes',action='store_true',help='Descarga el objeto fijado y regenera la colección.')
    parser.add_argument('--rdata',type=Path,help='Regenera la colección con una copia local del objeto fijado.')
    args = parser.parse_args()
    assert sha256((HERE/'PROTOCOLO_ARROYOS.md').read_bytes()).hexdigest()==PROTOCOL
    paired.test_singleton()
    test = aq.read(HERE/'arroyos_datos.csv')
    for row in test:
        b = float(Fraction(row['referencia_azar']))
        for seed in aq.SEEDS:
            y = float(row[f'azar_{seed}'])
            m = float(row[f'cota_muestral_{seed}'])
            adjusted = float(row[f'pareado_{seed}'])
            assert y <= m+2e-12 and adjusted <= b+2e-12
            assert abs(adjusted-(b+y-m)) < 2e-12
    if args.rdata:
        compare_rows(generate(args.rdata),test)
    elif args.fuentes:
        with TemporaryDirectory() as directory:
            path = Path(directory)/'pHWebs.RData'
            with urlopen(URL,timeout=40) as response:
                path.write_bytes(response.read())
            compare_rows(generate(path),test)
    preds = list(evaluate(test))
    compare_rows(preds,aq.read(HERE/'arroyos_predicciones.csv'))
    compare_rows(comparisons(preds),aq.read(HERE/'arroyos_comparaciones.csv'))
    print('10 arroyos, 40 filas de predicciones, 20 RMSE y 8 identidades de ajuste comprobados.')


if __name__ == '__main__':
    main()
