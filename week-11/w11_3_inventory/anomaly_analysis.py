import pandas as pd, numpy as np
from scipy import stats
import os
os.makedirs('out',exist_ok=True); os.makedirs('charts',exist_ok=True)
# Set DATA_DIR to the 'data' folder of the Week 10 Power BI data pack
P=os.environ['DATA_DIR'].rstrip('/')+'/'
p=pd.read_csv(P+'fact_purchases.csv',parse_dates=['order_date','expected_delivery_date','received_date'])
sup=pd.read_csv(P+'dim_supplier.csv'); s=pd.read_csv(P+'fact_sales.csv',parse_dates=['order_date'])
inv=pd.read_csv(P+'inventory_snapshot.csv'); pr=pd.read_csv(P+'phase3/pair_results.csv')
def holm(q):
    q=np.asarray(q);n=len(q);o=np.argsort(q);a=np.empty(n);run=0
    for i,k in enumerate(o): run=max(run,(n-i)*q[k]);a[k]=min(1,run)
    return a
def rz(x):
    med=np.median(x);mad=np.median(np.abs(x-med))*1.4826
    return (x-med)/mad if mad>0 else x*0
h=p.drop_duplicates('po_id').copy(); h['year']=h.order_date.dt.year
rc=h[h.po_status=='Received'].copy(); rc['ontime']=rc.delivery_delay_days<=0
# P1 on-time by supplier-year
p0=rc.ontime.mean(); g=rc.groupby(['supplier_id','year']).agg(n=('po_id','size'),ontime=('ontime','sum')).reset_index()
g['rate']=g.ontime/g.n; g['p_raw']=[stats.binomtest(int(k),int(n),p0).pvalue for k,n in zip(g.ontime,g.n)]
g['p_holm']=holm(g.p_raw); g['flag']=g.p_holm<0.05; g.round(4).to_csv('out/P1_supplier_year_ontime.csv',index=False)
# P2 cancellation by supplier-year
c0=(h.po_status=='Cancelled').mean(); gc=h.groupby(['supplier_id','year']).agg(n=('po_id','size'),canc=('po_status',lambda x:(x=='Cancelled').sum())).reset_index()
gc['rate']=gc.canc/gc.n; gc['p_raw']=[stats.binomtest(int(k),int(n),c0).pvalue for k,n in zip(gc.canc,gc.n)]
gc['p_holm']=holm(gc.p_raw); gc['flag']=gc.p_holm<0.05; gc.round(4).to_csv('out/P2_supplier_year_cancellation.csv',index=False)
# P3 mean delay supplier-year, one-sample t vs overall mean
m0=rc.delivery_delay_days.mean(); rows=[]
for (sid,y),d in rc.groupby(['supplier_id','year']):
    t=stats.ttest_1samp(d.delivery_delay_days,m0); rows.append([sid,y,len(d),d.delivery_delay_days.mean(),t.pvalue])
g3=pd.DataFrame(rows,columns=['supplier_id','year','n','mean_delay','p_raw']); g3['p_holm']=holm(g3.p_raw); g3['flag']=g3.p_holm<0.05
g3.round(4).to_csv('out/P3_supplier_year_delay.csv',index=False)
# P4 region spend share by year, flag deviation >3pp
pp=p.merge(sup[['supplier_id','supplier_region']],on='supplier_id',how='left',suffixes=('','_d'))
reg='supplier_region' if 'supplier_region' in pp else 'supplier_region_d'
pp['year']=pp.order_date.dt.year; pp=pp[pp.po_status=='Received']
sp=pp.groupby(['year',reg]).line_total.sum().reset_index(); sp['share']=sp.line_total/sp.groupby('year').line_total.transform('sum')
tot=pp.groupby(reg).line_total.sum()/pp.line_total.sum(); sp['overall']=sp[reg].map(tot); sp['diff_pp']=(sp.share-sp.overall)*100
sp['flag']=sp.diff_pp.abs()>3; sp.round(4).to_csv('out/P4_region_spend_share_year.csv',index=False)
# P5 unit price by product-supplier robust z
p['unit']=p.line_total/p.quantity; p['z']=p.groupby(['product_id','supplier_id']).unit.transform(lambda x:rz(x.values))
print('unit price sd within product-supplier',p.groupby(['product_id','supplier_id']).unit.std().describe()[['mean','max']].values)
p5=p[p.z.abs()>4]; p5[['po_id','line_number','product_id','supplier_id','order_date','unit','z']].round(3).to_csv('out/P5_unit_price_outliers.csv',index=False)
print('P1',g.flag.sum(),len(g),'P2',gc.flag.sum(),'P3',g3.flag.sum(),'P4',sp.flag.sum(),len(sp),'P5',len(p5),len(p))
print(g.sort_values('p_raw').head(3)); print(gc.sort_values('p_raw').head(3)); print(g3.sort_values('p_raw').head(3)); print(sp.sort_values('diff_pp').iloc[[0,-1]])
# inventory
dl=s[s.order_status=='Delivered']; days=(s.order_date.max()-s.order_date.min()).days+1
d=dl.groupby(['product_id','branch_id']).quantity.sum().rename('units').reset_index(); d['daily']=d.units/days
lt=p[p.po_status=='Received'].groupby(['product_id','branch_id']).supplier_lead_days.mean().rename('lead').reset_index()
q=inv.merge(d,on=['product_id','branch_id']).merge(lt,on=['product_id','branch_id'],how='left')
q['reorder_cover_days']=q.reorder_level/q.daily; q['max_cover_days']=q.max_stock/q.daily
q['I1']=q.reorder_cover_days<q.lead
q['max_z']=rz(q.max_cover_days.values); q['I2']=q.max_z>3.5
q['daily_z']=rz(q.daily.values); q['I3']=q.daily_z.abs()>3.5
q=q.merge(pr[['product_id','branch_id','fill_a','fill_s','fill_f_30']],on=['product_id','branch_id'])
q['I4']=q.balance_mismatch.astype(bool); q['I5']=(q.fill_s-q.fill_f_30)>0.01
q['fail']=q.fill_a<0.95
print('lead nan',q.lead.isna().sum(),'I1',q.I1.sum(),'I2',q.I2.sum(),'I3',q.I3.sum(),'I4',q.I4.sum(),'I5',q.I5.sum())
print(pd.crosstab(q.I1,q.fail)); print(q[['reorder_cover_days','lead','max_cover_days']].describe().loc[['min','50%','max']])
q.round(4).to_csv('out/I_pair_table.csv',index=False)
