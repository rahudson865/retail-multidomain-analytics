from .common import *
def run(root,out):
    d=load(root,'sales_monthly',['month','sales','region','product'],['sales'],'month')
    if (d.sales<0).any(): raise ValueError('Negative sales')
    ax=axes(); ax.plot(d.month,d.sales,marker='o'); ax.tick_params(axis='x',rotation=30); save(ax,out,'monthly_sales','Recorded monthly sales','Sales (units unspecified)')
    for c in ['region','product']:
        ax=axes(); d.groupby(c).sales.mean().sort_values().plot.barh(ax=ax); save(ax,out,c+'_sales','Mean recorded sales by '+c,'')
    return {'records':len(d),'total':float(d.sales.sum()),'mean':float(d.sales.mean()),'region_counts':d.region.value_counts().to_dict(),'product_counts':d['product'].value_counts().to_dict()}
