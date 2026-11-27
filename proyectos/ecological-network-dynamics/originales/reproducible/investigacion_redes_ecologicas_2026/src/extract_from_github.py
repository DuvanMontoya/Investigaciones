"""Reconstruct Perrelet et al. (2025) ecological food webs from pinned GitHub blobs.

Re-run only when network is available. This command deliberately fails closed
if a source blob changes or the exact original species/edge counts do not match.

NB: Local interactions are inferred from observed taxa + the published regional
metaweb, not direct per-site feeding observations. Undirected symmetrized graph
is a modeling CHOICE; trophic edges in source have directed interpretation.
"""
from __future__ import annotations
from pathlib import Path
from io import BytesIO
import base64, hashlib, json, os
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from scipy.spatial.distance import cdist
from scipy.stats import skew

BASE=Path(__file__).resolve().parents[1]
REPO='KPerrelet/Urban_food_webs'
SOURCES={
 'taxamat.csv':'33ee89ba1c9154367731bd2fe703c10c8f2b8ea3',
 'metaweb_processed.csv':'476459a35754ee2e09c33ba0499fe36b63f33fdd',
 'covariates.csv':'aaa112341f5d931832db7944f448a886bd8dc0fa',
 'foodweb_metrics.csv':'0f49eee823c4208afaef53e0e6afb287d294d27c',
}
RESOURCES=['Aquatic detritus','Terrestrial detritus','Plants','Algae','Plankton',
 'Fungi','Microbes','Scavenger','Haematophagous','Coprophagous']


def load_pinned_csv(name: str) -> pd.DataFrame:
    sha=SOURCES[name]
    directory=BASE/'data'/'raw'; directory.mkdir(parents=True, exist_ok=True)
    file=directory/name
    if file.exists(): data=file.read_bytes()
    else:
        try: import requests
        except ImportError as exc: raise RuntimeError('Install requests or provide pinned local CSV sources.') from exc
        uri=f'https://api.github.com/repos/{REPO}/git/blobs/{sha}'
        headers={'Accept':'application/vnd.github+json'}
        if os.getenv('GITHUB_TOKEN'):headers['Authorization']='Bearer '+os.getenv('GITHUB_TOKEN')
        resp=requests.get(uri,headers=headers,timeout=45)
        resp.raise_for_status()
        obj=resp.json()
        if obj.get('encoding')!='base64':raise RuntimeError(f'Invalid GitHub blob encoding: {name}')
        data=base64.b64decode(obj['content'])
    h=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    if h!=sha:raise ValueError(f'CHECKSUM MISMATCH: {name}, expected {sha}, observed {h}')
    file.write_bytes(data)
    return pd.read_csv(BytesIO(data))


def component_size_from_nodes(neighbors:list[set[int]], keep:set[int]) -> int:
    seen=set(); big=0
    for node in keep:
        if node in seen:continue
        queue=[node]; seen.add(node)
        for v in queue:
            for j in neighbors[v]:
                if j in keep and j not in seen:
                    seen.add(j);queue.append(j)
        big=max(big,len(queue))
    return big


def fragmentation_score(neighbors:list[set[int]]) -> float:
    n=len(neighbors)
    ranked=sorted(range(n),key=lambda i:(-len(neighbors[i]),i))
    proportions=[.05,.1,.15,.2,.25,.3]
    return np.mean([component_size_from_nodes(neighbors,set(ranked[max(1,int(n*f)):]))/n for f in proportions]).item()


def distance_matrix(neighbors:list[set[int]]) -> np.ndarray:
    n=len(neighbors)
    rr=[u for u,edges in enumerate(neighbors) for _ in edges]
    cc=[v for edges in neighbors for v in edges]
    graph=csr_matrix((np.ones(len(rr)),(rr,cc)),shape=(n,n))
    D=shortest_path(graph,directed=False,unweighted=True)
    finite=D[np.isfinite(D)]
    penalty=float(np.max(finite)+1)
    D[~np.isfinite(D)]=penalty
    assert np.allclose(D,D.T) and np.allclose(np.diag(D),0)
    return D


def operator(D:np.ndarray)->np.ndarray:
    n=D.shape[0]
    if n<3:raise ValueError('At least 3 nodes required')
    if not np.allclose(D,D.T,atol=1e-9):raise ValueError('Expected symmetric matrix')
    L=cdist(D,D,metric='cityblock')
    R=(L-2*D)/(n-2)  # exclude endpoint terms k=i and k=j
    R=np.maximum(0,(R+R.T)/2)
    np.fill_diagonal(R,0)
    return R


