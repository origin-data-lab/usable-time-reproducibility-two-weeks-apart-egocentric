import pandas as pd, numpy as np
import os
U=os.environ.get('ODL_DATA','data')  # folder with the per-second QC tables
def load():
    a=pd.read_csv(f'{U}/qc_per_second_15days.csv',dtype={'chunk':str,'session':str})
    b=pd.read_csv(f'{U}/qc_per_second_days22-25.csv',dtype={'chunk':str,'session':str})
    d=pd.concat([a,b[a.columns]],ignore_index=True)
    for c in ['exposure_ok','blur_ok','view_ok','hand','image_usable','usable']: d[c]=d[c].astype(str)=='True'
    d['t']=d.chunk.astype(int)*300+d.second
    d['period']=np.select([d.cond=='cotton gloves',d.cond=='black nitrile',(d.cond=='bare hands')&(d.date<'2026-11-20')],
        ['cotton gloves 11-01..05','black nitrile 11-15..19','bare hands week 1 (11-08..12)'],'bare hands week 2 (11-22..25)')
    return d.sort_values(['date','session','t']).reset_index(drop=True)
