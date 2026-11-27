import pandas as pd, numpy as np
from load import load
d=load(); O='out/tables/'
bare=d[d.cond=='bare hands'].copy(); bare['week']=np.where(bare.date<'2026-11-20','week 1','week 2')
# 1 week comparison
def summ(g):
    return pd.Series({'days':g.date.nunique(),'sessions':g.session.nunique(),'seconds':len(g),'recorded_h':round(len(g)/3600,2),
      'exposure_ok_pct':round(100*g.exposure_ok.mean(),1),'blur_ok_pct':round(100*g.blur_ok.mean(),1),'view_ok_pct':round(100*g.view_ok.mean(),1),
      'image_usable_pct':round(100*g.image_usable.mean(),1),'hand_pct':round(100*g.hand.mean(),1),'usable_pct':round(100*g.usable.mean(),1),
      'usable_h':round(g.usable.sum()/3600,2),'head_speed_dps_median':round(g.head_speed_dps_median.median(),1),
      'blur_px_median':round(g.blur_px_median.median(),2),'view_elevation_deg_median':round(g.view_elevation_deg.median(),1),'brightness_median':round(g.brightness.median(),1)})
W=bare.assign(_w=bare.week).groupby('_w').apply(summ).rename_axis('week'); W.loc['bare 9 days']=summ(bare); W.to_csv(O+'bare_week1_vs_week2.csv'); print(W.T)
# 2 by day all 19 days
D=d.assign(_d=d.date,_p=d.period).groupby(['_d','_p']).apply(summ).rename_axis(['date','period']).reset_index(); D.to_csv(O+'qc_by_day_19days.csv',index=False)
# 3 difference CI: bootstrap days within week
rng=np.random.default_rng(32)
dd=bare.groupby(['week','date']).agg(n=('usable','size'),k=('usable','sum'),ki=('image_usable','sum'),kh=('hand','sum')).reset_index()
res=[]
for col in ['k','ki','kh']:
    diffs=[]
    w1=dd[dd.week=='week 1'];w2=dd[dd.week=='week 2']
    for _ in range(20000):
        s1=w1.sample(len(w1),replace=True,random_state=rng.integers(1<<31));s2=w2.sample(len(w2),replace=True,random_state=rng.integers(1<<31))
        diffs.append(100*(s2[col].sum()/s2.n.sum()-s1[col].sum()/s1.n.sum()))
    obs=100*(w2[col].sum()/w2.n.sum()-w1[col].sum()/w1.n.sum())
    # permutation of day labels
    allr=dd[col]/dd.n; perm=[];lab=dd.week.values
    for _ in range(20000):
        p=rng.permutation(lab); a=dd[p=='week 1'];b=dd[p=='week 2']
        perm.append(100*(b[col].sum()/b.n.sum()-a[col].sum()/a.n.sum()))
    res.append({'metric':{'k':'usable','ki':'image_usable','kh':'hand'}[col],'week1_pct':round(100*w1[col].sum()/w1.n.sum(),1),'week2_pct':round(100*w2[col].sum()/w2.n.sum(),1),
        'diff_pp':round(obs,1),'ci90_low_pp':round(np.percentile(diffs,5),1),'ci90_high_pp':round(np.percentile(diffs,95),1),
        'perm_p_two_sided':round(np.mean(np.abs(perm)>=abs(obs)),3)})
R=pd.DataFrame(res);R.to_csv(O+'week_difference_bootstrap.csv',index=False);print(R)
# 4 trend across bare days
bd=dd.copy(); bd['day_index']=(pd.to_datetime(bd.date)-pd.Timestamp('2026-11-08')).dt.days; bd['usable_pct']=100*bd.k/bd.n
sl,ic=np.polyfit(bd.day_index,bd.usable_pct,1,w=np.sqrt(bd.n)); r=np.corrcoef(bd.day_index,bd.usable_pct)[0,1]
pd.DataFrame([{'slope_pp_per_day':round(sl,3),'change_over_17_days_pp':round(sl*17,1),'corr':round(r,2),'day_sd_pp':round(bd.usable_pct.std(),2),'day_min':round(bd.usable_pct.min(),1),'day_max':round(bd.usable_pct.max(),1)}]).to_csv(O+'bare_trend.csv',index=False)
print(sl,sl*17,r, bd.usable_pct.std())
# 5 sandwich: glove effect vs neighbouring bare weeks
P=d.assign(_p=d.period).groupby('_p').apply(summ).rename_axis('period').reset_index(); P.to_csv(O+'qc_by_period.csv',index=False); print(P[['period','usable_pct','image_usable_pct','hand_pct']])