def moment(A:np.ndarray)->dict:
    s=A[np.triu_indices(A.shape[0],1)]
    return dict(mean=float(np.mean(s)),sd=float(np.std(s)),q90=float(np.quantile(s,.9)),
                zero=float(np.mean(abs(s)<1e-10)),skew=float(skew(s,bias=True)) if s.std()>1e-15 else 0.)


def run():
    tax=load_pinned_csv('taxamat.csv')
    web=load_pinned_csv('metaweb_processed.csv')
    env=load_pinned_csv('covariates.csv')
    published=load_pinned_csv('foodweb_metrics.csv')
    edges=[(str(x),str(y)) for x,y in zip(web['Source_Name'],web['Target_Name'])]
    assert len(edges)==1696
    records=[]
    for site in range(1,55):
        rows=tax.loc[tax.site_no==site]
        assert len(rows)==2, f'Expected aquatic/terrestrial matrices for site {site}'
        taxa_cols=[c for c in tax.columns if c not in ['site_no','type']]
        present=set(RESOURCES)
        for col in taxa_cols:
            if rows[col].max(skipna=True)>=1:present.add(str(col))
        local_edges=[(a,b) for a,b in edges if a in present and b in present]
        observed=set(z for pair in local_edges for z in pair)
        species=sorted(observed.difference(RESOURCES))
        index={sp:i for i,sp in enumerate(species)}
        n=len(species)
        neighbors=[set() for _ in range(n)]
        for a,b in local_edges:
            i=index.get(a);j=index.get(b)
            if i is not None and j is not None and i!=j:
                neighbors[i].add(j);neighbors[j].add(i)
        p=published.loc[published.site_no==site].iloc[0]
        assert n==int(p['Sp.Richness']), (site,n,p['Sp.Richness'])
        assert len(local_edges)==int(p['No.Link']),(site,len(local_edges),p['No.Link'])
        e=env.loc[env.site_no==site].iloc[0]
        deg=np.array([len(z) for z in neighbors]);nedge=deg.sum()/2
        D=distance_matrix(neighbors)
        d0=moment(D);d1=moment(operator(D));d2=moment(operator(operator(D)))
        seen=set();comp=0
        for i in range(n):
            if i in seen:continue
            comp+=1; todo=[i]; seen.add(i)
            for u in todo:
                for v in neighbors[u]:
                    if v not in seen:seen.add(v);todo.append(v)
        records.append({
            'site_no':site,'n':n,'edges_directed':len(local_edges),'density':2*nedge/(n*(n-1)),
            'degree_cv':float(deg.std()/deg.mean()),'base_components':comp,
            'grey500_frac':float(e['grey500_frac']),'no2':float(e['no2']),
            'population':float(e['population']),'target_robustness':fragmentation_score(neighbors),
            'classic_modularity':float(p['Modularity']),'classic_nestedness':float(p['Nestedness']),
            'classic_degree_skew':float(p['Skew.Degree']),
            'classic_trophic_level':float(p['Mean.TL']),
            'classic_meanpath':float(p['Mean.ShortestPath']),
            'classic_coherence':float(p['Coherence']),
            'o1_mean_ratio':d1['mean']/d0['mean'],
            'o1_sd_ratio':d1['sd']/d0['mean'],
            'o1_q90_ratio':d1['q90']/d0['mean'],
            'o1_zero':d1['zero'],'o1_skew':d1['skew'],
            'o2_mean_ratio':d2['mean']/d0['mean'],
            'o2_sd_ratio':d2['sd']/d0['mean'],
            'o2_o1_mean_ratio':d2['mean']/d1['mean']})
    new=pd.DataFrame(records).set_index('site_no')
    cached=pd.read_csv(BASE/'data'/'metricas_54_sitios.csv').set_index('site_no')
    assert sorted(cached.columns)==sorted(new.columns)
    diffs={c:float(np.max(abs(cached[c].to_numpy()-new[c].to_numpy()))) for c in cached}
    # Source features packed as float32, so allow rounding tolerance.
    assert np.allclose(new[cached.columns].to_numpy(),cached.to_numpy(),rtol=5e-5,atol=3e-5), diffs
    out=BASE/'data'/'metricas_54_sitios_reconstruidas.csv'
    new.reset_index().to_csv(out,index=False)
    print('54/54 exact graph count matches; reconstructed features match cached audit snapshot.',out)
    print('Max abs errors by feature',diffs)

if __name__=='__main__':run()
