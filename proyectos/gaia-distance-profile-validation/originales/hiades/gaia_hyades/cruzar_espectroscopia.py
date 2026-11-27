#!/usr/bin/env python3
"""Validate against *independent telescope* spectroscopy, when curated labels exist.

Input label CSV columns:
  source_id: exact Gaia DR3 integer identifier as text
  binary_confirmed: 1 for confirmed RV orbit, 0 for thoroughly monitored
      non-variable SINGLE star, empty for unknown/unobserved/ambiguous.

Never equate absence from a binary table with a confirmed single star. Never
use Gaia RUWE, Gaia NSS, or selection made from same Gaia astrometry as an
independent spectroscopic truth label. Label provenance must be supplied.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score,average_precision_score,brier_score_loss


def validate(catalog: Path, labels: Path, output: Path):
    df=pd.read_csv(catalog,dtype={'source_id':'string'})
    truth=pd.read_csv(labels,dtype={'source_id':'string'})
    if 'binary_confirmed' not in truth: raise ValueError('Require binary_confirmed column')
    truth['binary_confirmed']=pd.to_numeric(truth.binary_confirmed,errors='coerce')
    observed=truth.binary_confirmed.dropna()
    if not observed.isin([0,1]).all(): raise ValueError('Labels must be 0, 1 or NA')
    if truth.source_id.duplicated().any(): raise ValueError('Duplicate source_id in truth file')
    merged=df.merge(truth,on='source_id',how='left',validate='one_to_one')
    valid=merged.binary_confirmed.notna()
    test=merged.loc[valid]
    out={'n_reference_with_labels':len(test),'n_positive':int(test.binary_confirmed.sum()),
         'n_negative':int(len(test)-test.binary_confirmed.sum()),'labels_source':str(labels)}
    if out['n_positive']>=3 and out['n_negative']>=3:
        y=test.binary_confirmed.to_numpy(int)
        for name,score in [('Euclidean','knn_original_oof_score'),('O1','knn_operador_oof_score')]:
            p=test[score].to_numpy(float)
            out[name]={'auc':float(roc_auc_score(y,p)),
                       'ap':float(average_precision_score(y,p)),
                       'brier':float(brier_score_loss(y,p))}
        out['disclaimer']='Exploratory fixed predictions, not independent train/test retraining; catalog was tuned using Gaia RUWE.'
    else:
        out['status']='INSUFFICIENT_CONFIRMED_POSITIVE_AND_NEGATIVE_LABELS'
    output.mkdir(parents=True,exist_ok=True)
    merged.to_csv(output/'cruce_independiente.csv',index=False)
    (output/'evaluacion_independiente.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf8')
    return out

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--catalog',default='catalogo_resultados.csv')
    ap.add_argument('--labels',required=True)
    ap.add_argument('--output',default='validacion_espectroscopica')
    args=ap.parse_args()
    print(json.dumps(validate(Path(args.catalog),Path(args.labels),Path(args.output)),indent=2,ensure_ascii=False))
