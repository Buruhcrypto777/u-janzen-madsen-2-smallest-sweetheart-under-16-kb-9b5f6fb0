import json,os
from re import findall as F
P=r'\w+'
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
f=[x for x in os.listdir(I)if x[-3:]=='.in'][0]
N,M,H,G=json.load(open(I+'/'+f)).values()
mw={w.lower()for w in F(P,G)if len(w)>2}
R=[]
for h in H:
 if h[0]=='u':
  t=F(P,h[6:])
  if any(w.lower()in mw for w in t):
   R+=[w for w in t if w[0].isupper()and w!='I'and w not in R]
D={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
r=f"{N}, {D[M]}. tell me more."
if R:r+=f" i remember {' '.join(R)}."
os.makedirs(O,exist_ok=True)
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[w for w in F(P,G)if w[0].isupper()and w!='I']})+'\n')
