from .common import *
import plotly.express as px
def run(root,out):
    d=load(root,'tips_small',['total_bill','tip','sex','smoker','day','time','size'],['total_bill','tip','size'])
    if (d.total_bill<=0).any() or (d.tip<0).any() or (d['size']<1).any(): raise ValueError('Invalid transaction')
    d['tip_pct']=100*d.tip/d.total_bill
    ax=axes(); ax.hist(d.total_bill,bins=15); save(ax,out,'bill_distribution','Bill distribution','Transactions')
    ax=axes(); ax.hist(d.tip_pct,bins=15); save(ax,out,'tip_distribution','Tip percentage distribution','Transactions')
    ax=axes(); d.boxplot(column='tip_pct',by='time',ax=ax); ax.figure.suptitle(''); save(ax,out,'meal_comparison','Tip percentage by meal period','Percent')
    px.scatter(d,x='total_bill',y='tip',color='time',hover_data=['day','size','tip_pct'],title='Bill and tip by meal period').write_html(out/'transactions.html',include_plotlyjs=True)
    return {'records':len(d),'mean_bill':float(d.total_bill.mean()),'mean_tip':float(d.tip.mean()),'mean_tip_pct':float(d.tip_pct.mean()),'bill_tip_correlation':float(d.total_bill.corr(d.tip)),'meal_counts':d.time.value_counts().to_dict()}
