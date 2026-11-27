import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
AMB='#F59E0B'; BLU='#2563EB'; LBL='#93C5FD'; BLK='#334155'
COL={'cotton gloves 11-01..05':AMB,'bare hands week 1 (11-08..12)':BLU,'black nitrile 11-15..19':BLK,'bare hands week 2 (11-22..25)':LBL}
D=pd.read_csv('out/tables/qc_by_day_19days.csv'); P=pd.read_csv('out/tables/qc_by_period.csv').set_index('period')
fig,ax=plt.subplots(figsize=(9,4.2)); x=np.arange(len(D))
ax.bar(x,D.usable_pct,color=[COL[p] for p in D.period])
for i,v in enumerate(D.usable_pct): ax.text(i,v+1,f'{v:.0f}',ha='center',fontsize=8)
for p,c in COL.items():
    idx=np.where(D.period==p)[0]; ax.hlines(P.loc[p,'usable_pct'],idx.min()-.4,idx.max()+.4,color=c,lw=2,ls='--')
    ax.text(idx.mean(),P.loc[p,'usable_pct']+7 if P.loc[p,'usable_pct']>40 else 40,p.replace(' (','\n('),ha='center',fontsize=8,color=c if c!=LBL else '#1D4ED8')
ax.set_xticks(x); ax.set_xticklabels([d[5:] for d in D.date],fontsize=8); ax.set_ylabel('% of seconds usable for manipulation'); ax.set_ylim(0,70)
ax.set_title('19 working days, same task and rig: bare-hand weeks before and after the glove weeks')
fig.tight_layout(); fig.savefig('out/figures/fn32_usable_by_day_19days.png',dpi=150); plt.close()
W=pd.read_csv('out/tables/bare_week1_vs_week2.csv').set_index('week')
ks=[('exposure_ok_pct','exposure OK'),('blur_ok_pct','blur ≤ 8 px'),('view_ok_pct','looking down'),('image_usable_pct','image checks\npassed'),('hand_pct','hand found'),('usable_pct','usable')]
fig,ax=plt.subplots(figsize=(8.5,3.9)); x=np.arange(len(ks)); w=.38
for j,(wk,c) in enumerate([('week 1',BLU),('week 2',LBL)]):
    v=[W.loc[wk,k] for k,_ in ks]; ax.bar(x+(j-.5)*w,v,w,color=c,label=f"bare hands {wk} ({'11-08..12, 10.4 h' if wk=='week 1' else '11-22..25, 8.1 h'})")
    for i,vv in enumerate(v): ax.text(x[i]+(j-.5)*w,vv+1.5,f'{vv:.1f}',ha='center',fontsize=7.5)
ax.set_xticks(x); ax.set_xticklabels([l for _,l in ks]); ax.set_ylabel('% of recorded seconds'); ax.set_ylim(0,112)
ax.set_title('The same checks, two weeks apart'); ax.legend(frameon=False,fontsize=9,loc='upper right')
fig.tight_layout(); fig.savefig('out/figures/fn32_week1_vs_week2.png',dpi=150); plt.close()
R=pd.read_csv('out/tables/week_difference_bootstrap.csv')
fig,ax=plt.subplots(figsize=(7,2.6)); y=np.arange(len(R))[::-1]
ax.hlines(y,R.ci90_low_pp,R.ci90_high_pp,color=BLU,lw=4); ax.plot(R.diff_pp,y,'o',color=BLK)
for yy,r in zip(y,R.itertuples()): ax.text(r.ci90_high_pp+.3,yy,f'{r.diff_pp:+.1f} pp  (90% range {r.ci90_low_pp:+.1f} to {r.ci90_high_pp:+.1f})',va='center',fontsize=8.5)
ax.axvline(0,color='#94A3B8',lw=1); ax.set_yticks(y); ax.set_yticklabels(['usable','image checks passed','hand found']); ax.set_xlim(-8,10)
ax.set_xlabel('week 2 minus week 1 (percentage points), days resampled'); ax.set_title('Difference between the two bare-hand weeks')
fig.tight_layout(); fig.savefig('out/figures/fn32_week_difference.png',dpi=150); plt.close()
