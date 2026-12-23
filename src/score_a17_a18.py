import pandas as pd, glob, json
d=pd.concat([pd.read_csv(f) for f in glob.glob('results/kaggle/rxw-a18-ext-*/results/ext_a18_main.csv')])
d=d[d.subset=='all']; d['lo']=d.auroc_ci.map(lambda s:json.loads(s)[0]); d['hi']=d.auroc_ci.map(lambda s:json.loads(s)[1])
print('A18 rows',len(d),'seeds/cell',d.groupby(['family','method','protocol']).seed.nunique().unique(),'nan',d.auroc.isna().sum(),'dups',d.duplicated(['family','method','protocol','seed']).sum())
print(d.pivot_table(index=['family'],columns=['protocol','method'],values='auroc').round(3).to_string())
c=d[(d.family=='dataset:ConstPosOffset_1416')&(d.protocol=='orig')]
g=c[c.method=='rxw_loc'];r=c[c.method=='rxw']
print('H18 rxw_loc',round(g.auroc.mean(),4),'lo min',round(g.lo.min(),4),'| rxw',round(r.auroc.mean(),4),'hi max',round(r.hi.max(),4))
o=d[d.protocol=='orig'].groupby(['family','method']).auroc.mean().unstack(); print('H18 secondary loss (rxw - rxw_loc):'); print((o.rxw-o.rxw_loc).round(3).to_string())
print('TPR orig/a3ref'); print(d.pivot_table(index='family',columns=['protocol','method'],values='tpr').round(3).to_string())
a=pd.concat([pd.read_csv(f) for f in glob.glob('results/kaggle/rxw-a17fix-*/results/*_a17_links.csv')])
print('A17 changes',len(a)); t=a.groupby(['scen','q'])[['K','H','KH','n_cand']].mean().round(3); t['KH-K']=(t.KH-t.K).round(3); print(t.to_string())
print(a.groupby(['scen','q','seed'])[['K','KH']].mean().assign(d=lambda x:x.KH-x.K).groupby(['scen','q']).d.agg(['min','max']).round(3).to_string())
