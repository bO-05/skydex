import pandas as pd, os, time, requests
p=pd.read_csv('data/x1d_products.csv')
os.makedirs('data/x1d',exist_ok=True)
fail=[]
for _,r in p.iterrows():
    f='data/x1d/'+r.productFilename
    if os.path.exists(f) and os.path.getsize(f)==r['size']: continue
    for k in range(5):
        try:
            x=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':r.dataURI},timeout=120)
            x.raise_for_status(); open(f,'wb').write(x.content); break
        except Exception as e: time.sleep(3*(k+1))
    else: fail.append(r.productFilename)
print('fail',fail)
