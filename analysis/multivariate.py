from .common import *
import plotly.express as px
def run(root,out):
    cols=['bill_length_mm','bill_depth_mm','flipper_length_mm','body_mass_g']
    d=load(root,'penguins_small',['species','island']+cols,cols)
    if (d[cols]<=0).any().any(): raise ValueError('Invalid measurement')
    corr=d[cols].corr(); ax=axes(); im=ax.imshow(corr,vmin=-1,vmax=1,cmap='coolwarm'); ax.set_xticks(range(4),cols,rotation=30,ha='right'); ax.set_yticks(range(4),cols); ax.figure.colorbar(im,ax=ax)
    for i in range(4):
        for j in range(4): ax.text(j,i,f'{corr.iloc[i,j]:.2f}',ha='center',va='center')
    save(ax,out,'correlation','Measurement correlations')
    ax=axes()
    for name,g in d.groupby('species'): ax.scatter(g.flipper_length_mm,g.body_mass_g,label=name,alpha=.7)
    ax.legend(); ax.set_xlabel('Flipper length (mm)'); save(ax,out,'species_scatter','Measurements by species','Body mass (g)')
    ax=axes(); d.boxplot(column='bill_length_mm',by='species',ax=ax); ax.figure.suptitle(''); save(ax,out,'bill_length','Bill length by species','mm')
    px.scatter(d,x='flipper_length_mm',y='body_mass_g',color='species',hover_data=['island','bill_length_mm','bill_depth_mm'],title='Penguin measurements').write_html(out/'penguins.html',include_plotlyjs=True)
    return {'records':len(d),'means':d[cols].mean().to_dict(),'species_counts':d.species.value_counts().to_dict(),'correlations':corr.to_dict()}
