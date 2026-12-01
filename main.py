import json,os,sys
from urllib.request import*
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def P(p,b):
 r=Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(r)as x:return json.load(x)
 except Exception as e:sys.exit(f"{p}: {e}")
A=[];J=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);a=[];j=[]
 for d,e in((-1,1),(1,1),(-1,-1),(1,-1)):
  x,y=f+d,r+e
  if 0<=x<8 and 0<=y<8:
   k=y*4+(x>>1);a+=[k];x+=d;y+=e;j+=[(y*4+(x>>1),k)if 0<=x<8 and 0<=y<8 else(-1,-1)]
  else:a+=[-1];j+=[(-1,-1)]
 A+=[a];J+=[j]
MB=[];KB=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 MB+=[100+[0,0,2,4,7,11,16,0][r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)]
 KB+=[124+3*(min(f,7-f)+min(r,7-r))]
V=[0,MB,KB,[-MB[31-i]for i in range(32)],[-KB[31-i]for i in range(32)]]
T={};H={};N=[0];LIM=20000;MATE=100000
class X(Exception):pass
def C(p):return len(p)>2 or abs((p[1]>>2)-(p[0]>>2))==2
def W(b,p):
 s=0
 for a,z in zip(p,p[1:]):
  if abs((z>>2)-(a>>2))==2:
   x=a>>2;y=z>>2;u=(a&3)*2+(x&1);w=(z&3)*2+(y&1);q=b[((x+y)//2)*4+(((u+w)//2)>>1)];s+=250 if q%2==0 else 100
 return s
def G(b,k):
 c=[];m=[]
 for i,p in enumerate(b):
  if p and((p<3)==k):
   q=R(b,i,p,k,(i,))
   if q:c+=q
   else:
    d=A[i]if p%2==0 else(A[i][:2]if k else A[i][2:])
    for e in d:
     if e>=0 and not b[e]:m.append((i,e))
 return c if c else m
def R(b,i,p,k,t):
 o=[]
 d=J[i]if p%2==0 else(J[i][:2]if k else J[i][2:])
 for e,a in d:
  q=b[a]if a>=0 else 0
  if q and((q<3)!=k)and not b[e]:
   if(p==1 and e>=28)or(p==3 and e<4):o.append(t+(e,))
   else:
    y=b[:];y[a]=0;y[i]=0;y[e]=p;s=R(y,e,p,k,t+(e,));o+=s if s else[t+(e,)]
 return o
def Y(b,p):
 q=b[:];v=q[p[0]]
 for a,z in zip(p,p[1:]):
  if abs((z>>2)-(a>>2))==2:
   x=a>>2;y=z>>2;u=(a&3)*2+(x&1);w=(z&3)*2+(y&1);q[((x+y)//2)*4+(((u+w)//2)>>1)]=0
 q[p[0]]=0
 if v==1 and p[-1]>=28:v=2
 elif v==3 and p[-1]<4:v=4
 q[p[-1]]=v
 return q
def S(b,k):
 t=m=n=0
 for i,p in enumerate(b):
  if p:t+=V[p][i];n+=1;m+=(100 if p&1 else 130)*(1 if p<3 else -1)
 return(t+m*(24-n)//96)*(1 if k else-1)
def B(b,k,d,a,e,c,l):
 N[0]+=1
 if N[0]>LIM:raise X
 if c>=40:return 0
 y=(bytes(b),k);z=T.get(y);t=None
 if z and z[0]>=d:
  if z[2]==1:return z[1]
  if z[2]==2 and z[1]>=e:return z[1]
  if z[2]==3 and z[1]<=a:return z[1]
  t=z[3]
 m=G(b,k)
 if not m:return l-MATE
 if d<=0 and not C(m[0]):return S(b,k)
 m.sort(key=lambda p:(p!=t,-W(b,p),-H.get((p[0],p[-1]),0)))
 w=a;v=-10**9;g=m[0]
 for p in m:
  s=-B(Y(b,p),not k,d-1,-e,-w,0 if C(p)else c+1,l+1)
  if s>v:v=s;g=p
  if v>w:w=v
  if w>=e:
   if not C(p):H[(p[0],p[-1])]=H.get((p[0],p[-1]),0)+d*d
   if len(T)>262144:T.clear()
   T[y]=(d,v,2,g);return v
 if len(T)>262144:T.clear()
 T[y]=(d,v,1 if v>a else 3,g);return v
def D(b,k,m,d,n):
 v=-10**9;g=m[0];a=-10**9
 for p in m:
  s=-B(Y(b,p),not k,d-1,-10**9,-a,0 if C(p)else n+1,1)
  if s>v:v=s;g=p
  if s>a:a=s
 return g
def K(s,l):
 b=bytearray(32);f=s.split()
 for i,ch in enumerate(f[0]):
  if ch!='.':b[i]={'b':1,'B':2,'w':3,'W':4}[ch]
 m=[]
 for x in l:
  p=tuple((int(x[i+1])-1)*4+((ord(x[i])-97)>>1)for i in range(0,len(x),2));m.append(p)
 if len(m)==1:return l[0]
 q=m[0];N[0]=0
 for d in range(1,13):
  try:q=D(b,f[1]=='b',m,d,int(f[2]));m.remove(q);m.insert(0,q)
  except X:break
 return''.join(F[(s&3)*2+((s>>2)&1)]+str((s>>2)+1)for s in q)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":K(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
