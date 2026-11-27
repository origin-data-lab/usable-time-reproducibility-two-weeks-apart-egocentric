import pandas as pd, numpy as np
from load import load
d=load(); d=d[d.cond=='bare hands'].copy(); d['week']=np.where(d.date<'2026-11-20','week 1 (11-08..12)','week 2 (11-22..25)')
def runs(flag,t,gap=0):
    out=[];start=None;last=None;miss=0;end=None
    for f,tt in zip(flag,t):
        if last is not None and tt!=last+1:
            if start is not None: out.append(end-start+1)
            start=None;miss=0
        if f:
            if start is None: start=tt
            end=tt;miss=0
        elif start is not None:
            miss+=1
            if miss>gap: out.append(end-start+1);start=None;miss=0
        last=tt
    if start is not None: out.append(end-start+1)
    return out
R=[]
for (s,dt,wk),g in d.groupby(['session','date','week']):
    g=g.sort_values('t')
    for gap in [0,1]:
        for L in runs(g.usable.values,g.t.values,gap): R.append((s,dt,wk,gap,L))
R=pd.DataFrame(R,columns='session date week gap len'.split()); R.to_csv('out/tables/usable_runs_bare_9days.csv',index=False)
rows=[]
for wk,sub in list(d.groupby('week'))+[('bare 9 days',d)]:
    h=len(sub)/3600; r={'set':wk,'recorded_h':round(h,2),'usable_pct':round(100*sub.usable.mean(),1)}
    for gap in [0,1]:
        x=R[(R.gap==gap)&(R.week.isin(sub.week.unique()))].len
        r[f'median_run_s_gap{gap}']=float(np.median(x)); r[f'n10_per_h_gap{gap}']=round((x>=10).sum()/h,1); r[f'n30_per_h_gap{gap}']=round((x>=30).sum()/h,1)
        r[f'time_in_10s+_pct_gap{gap}']=round(100*x[x>=10].sum()/(h*3600),1)
    rows.append(r)
T=pd.DataFrame(rows);T.to_csv('out/tables/clips_bare_week1_vs_week2.csv',index=False);print(T.T)
D=[]
for dt,sub in d.groupby('date'):
    h=len(sub)/3600; D.append({'date':dt,'week':sub.week.iloc[0],'recorded_h':round(h,2),**{f'n10_per_h_gap{g}':round((R[(R.gap==g)&(R.date==dt)].len>=10).sum()/h,1) for g in [0,1]}})
D=pd.DataFrame(D);D.to_csv('out/tables/clips_10s_by_day_bare_9days.csv',index=False);print(D)
