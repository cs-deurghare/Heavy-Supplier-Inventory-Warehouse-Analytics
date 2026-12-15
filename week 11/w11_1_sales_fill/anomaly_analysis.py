import pandas as pd, numpy as np
from scipy import stats
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import os
os.makedirs('out',exist_ok=True); os.makedirs('charts',exist_ok=True)
# Set DATA_DIR to the 'data' folder of the Week 10 Power BI data pack
P=os.environ['DATA_DIR'].rstrip('/')+'/'
s=pd.read_csv(P+'fact_sales.csv',parse_dates=['order_date'])
prod=pd.read_csv(P+'dim_product.csv'); pr=pd.read_csv(P+'phase3/pair_results.csv')
LAB='WORKING SCALE - sales scale assumed (Q10 unresolved); results rest on this assumption'
s['month']=s.order_date.dt.to_period('M').astype(str)
dl=s[s.order_status=='Delivered']
def holm(p):
    p=np.asarray(p); n=len(p); o=np.argsort(p); adj=np.empty(n); run=0
    for i,k in enumerate(o):
        run=max(run,(n-i)*p[k]); adj[k]=min(1,run)
    return adj
def rz(x):
    med=np.median(x); mad=np.median(np.abs(x-med))*1.4826
    return (x-med)/mad
# R1 monthly revenue per day, robust z, flag |z|>3.5
m=dl.groupby('month').line_total.sum().rename('rev').to_frame()
m['days']=[pd.Period(i).days_in_month for i in m.index]
m['rev_per_day']=m.rev/m.days
m['orders']=dl.groupby('month').so_id.nunique()
m['robust_z']=rz(m.rev_per_day.values)
m['flag']=m.robust_z.abs()>3.5
m.round(3).to_csv('out/R1_monthly_revenue.csv')
# R2 monthly cancellation, binomial vs overall rate, Holm
o=s.drop_duplicates('so_id').copy(); o['month']=o.order_date.dt.to_period('M').astype(str)
p0=(o.order_status=='Cancelled').mean()
c=o.groupby('month').agg(orders=('so_id','size'),cancelled=('order_status',lambda x:(x=='Cancelled').sum()))
c['rate']=c.cancelled/c.orders
c['p_raw']=[stats.binomtest(int(k),int(n),p0).pvalue for k,n in zip(c.cancelled,c.orders)]
c['p_holm']=holm(c.p_raw.values); c['flag']=c.p_holm<0.05
c.round(4).to_csv('out/R2_monthly_cancellation.csv')
# R3 product-month revenue robust z within product, |z|>4
pm=dl.groupby(['product_id','month']).line_total.sum().reset_index()
pm['robust_z']=pm.groupby('product_id').line_total.transform(lambda x:rz(x.values))
pm['flag']=pm.robust_z.abs()>4
pm=pm.merge(prod[['product_id','product_name']],on='product_id')
pm.round(3).to_csv('out/R3_product_month_revenue.csv',index=False)
# R4 fill rate existing policy
pr['below95']=pr.fill_a<0.95; pr['severe']=pr.fill_a<0.90
pr['gap_vs_trigger_pts']=(pr.fill_s-pr.fill_a)*100
r4=pr[pr.below95].sort_values('fill_a')[['product_id','branch_id','category','reorder_level_existing','reorder_point_fixed_95','fill_a','fill_s','gap_vs_trigger_pts','severe']]
r4.round(4).to_csv('out/R4_pairs_below_95.csv',index=False)
cat=pr.groupby('category').agg(pairs=('fill_a','size'),below95=('below95','sum'),mean_fill_existing=('fill_a','mean'),mean_fill_trigger=('fill_s','mean')).reset_index()
cat['share_below']=cat.below95/cat.pairs; cat.round(4).to_csv('out/R4_category_summary.csv',index=False)
# chi-square: below95 share by category
ct=pd.crosstab(pr.category,pr.below95); chi=stats.chi2_contingency(ct)
print('pairs',len(pr),'below95',pr.below95.sum(),'severe',pr.severe.sum(),'chi p',chi[1])
print('R1 flags',m.flag.sum(),'of',len(m)); print(m[m.flag])
print('R2 flags',c.flag.sum(),'overall p0',p0); print(c.sort_values('p_raw').head(3))
print('R3 flags',pm.flag.sum(),'of',len(pm)); print(pm[pm.flag].sort_values('robust_z').head(10))
print(cat)
print(r4.head(8)); print(pr.fill_a.min(), r4.fill_a.max(), (pr.fill_s<0.95).sum())
# expected false flags
print('R1 expected under normal ~',len(m)*2*(1-stats.norm.cdf(3.5)),'R3 ~',len(pm)*2*(1-stats.norm.cdf(4)))
# charts
fig,ax=plt.subplots(1,2,figsize=(13,4.5))
ax[0].plot(m.index,m.rev_per_day/1e6,color='#1B6B66');ax[0].set_xticks(range(0,72,12));ax[0].set_xticklabels(m.index[::12],rotation=0)
ax[0].set_title('Delivered net revenue per day by month (₹M)');ax[0].set_ylim(0)
med=m.rev_per_day.median()/1e6;ax[0].axhline(med,color='#C8791A',ls='--',lw=1);ax[0].text(1,med*1.03,'median',color='#C8791A')
ax[1].bar(pr.groupby('category').below95.sum().index,pr.groupby('category').below95.sum().values,color='#16213A')
ax[1].set_title('Pairs below 95% fill, existing levels (78 of 180)');plt.setp(ax[1].get_xticklabels(),rotation=30,ha='right')
for a in ax:a.spines[['top','right']].set_visible(False)
fig.text(0.01,0.01,'WORKING SCALE: sales scale assumed (Q10 unresolved).',fontsize=9,color='#4A5568')
plt.tight_layout(rect=(0,0.04,1,1));plt.savefig('charts/sales_fill_anomalies.png',dpi=150)
