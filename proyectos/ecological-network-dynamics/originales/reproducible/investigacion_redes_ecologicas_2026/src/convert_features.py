"""Restore observed site-level ecological graph signatures from an audited binary snapshot.

Source: Perrelet et al. 2025, KPerrelet/Urban_food_webs, GitHub blobs pinned in
../data/provenance.json. The payload was encoded from original public CSVs after
recovering all 54 local graphs and matching 54/54 published species/edge counts.
"""
from pathlib import Path
import base64
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
COLUMNS = [
 'site_no', 'n','edges_directed','density','degree_cv','base_components',
 'grey500_frac','no2','population','target_robustness','classic_modularity',
 'classic_nestedness','classic_degree_skew','classic_trophic_level',
 'classic_meanpath','classic_coherence','o1_mean_ratio','o1_sd_ratio',
 'o1_q90_ratio','o1_zero','o1_skew','o2_mean_ratio','o2_sd_ratio',
 'o2_o1_mean_ratio'
]

def load():
    payload=''.join((BASE/'data'/'feature_payload.b64').read_text().split())
    raw=base64.b64decode(payload, validate=True)
    assert len(raw)==54*len(COLUMNS)*4, f'Unexpected byte length: {len(raw)}'
    values=np.frombuffer(raw,dtype='<f4').reshape((54,len(COLUMNS))).copy()
    df=pd.DataFrame(values,columns=COLUMNS)
    df['site_no']=df['site_no'].astype(int)
    assert df['site_no'].to_list()==list(range(1,55))
    assert df['n'].between(67,116).all()
    assert abs(df.loc[0,'density']-.158089596)<1e-6
    assert abs(df.loc[0,'o1_mean_ratio']-.365249729)<1e-6
    assert abs(df.loc[53,'grey500_frac']-.629693151)<1e-6
    assert np.isfinite(df.to_numpy()).all()
    return df

if __name__=='__main__':
    df=load();dest=BASE/'data'/'metricas_54_sitios.csv'
    df.to_csv(dest,index=False)
    print('Verified',df.shape,'->',dest)
    print(df[['site_no','n','grey500_frac','o1_mean_ratio']].head().to_string(index=False))
