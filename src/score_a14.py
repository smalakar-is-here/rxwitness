import pandas as pd,glob,json,sys
fs=[f for f in glob.glob('results/kaggle/rxw-a14-*/results/*a14_main.csv') if 'probe' not in f]
df=pd.concat([pd.read_csv(f).assign(src=f.replace(chr(92),'/').split('/')[2]) for f in fs])
df['src']=[f for f in df.src]
ci=lambda s:json.loads(s)
df['lo']=df.auroc_ci.map(lambda s:ci(s)[0]); df['hi']=df.auroc_ci.map(lambda s:ci(s)[1])
df['ds']=df.src.str.contains('-ext-').map({True:'ext',False:'ng'})
df['scen']=df.src.str.extract(r'ng-(highway2|urban2)')[0].fillna('ext')
print('rows',len(df),'seeds per (ds,scen,family,method,protocol):',df.groupby(['scen','family','method','protocol']).seed.nunique().value_counts().to_dict())
print('NaN auroc',df.auroc.isna().sum(),' dup rows',df.duplicated(['scen','family','subset','method','protocol','seed']).sum())
a=df[df.subset=='all']
print('\n== Mean AUROC (5 seeds), protocol orig ==')
print(a[a.protocol=='orig'].pivot_table(index=['scen','family'],columns='method',values='auroc').round(3).to_string())
print('\n== Mean TPR@1%FPR, a3ref ==')
print(a[a.protocol=='a3ref'].pivot_table(index=['scen','family'],columns='method',values='tpr').round(3).to_string())
print('\n== Mean AUROC a3ref / a3unsup ==')
for p in ['a3ref','a3unsup']:
  print(p);print(a[a.protocol==p].pivot_table(index=['scen','family'],columns='method',values='auroc').round(3).to_string())
# H14
e=a[(a.scen=='ext')&(a.family.str.contains('ConstPosOffset'))&(a.protocol=='orig')]
g=e[e.method=='rxw_gbm'];r=e[e.method=='rxw']
print('\nH14 families',e.family.unique())
print('H14 rxw_gbm mean',g.auroc.mean(),'per seed',g.sort_values('seed').auroc.round(3).tolist(),'lo min',g.lo.min(),'lo mean',g.lo.mean())
print('H14 rxw mean',r.auroc.mean(),'hi max',r.hi.max(),'hi mean',r.hi.mean())
for sc in ['highway2','urban2']:
  n=a[(a.scen==sc)&(a.family.str.contains('constantPositionOffset'))]
  for p in ['orig','a3ref','a3unsup']:
    q=n[n.protocol==p].groupby('method').auroc.mean(); print('H14sec',sc,p,'gbm',round(q.rxw_gbm,4),'rxw',round(q.rxw,4),'diff',round(q.rxw_gbm-q.rxw,4))
# H15
for sc in ['highway2','urban2']:
  n=a[(a.scen==sc)&(a.protocol=='a3ref')]
  t=n.groupby(['family','method']).tpr.mean().unstack()
  for fam,ref in [('constantPositionOffset','rxw'),('randomPositionOffset','lgbm'),('suddenStop','lgbm')]:
    row=t.loc[[i for i in t.index if fam in i][0]]
    print('H15',sc,fam,'fisher',round(row.fused_fisher,4),ref,round(row[ref],4),'loss',round(row[ref]-row.fused_fisher,4),'PASS' if row[ref]-row.fused_fisher<=0.03 else 'FAIL','| stouffer',round(row.fused_stouffer,4),'maxp',round(row.fused_maxp,4))
