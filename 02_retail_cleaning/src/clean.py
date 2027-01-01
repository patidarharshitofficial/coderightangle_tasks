"""Run locally after preparing the retail inputs. No individual rows are printed."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
DATA, OUT=ROOT/'data',ROOT/'reports'
OUT.mkdir(exist_ok=True)
teal,orange,navy='#007f78','#c55628','#142f46'
def show(label):
    plt.tight_layout()
    plt.savefig(OUT/(label+'.png'),bbox_inches='tight',dpi=155)
    plt.close()
source=pd.read_csv(DATA/'december.csv',dtype='string')
raw=source.copy()
uk=raw.index[raw.Country.eq('United Kingdom')]
raw.loc[uk[::15],'Country']=' uk '
raw.loc[uk[1::15],'Country']='UNITED  KINGDOM'
raw.loc[::9,'UnitPrice']='£'+raw.loc[::9,'UnitPrice']
raw.loc[::7,'InvoiceDate']=pd.to_datetime(raw.loc[::7,'InvoiceDate']).dt.strftime('%d/%m/%Y %H:%M')
raw.to_csv(DATA/'messy_import.csv.gz',index=False)
print(raw.shape);print(raw.isna().sum());print('Exact repeated lines',raw.duplicated().sum())


def clean(frame):
    d=frame.copy()
    log=[]
    def record(issue,mask,action):
        log.append([issue,int(mask.sum()),action])
    def exclude(issue,mask,action):
        nonlocal d
        record(issue,mask,action)
        d=d.loc[~mask].copy()
    normal=d.Country.str.strip().str.replace(r'\s+',' ',regex=True).replace(
        {'uk':'United Kingdom','UNITED KINGDOM':'United Kingdom'})
    record('Country aliases',normal.ne(d.Country),'Normalize spaces, case and UK code')
    d['Country']=normal
    record('Currency prefixes',d.UnitPrice.str.startswith('£'),'Strip GBP symbol')
    d['UnitPrice']=pd.to_numeric(d.UnitPrice.str.replace('£','',regex=False),errors='coerce').astype(float)
    d['Quantity']=pd.to_numeric(d.Quantity,errors='coerce').astype('Int64')
    record('Day-first date',d.InvoiceDate.str.contains('/'),'Parse explicit D/M/Y layout')
    d['InvoiceDate']=pd.to_datetime(d.InvoiceDate,format='%Y-%m-%d %H:%M:%S',errors='coerce').fillna(
        pd.to_datetime(d.InvoiceDate,format='%d/%m/%Y %H:%M',errors='coerce'))
    exclude('Unusable fields',d[['InvoiceNo','StockCode','InvoiceDate','UnitPrice','Quantity','Country']].isna().any(axis=1),'Exclude unparseable or incomplete line')
    exclude('Duplicate line',d.duplicated(),'Keep first normalized copy')
    exclude('Missing buyer',d.CustomerID.isna(),'Exclude from customer analysis')
    exclude('Return or adjustment',d.InvoiceNo.str.upper().str.startswith('C') | d.Quantity.le(0),'Exclude from gross purchases')
    exclude('Nonpositive price',d.UnitPrice.le(0),'Exclude zero and negative prices')
    record('Missing product name',d.Description.isna(),'Label unknown where code exists')
    d['Description']=d.Description.fillna('Unknown')
    q1,q3=d.Quantity.quantile([.25,.75])
    low,high=q1-1.5*(q3-q1),q3+1.5*(q3-q1)
    d['quantity_flag']=~d.Quantity.between(low,high)
    record('Quantity outside IQR fences',d.quantity_flag,'Retain and flag for review')
    d['gross_gbp']=(d.Quantity*d.UnitPrice).round(2)
    return d,pd.DataFrame(log,columns=['Problem','Rows','Action']),high
cleaned,log,fence=clean(raw)
print(log.to_string(index=False))
print('Upper IQR fence',fence,'     retained lines',len(cleaned))
log.to_csv(OUT/'cleaning_log.csv',index=False)
cleaned.to_csv(DATA/'clean_data.csv',index=False)
assert not cleaned.isna().any().any() and not cleaned.duplicated().any()
assert cleaned.Quantity.gt(0).all() and cleaned.UnitPrice.gt(0).all()
assert source.equals(pd.read_csv(DATA/'december.csv',dtype='string'))

def quality(df):
    date=pd.to_datetime(df.InvoiceDate,format='%Y-%m-%d %H:%M:%S',errors='coerce')
    return pd.Series({'Buyer known':df.CustomerID.notna().mean(),
        'Unique line':1-df.duplicated().mean(),'ISO date':date.notna().mean(),
        'Positive numeric price':pd.to_numeric(df.UnitPrice,errors='coerce').gt(0).fillna(False).mean(),
        'Positive quantity':pd.to_numeric(df.Quantity,errors='coerce').gt(0).fillna(False).mean(),
        'Standard country':(~df.Country.isin([' uk ','UNITED  KINGDOM'])).mean()})*100
checks=pd.DataFrame({'Before':quality(raw),'After':quality(cleaned)})
print(checks.round(2));print('Unweighted mean of six checks',checks.mean().round(2))
checks.to_csv(OUT/'quality.csv')
ax=checks.plot.barh(color=[orange,teal],figsize=(9,4.8))
ax.set_xlabel('Rows passing each check (%)');ax.set_ylabel('Quality check')
ax.set_xlim(0,108);ax.legend(loc='lower right',bbox_to_anchor=(1,.99),ncol=2)
ax.set_title('Missing buyers drive the largest gap',pad=33)
show('quality')

limits=np.geomspace(1,max(abs(pd.to_numeric(raw.Quantity)).max(),2),27)
fig,axs=plt.subplots(1,2,figsize=(10,4.4),sharey=True)
for ax,data,label,c in [(axs[0],pd.to_numeric(raw.Quantity),'Before • positive quantities',orange),
                        (axs[1],cleaned.Quantity,'After • retained purchases',teal)]:
    ax.hist(data[data>0].astype(float),bins=limits,color=c,edgecolor='white')
    ax.set_xscale('log');ax.set_yscale('log')
    ax.set_title(label,fontsize=12);ax.set_xlabel('Units per line (log scale)')
    ax.axvline(float(fence),ls='--',color=navy,label='Upper IQR fence')
    ax.legend(fontsize=9)
axs[0].set_ylabel('Lines (log scale)')
show('quantity')
tail=cleaned.loc[cleaned.quantity_flag,'gross_gbp'].sum()/cleaned.gross_gbp.sum()
print(f'Gross purchases £{cleaned.gross_gbp.sum():,.2f} • flagged lines carry {tail:.1%} of value')
daily=cleaned.groupby(cleaned.InvoiceDate.dt.date).agg(purchase_lines=('Quantity','size'),gross_gbp=('gross_gbp','sum'))
daily.round(2).to_csv(OUT/'daily_summary.csv',index_label='date')
