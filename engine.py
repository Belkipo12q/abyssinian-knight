import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
V=[0,100,320,330,500,900,0];M=100000
KN=[31,33,14,18,-31,-33,-14,-18];KG=[1,-1,16,-16,15,17,-15,-17]
BD=[15,17,-15,-17];RD=[1,-1,16,-16]
def pst():
 T=[[0]*128 for _ in range(7)]
 for r in range(8):
  for f in range(8):
   i=r*16+f;c=min(f,7-f)+min(r,7-r)
   T[1][i]=[0,0,4,8,14,24,40,0][r]+([0,0,0,10,15,10,5,0][r] if f in(3,4) else 0)
   T[2][i]=6*c-20;T[3][i]=4*c-8
   T[4][i]=(15 if r==6 else 0)+(5 if r==0 and f in(3,4) else 0)
   T[5][i]=2*c-6
   T[6][i]=[20,25,10,0,0,10,25,20][f] if r==0 else max(-50,-15*r)
 return T
P=pst();B=[0]*128;W=True;C=0;E=-1;H=0;KW=4;KB=116
TT={};KL=[[0,0] for _ in range(128)];ND=[0];LIM=[60000];TTM=0;PL=0;HC={};PTH=[]
class A(Exception):pass
def post(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(p+": HTTP "+str(e.code))
def atk(s,w):
 for d in ((15,17) if w else (-15,-17)):
  t=s-d
  if not t&136 and B[t]==(1 if w else -1):return 1
 for d in KN:
  t=s+d
  if not t&136 and B[t]==(2 if w else -2):return 1
 for d in KG:
  t=s+d
  if not t&136 and B[t]==(6 if w else -6):return 1
 for ds,ts in ((BD,(3,5)),(RD,(4,5))):
  for d in ds:
   t=s+d
   while not t&136:
    x=B[t]
    if x:
     if (x>0)==w and abs(x) in ts:return 1
     break
    t+=d
 return 0
def king(w):return KW if w else KB
def inchk(w):return atk(king(w),not w)
def gen(cap):
 ms=[]
 for f,p in enumerate(B):
  if not p or (p>0)!=W or f&136:continue
  t=abs(p)
  if t==1:
   d=16 if W else -16;sr=1 if W else 6;lr=7 if W else 0
   o=f+d
   if not o&136 and not B[o]:
    if o>>4==lr:
     for q in (5,4,3,2):ms.append(f|o<<7|q<<14)
    else:
     ms.append(f|o<<7)
     if f>>4==sr and not B[f+2*d]:ms.append(f|(f+2*d)<<7)
   for dd in (d-1,d+1):
    o=f+dd
    if o&136:continue
    x=B[o]
    if x and (x>0)!=W:
     if o>>4==lr:
      for q in (5,4,3,2):ms.append(f|o<<7|q<<14)
     else:ms.append(f|o<<7)
    elif o==E:ms.append(f|o<<7)
  elif t==2:
   for d in KN:
    o=f+d
    if not o&136 and (not B[o] or (B[o]>0)!=W):ms.append(f|o<<7)
  elif t==6:
   for d in KG:
    o=f+d
    if not o&136 and (not B[o] or (B[o]>0)!=W):ms.append(f|o<<7)
   if W and f==4:
    if C&1 and not B[5] and not B[6] and B[7]==4 and not atk(4,0) and not atk(5,0) and not atk(6,0):ms.append(4|6<<7)
    if C&2 and not B[3] and not B[2] and not B[1] and B[0]==4 and not atk(4,0) and not atk(3,0) and not atk(2,0):ms.append(4|2<<7)
   if not W and f==116:
    if C&4 and not B[117] and not B[118] and B[119]==-4 and not atk(116,1) and not atk(117,1) and not atk(118,1):ms.append(116|118<<7)
    if C&8 and not B[115] and not B[114] and not B[113] and B[112]==-4 and not atk(116,1) and not atk(115,1) and not atk(114,1):ms.append(116|114<<7)
  else:
   for d in BD if t==3 else RD if t==4 else BD+RD:
    o=f+d
    while not o&136:
     x=B[o]
     if x:
      if (x>0)!=W:ms.append(f|o<<7)
      break
     ms.append(f|o<<7);o+=d
 if cap:return [m for m in ms if B[(m>>7)&127] or m>>14 or (abs(B[m&127])==1 and (m>>7)&127==E)]
 return ms
def make(m):
 global W,C,E,H,KW,KB
 f=m&127;t=(m>>7)&127;pr=m>>14;pc=B[f];cap=B[t]
 u=(f,t,pr,cap,C,E,H,0)
 B[t]=pr if pr and pc>0 else -pr if pr else pc;B[f]=0
 if abs(pc)==6:
  if pc>0:KW=t
  else:KB=t
 if abs(pc)==1 and t==E and not cap:
  s=t-16 if pc>0 else t+16;cap=B[s];B[s]=0;u=(f,t,pr,cap,C,E,H,s)
 if abs(pc)==6 and abs(t-f)==2:
  if t==6:B[5]=B[7];B[7]=0
  elif t==2:B[3]=B[0];B[0]=0
  elif t==118:B[117]=B[119];B[119]=0
  elif t==114:B[115]=B[112];B[112]=0
 if f==4:C&=12
 elif f==116:C&=3
 if f==0 or t==0:C&=~2
 if f==7 or t==7:C&=~1
 if f==112 or t==112:C&=~8
 if f==119 or t==119:C&=~4
 E=f+16 if abs(pc)==1 and pc>0 and t-f==32 else f-16 if abs(pc)==1 and pc<0 and f-t==32 else -1
 H=0 if abs(pc)==1 or cap else H+1
 W=not W
 return u
def unmake(u):
 global W,C,E,H,KW,KB
 f,t,pr,cap,Co,Eo,Ho,ex=u
 W=not W;C=Co;E=Eo;H=Ho;pc=B[t]
 if abs(pc)==6:
  if pc>0:KW=f
  else:KB=f
 B[f]=1 if pr and pc>0 else -1 if pr else pc
 if ex:B[t]=0;B[ex]=cap
 else:B[t]=cap
 if abs(pc)==6 and abs(t-f)==2:
  if t==6:B[7]=B[5];B[5]=0
  elif t==2:B[0]=B[3];B[3]=0
  elif t==118:B[119]=B[117];B[117]=0
  elif t==114:B[112]=B[115];B[115]=0
def legal(cap=False):
 r=[]
 for m in gen(cap):
  u=make(m)
  if not inchk(not W):r.append(m)
  unmake(u)
 return r
def ev():
 s=0;np=0;bp=[0,0];kg=[0,0]
 for i,p in enumerate(B):
  if not p or i&136:continue
  t=abs(p);r=i>>4;f=i&7;rel=i if p>0 else (7-r)*16+f
  if t==6:kg[0 if p>0 else 1]=rel;continue
  v=V[t]+P[t][rel];s+=v if p>0 else -v
  if t!=1:np+=V[t]
  if t==3:bp[0 if p>0 else 1]+=1
 ph=np if np<7800 else 7800
 for k in (0,1):
  rel=kg[k];r=rel>>4;f=rel&7;c=min(f,7-f)+min(r,7-r)
  ks=(P[6][rel]*ph+(8*c-24)*(7800-ph))//7800
  s+=ks if k==0 else -ks
 if bp[0]>1:s+=30
 if bp[1]>1:s-=30
 return s if W else -s
def ks(m):
 f=m&127;t=(m>>7)&127
 return (1000000 if m==TTM else 0)+(900000+V[m>>14] if m>>14 else 0)+(1000*V[abs(B[t])]-V[abs(B[f])] if B[t] else 0)+(8000 if m in KL[PL] else 0)
def q(a,be,ply):
 global TTM,PL
 ND[0]+=1
 if ND[0]>LIM[0]:raise A
 k=(tuple(B),W,C,E)
 if HC.get(k,0)>=2:return 0
 st=ev()
 if st>=be:return be
 if st>a:a=st
 ms=legal(True) if not inchk(W) else legal()
 TTM=0;PL=ply;ms.sort(key=ks,reverse=True)
 for m in ms:
  u=make(m);s=-q(-be,-a,ply+1);unmake(u)
  if s>a:a=s
  if a>=be:return be
 return a
def srch(d,a,be,ply):
 global TTM,PL
 ND[0]+=1
 if ND[0]>LIM[0]:raise A
 k=(tuple(B),W,C,E)
 if HC.get(k,0)>=2 or k in PTH:return 0
 if d<=0:return q(a,be,ply)
 PTH.append(k)
 try:
  e=TT.get(k)
  if e and e[0]>=d:
   if e[1]==1:return e[2]
   if e[1]==2 and e[2]>=be:return e[2]
   if e[1]==3 and e[2]<=a:return e[2]
  ms=legal()
  if not ms:return -M+ply if inchk(W) else 0
  oa=a;TTM=e[3] if e else 0;PL=ply;ms.sort(key=ks,reverse=True)
  best=-M;ttm=0
  for m in ms:
   u=make(m);s=-srch(d-1,-be,-a,ply+1);unmake(u)
   if s>best:best=s;ttm=m
   if s>a:a=s
   if a>=be:break
  if not B[(m>>7)&127] and a>=be:
   KL[ply][1]=KL[ply][0];KL[ply][0]=m
  if abs(best)<M-1000:TT[k]=(d,2 if best>=be else 1 if best>oa else 3,best,ttm)
  return best
 finally:
  PTH.pop()
def parse(fen):
 global B,W,C,E,H,KW,KB
 z=fen.split();rows=z[0].split("/");B=[0]*128
 for r,row in enumerate(rows):
  f=0
  for ch in row:
   if ch.isdigit():f+=int(ch)
   else:
    B[(7-r)*16+f]='pnbrqk'.index(ch.lower())+1 if ch.isupper() else -('pnbrqk'.index(ch.lower())+1);f+=1
 W=z[1]=='w';C=0
 for i,p in enumerate(B):
  if p==6:KW=i
  elif p==-6:KB=i
 for ch in z[2]:C|={'K':1,'Q':2,'k':4,'q':8}.get(ch,0)
 E=-1
 if len(z)>3 and z[3]!='-':E='abcdefgh'.index(z[3][0])+(int(z[3][1])-1)*16
 H=int(z[4]) if len(z)>4 else 0
def pu(u):
 f='abcdefgh'.index(u[0])+(int(u[1])-1)*16;t='abcdefgh'.index(u[2])+(int(u[3])-1)*16
 return f|t<<7|({'q':5,'r':4,'b':3,'n':2}.get(u[4],0) if len(u)>4 else 0)<<14
def uu(m):
 f=m&127;t=(m>>7)&127
 return 'abcdefgh'[f&7]+str((f>>4)+1)+'abcdefgh'[t&7]+str((t>>4)+1)+{5:'q',4:'r',3:'b',2:'n'}.get(m>>14,'')
def root(d,ms):
 global TTM,PL
 a=-M;best=ms[0];TTM=0;PL=0;ms.sort(key=ks,reverse=True)
 for m in ms:
  u=make(m);s=-srch(d-1,-M,-a,1);unmake(u)
  if s>a:a=s;best=m
  if ND[0]>LIM[0]:raise A
 return best
def think(fen,leg,mv=None):
 global B,W,C,E,H,HC,PTH
 parse(fen);ms=[pu(u) for u in leg]
 if len(ms)==1:return leg[0]
 HC={};PTH=[]
 parse("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1")
 HC[(tuple(B),W,C,E)]=1
 for u in (mv or []):
  make(pu(u));k=(tuple(B),W,C,E);HC[k]=HC.get(k,0)+1
 parse(fen);PTH=[(tuple(B),W,C,E)]
 best=ms[0];ND[0]=0
 if len(TT)>300000:TT.clear()
 for d in (2,3,4,5):
  snap=(tuple(B),W,C,E,H)
  try:best=root(d,ms[:])
  except A:
   B[:]=list(snap[0]);W,C,E,H=snap[1],snap[2],snap[3],snap[4];break
 return uu(best)
def main():
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   g=post("/move",{"game":g["game"],"move":think(g["fen"],g["legal_moves"],g.get("moves"))})
  print("game "+str(g.get("game"))+": "+str(g.get("outcome"))+" by "+str(g.get("reason")),file=sys.stderr)
 print("done: "+str(g.get("wins"))+" won, "+str(g.get("draws"))+" drawn, "+str(g.get("losses"))+" lost",file=sys.stderr)
if __name__=="__main__":main()
