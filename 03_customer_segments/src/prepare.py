"""Build both private retail extracts from UCI Online Retail. Local use only."""
from pathlib import Path
import sys
from zipfile import ZipFile
import pandas as pd

def load(path):
    with ZipFile(path) as z, z.open('Online Retail.xlsx') as f:
        df = pd.read_excel(f, engine='openpyxl', dtype={'StockCode':str, 'InvoiceNo':str})
    # Replace customer keys with arbitrary sequential labels. Preserve missing keys.
    lookup = {v:f'B{i:04d}' for i,v in enumerate(sorted(df.CustomerID.dropna().unique()),1)}
    df['CustomerID'] = df.CustomerID.map(lookup)
    return df

if __name__ == '__main__':
    out = Path(__file__).resolve().parents[1]/'data'
    out.mkdir(exist_ok=True)
    if len(sys.argv)>1:
        src = load(sys.argv[1])
    else:
        from urllib.request import urlopen
        from io import BytesIO
        url = 'https://archive.ics.uci.edu/static/public/352/online+retail.zip'
        with urlopen(url,timeout=180) as response:
            src = load(BytesIO(response.read()))
    print(src.shape, src.isna().sum(), flush=True)
    assert len(src)==541909
    src.drop(columns='Description').to_csv(out/'orders.csv.gz',index=False)
    dec=out.parents[1]/'02_retail_cleaning'/'data'
    dec.mkdir(parents=True,exist_ok=True)
    src.loc[src.InvoiceDate < '2011-01-01'].to_csv(dec/'december.csv',index=False)

