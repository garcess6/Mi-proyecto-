# Genera panel/index.html a partir de panel/datos.json (los datos se meten dentro para que abra sin servidor).
import json, os
d=os.path.dirname(os.path.abspath(__file__))
D=json.load(open(os.path.join(d,'datos.json')))
h=open(os.path.join(d,'plantilla.html')).read().replace('/*DATA*/',json.dumps(D,ensure_ascii=False))
open(os.path.join(d,'index.html'),'w').write(h); print('panel/index.html')
