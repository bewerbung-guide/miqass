"""Build products.js from numbered product folders. Python 3 only, no dependencies."""
import json, re
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parent

def url(p):return '/'.join(quote(x) for x in p.relative_to(ROOT).parts)
def natural(p):return [int(x) if x.isdigit() else x.lower() for x in re.split(r'(\d+)',p.name)]
products=[]
for folder in sorted((ROOT/'products').iterdir(),key=natural):
    if not folder.is_dir(): continue
    files=sorted([p for p in folder.iterdir() if p.suffix.lower() in ('.gif','.png','.jpg','.jpeg','.webp','.avif')],key=lambda p:(3 if p.suffix.lower()=='.gif' else 0 if p.stem.lower()=='cover' else 1 if p.stem.lower()=='views' else 2,p.name))
    if not files: continue
    meta=folder/'product.json'
    if not meta.exists():
        meta.write_text(json.dumps({'name':folder.name,'category':'أخرى','price':None,'sizes':[],'description':'','format':'PDF (يؤكد عند الطلب)','pages':None,'fabric':None,'difficulty':None},ensure_ascii=False,indent=2),encoding='utf-8')
        print('Created template:',meta.relative_to(ROOT))
    p=json.loads(meta.read_text(encoding='utf-8-sig'))
    p['id']=folder.name; p['images']=[url(f) for f in files]; p['imageTypes']=['rotation' if f.suffix.lower()=='.gif' else 'cover' if f==files[0] else 'detail' for f in files]
    p.setdefault('name',folder.name);p.setdefault('category','أخرى');p.setdefault('sizes',[]);p.setdefault('price',None);p.setdefault('description','');p.setdefault('format','PDF (يؤكد عند الطلب)');p.setdefault('pages',None)
    products.append(p)
cats=['الكل']+list(dict.fromkeys(p['category'] for p in products if p['category']!='الكل'))
(ROOT/'products.js').write_text('// Generated automatically by update_catalog.py.\nconst CATEGORIES = '+json.dumps(cats,ensure_ascii=False)+';\nconst PRODUCTS = '+json.dumps(products,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
print(f'{len(products)} products generated.')
