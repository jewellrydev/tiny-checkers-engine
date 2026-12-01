import os,json,urllib.request as R
N=[[]for _ in range(32)];J=[[]for _ in range(32)]
for s in range(32):
 r=s//4;c=2*(s%4)+(r&1)
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,c+dc
  if 0<=a<8 and 0<=b<8:
   t=4*a+((b-(a&1))//2);N[s].append((t,dr))
   a2,b2=r+2*dr,c+2*dc
   if 0<=a2<8 and 0<=b2<8:J[s].append((t,4*a2+((b2-(a2&1))//2),dr))
PM=[0]*32;PK=[0]*32
for s in range(32):
 r=s//4;c=2*(s%4)+(r&1);PM[s]=r*6+(4 if c in(3,4)else 0)+(8 if r==0 else 0);PK[s]=-abs(c-3)-abs(r-3)
def nm(s):
 r=s//4;c=2*(s%4)+(r&1);return chr(97+c)+str(r+1)
def G(b,w):
 o=[]
 def D(s,p,t):
  v=b[s];k=abs(v)==2;f=0
  for m,u,dr in J[s]:
   if b[m]*w<0 and not b[u] and(k or dr==w):
    f=1;z=b[m];b[m]=0;b[u]=v;b[s]=0
    if abs(v)==1 and(u//4==(7 if w>0 else 0)):o.append((p+(u,),t+(m,)))
    else:D(u,p+(u,),t+(m,))
    b[s]=v;b[u]=0;b[m]=z
  if not f and t:o.append((p,t))
 for s in range(32):
  if b[s]*w>0:D(s,(s,),())
 if o:return o
 q=[]
 for s in range(32):
  if b[s]*w>0:
   k=abs(b[s])==2
   for t,dr in N[s]:
    if not b[t] and(k or dr==w):q.append(((s,t),()))
 return q
def E(b,w):
 t=0;a=0;c=0
 for s,v in enumerate(b):
  if v:
   c+=1
   if v>0:a+=100 if v==1 else 300;t+=(100 if v==1 else 300)+(PM[s] if v==1 else PK[s])
   else:a-=100 if v==-1 else 300;t-=(100 if v==-1 else 300)+(PM[31-s] if v==-1 else PK[31-s])
 if c<12:t+=a*(12-c)//16
 return t*w
B=40000;n=0;T={};K=[0]*64;H={}
class X(Exception):pass
def O(ms,b,w,tm,p):
 def k(m):
  v=sum(abs(b[x])for x in m[1])*10
  if abs(b[m[0][0]])==1 and m[0][-1]//4==(7 if w>0 else 0):v+=60
  if m==K[p]:v+=50
  v+=H.get((m[0][0],m[0][-1]),0)//16
  return -v
 ms.sort(key=k)
 if tm and tm in ms:ms.remove(tm);ms.insert(0,tm)
 return ms
def A(b,m):
 p,t=m;v=b[p[0]];u=[]
 b[p[0]]=0
 for x in t:u.append((x,b[x]));b[x]=0
 b[p[-1]]=v;c=0
 if abs(v)==1 and p[-1]//4==(7 if v>0 else 0):b[p[-1]]=v*2;c=1
 return(v,u,c,p)
def U(b,m,f):
 v,u,c,p=f;b[p[-1]]=0
 for x,z in u:b[x]=z
 b[p[0]]=v
def Q(b,w,a,e,q):
 global n;n+=1
 if n>B:raise X
 s=E(b,w)
 if s>=e:return e
 if s>a:a=s
 if q>12:return a
 ms=G(b,w)
 if not ms:return -10000+q
 if not ms[0][1]:return a
 for m in O(ms,b,w,None,q):
  f=A(b,m)
  try:s=-Q(b,-w,-e,-a,q+1)
  finally:U(b,m,f)
  if s>=e:return e
  if s>a:a=s
 return a
def S(b,w,d,a,e,p):
 global n;n+=1
 if n>B:raise X
 if d<=0:return Q(b,w,a,e,0)
 ms=G(b,w)
 if not ms:return -10000+p
 k=(tuple(b),w);z=T.get(k);tm=None
 if z and z[0]>=d:
  if z[2]==0:return z[1]
  if z[2]==1 and z[1]>=e:return z[1]
  if z[2]==-1 and z[1]<=a:return z[1]
  tm=z[3]
 g=0;bs=-99999;bm=None;ao=a
 for m in O(ms,b,w,tm,p):
  f=A(b,m)
  try:s=-S(b,-w,d-1,-e,-a,p+1)
  finally:U(b,m,f)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=e:
   if not m[1]:K[p]=m;h=(m[0][0],m[0][-1]);H[h]=H.get(h,0)+d*d
   g=1;break
 if len(T)>300000:T.clear()
 T[k]=(d,bs,1 if g else(0 if bs>ao else -1),bm)
 return bs
def RT(b,w):
 global n;n=0
 ms=G(b,w)
 if len(ms)==1:return ms[0]
 bm=ms[0]
 for d in range(1,14):
  try:
   bs=-99999;dbm=bm
   for m in O(ms,b,w,None,0):
    f=A(b,m)
    try:s=-S(b,-w,d-1,-99999,-bs,1)
    finally:U(b,m,f)
    if s>bs:bs=s;dbm=m
  except X:break
  bm=dbm
  if abs(bs)>9000:break
 return bm
U_=None
def P(p,d):
 q=R.Request(U_+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 return json.load(R.urlopen(q,timeout=9))
def M():
 global U_;U_=os.environ['MAKEFUN_ENV_URL'];cg=0
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':return
  if g.get('status')!='your_move':continue
  if g['game']!=cg:cg=g['game'];T.clear()
  p=g['position'].split();b=[0]*32
  for i,ch in enumerate(p[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
  w=1 if p[1]=='b' else -1
  mv=RT(b,w);s=''.join(nm(x)for x in mv[0])
  lg=g.get('legal_moves') or []
  if lg and s not in lg:s=lg[0]
  P('/move',{'game':g['game'],'move':s})
if __name__=='__main__':M()
