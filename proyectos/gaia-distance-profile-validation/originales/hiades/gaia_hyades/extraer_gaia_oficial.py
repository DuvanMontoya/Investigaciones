#!/usr/bin/env python3
"""Fetch exact Gaia DR3 records via ESA's official TAP endpoint.

NOT EXECUTED IN THE CHAT ENVIRONMENT: external TAP network connection unavailable.
Requires `pip install requests pandas`. Run from project root:
    python extraer_gaia_oficial.py --input catalogo_resultados.csv

Requery only Gaia source IDs, avoiding a cone-search contamination and keeping
this a verification of a previously fixed sample. The ID list was preselected
from a *third-party* Hyades membership catalog. Make no completeness claims.
"""
from __future__ import annotations
import argparse, io, time
from pathlib import Path
import pandas as pd
import requests

URL = 'https://gea.esac.esa.int/tap-server/tap/sync'
COLUMNS = [
    'source_id', 'ra', 'dec', 'parallax', 'parallax_error', 'pmra', 'pmra_error',
    'pmdec', 'pmdec_error', 'ruwe', 'radial_velocity', 'radial_velocity_error',
    'phot_g_mean_mag', 'bp_rp', 'non_single_star', 'visibility_periods_used',
    'ipd_frac_multi_peak', 'ipd_gof_harmonic_amplitude',
    'phot_bp_rp_excess_factor', 'astrometric_params_solved',
    'duplicated_source', 'astrometric_excess_noise'
]


def official_query(session: requests.Session, adql: str) -> pd.DataFrame:
    resp = session.post(URL, data={
        'REQUEST':'doQuery', 'LANG':'ADQL', 'FORMAT':'csv', 'QUERY':adql
    }, timeout=(20,150))
    resp.raise_for_status()
    if '<VOTABLE' in resp.text[:2000] or '<INFO' in resp.text[:1000]:
        raise RuntimeError('Gaia TAP returned error/info XML rather than CSV: ' + resp.text[:450])
    if not resp.text.lstrip().startswith(('source_id','"source_id','nss_solution_type','"nss_solution_type')):
        raise RuntimeError('Unexpected TAP response header: '+repr(resp.text[:170]))
    return pd.read_csv(io.StringIO(resp.text), dtype={'source_id':'string'})


def extract(ids: list[str], destination: Path, batch: int=40) -> dict:
    destination.mkdir(parents=True,exist_ok=True)
    session = requests.Session()
    source, orbit = [], []
    for pos in range(0,len(ids),batch):
        curr=ids[pos:pos+batch]
        # Explicitly validate IDs, never interpolate arbitrary text into ADQL.
        if not all(s.isdigit() and len(s)<=20 for s in curr):
            raise ValueError('Bad Gaia source_id supplied')
        condition=', '.join(curr)
        q0=(f"SELECT {', '.join(COLUMNS)} FROM gaiadr3.gaia_source "
            f"WHERE source_id IN ({condition})")
        q1=("SELECT source_id, nss_solution_type, period, period_error, eccentricity "
            "FROM gaiadr3.nss_two_body_orbit "
            f"WHERE source_id IN ({condition})")
        for i,sql in enumerate([q0,q1]):
            frames = source if i==0 else orbit
            for attempt in range(3):
                try:
                    result=official_query(session,sql)
                    frames.append(result)
                    break
                except (requests.RequestException,RuntimeError):
                    if attempt==2: raise
                    time.sleep(3*(attempt+1))
    full=pd.concat(source,ignore_index=True)
    full['source_id']=full.source_id.astype('string')
    if full.source_id.duplicated().any(): raise RuntimeError('Duplicate Gaia source identifiers in gaia_source')
    unknown=set(ids)-set(full.source_id)
    full.to_csv(destination/'gaia_dr3_oficial_exacta.csv',index=False)
    if orbit:
        orbitdf=pd.concat(orbit,ignore_index=True)
        orbitdf.to_csv(destination/'gaia_dr3_nss_orbitas.csv',index=False)
    else: orbitdf=pd.DataFrame()
    return {'requested':len(ids),'retrieved':len(full),'missing_ids':sorted(unknown),
            'orbit_rows':len(orbitdf),'endpoint':URL}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--input',default='catalogo_resultados.csv')
    ap.add_argument('--output',default='datos_gaia_oficial')
    ap.add_argument('--batch',type=int,default=40)
    a=ap.parse_args()
    if a.batch<1 or a.batch>80: raise ValueError('Batch 1..80')
    catalog=pd.read_csv(a.input,dtype={'source_id':'string'})
    ids=catalog.source_id.dropna().astype(str).unique().tolist()
    print(extract(ids,Path(a.output),a.batch))

if __name__ == '__main__': main()
