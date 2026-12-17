from .common import *
import plotly.express as px
def run(root,out):
    cols=['metric_a','metric_b']; d=load(root,'time_series',['date','category']+cols,cols,'date')
    if not d.date.diff().dropna().eq(pd.Timedelta(days=1)).all(): raise ValueError('Nonconsecutive dates')
    ax=axes()
    for c in cols: ax.plot(d.date,d[c],label=c)
    ax.legend(); save(ax,out,'daily_trends','Daily metric trends','Unspecified units')
    ax=axes()
    for c in cols: ax.plot(d.date,d[c].rolling(14).mean(),label=c)
    ax.legend(); save(ax,out,'rolling','14-day trailing averages','Unspecified units')
    ax=axes()
    for c in cols: ax.plot(d.date,100*d[c].pct_change().replace([np.inf,-np.inf],np.nan),label=c,alpha=.7)
    ax.legend(); save(ax,out,'daily_change','Daily percentage changes','Percent')
    px.line(d,x='date',y=cols,title='Daily metric trends').write_html(out/'time_series.html',include_plotlyjs=True)
    return {'records':len(d),'start':str(d.date.iloc[0].date()),'end':str(d.date.iloc[-1].date()),'correlation':float(d.metric_a.corr(d.metric_b)),'first':d[cols].iloc[0].to_dict(),'last':d[cols].iloc[-1].to_dict()}
