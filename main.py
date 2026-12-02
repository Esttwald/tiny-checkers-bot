import json as J,os,urllib.request as Q
R,E,A=range,enumerate,abs
RC=[(r,c)for r in R(8)for c in R(8)if(r+c)%2<1]
SN=[chr(97+c)+str(r+1)for r,c in RC]
R2=dict(zip(RC,R(32)))
ST,JP=[[[[]for _ in RC]for _ in'012']for _ in'01']
for s,(r,c)in E(RC):
 for d in R(4):
  q=d>>1;u,v=(1,-1)[q],(1,-1)[d&1];n=R2.get((r+u,c+v))
  if n!=None:
   ST[q][s]+=(n,1<<n),;j=R2.get((r+2*u,c+2*v))
   if j!=None:JP[q][s]+=(1<<n,j,1<<j),
 ST[2][s]=ST[0][s]+ST[1][s];JP[2][s]=JP[0][s]+JP[1][s]
MP=[100+(0,3,7,13,20,29,44,0)[r]+(7 if 1<r<6>c>1 else 2 if 0<r<7>c>0 else-3)+(8+5*(c&2>0))*(r<1)-3*(c%7<1)for r,c in RC]
KP=[188-A(2*r-7)-A(2*c-7)for r,c in RC]
AH=[[sum(1<<t for t,(u,v)in E(RC)if(u-r)*(1-2*z)>0 and A(v-c)<=A(u-r)+1)for r,c in RC]for z in(0,1)]
def bt(x):
 r=[]
 while x:l=x&-x;r+=l.bit_length()-1,;x^=l
 return r
hs=lambda b,w,k,s:any((b|w)&y<1 for q in bt(w if s else b)for _,y in ST[2 if k>>q&1 else s][q])
def gm(b,w,k,s,z=0):
 o=[];X,Y,C=(w,b,15)if s else(b,w,15<<28);U=b|w;P=lambda x,y,a,m:(y,x,a,m)if s else(x,y,a,m)
 for q in bt(X):
  l=1<<q;I=k&l;T=JP[2 if I else s];S=[(q,l,0,SN[q])]
  while S:
   c,v,p,t=S.pop();f=0
   for m,j,y in T[c]:
    if Y&m and p&m<1 and(U&y<1 or y==l):
     f=1;nc=p|m;np=t+SN[j]
     if I<1 and y&C:o+=P(X^l|y,Y^nc,k&~nc|y,np),
     else:S+=(j,y,nc,np),
   if f<1 and p:o+=P(X^l|v,Y^p,(k&~p)^l|v if I else k&~p,t),
 if o or z:return o,1
 for q in bt(X):
  l=1<<q;I=k&l;t=SN[q]
  for n,y in ST[2 if I else s][q]:
   if U&y<1:o+=P(X^l|y,Y,k^l|y if I else k|y*(y&C>0),t+SN[n]),
 return o,0
def ev(b,w,k,s,nc):
 v=0
 for g,X,Y,f,h,r in(1,b,w,0,AH[0],10),(-1,w,b,31,AH[1],5<<28):
  m=X&~k
  for q in bt(m):z=A(f-q);v+=g*(MP[z]+(28+(z>>2)*4)*(z>15 and Y&h[q]<1))
  for q in bt(X&k):v+=g*KP[A(f-q)]
  if Y&~k and m&r==r:v+=g*12
 t=(b|w).bit_count();g=2*(v>0)-1
 if A(v)>55:v+=(96-4*t)*g
 if t<9 and A(v)>74:
  kk,Y=(b&k,w)if g>0 else(w&k,b)
  if kk*Y:ks,ys=[RC[i]for i in bt(kk)],[RC[j]for j in bt(Y)];v+=g*(98-7*min(A(r-u)+A(c-v)for r,c in ks for u,v in ys)+9*sum(3-min(r,7-r,c,7-c)for r,c in ys))
 v+=6-12*s
 if nc>23:v=v*(41-nc)//17
 return-v if s else v
TT,HS,KL={},{},{};G=[0]*5;M=30000
def nm(b,w,k,s,nc,d,a,B,p):
 G[0]+=1
 if G[0]>=G[1]:G[2]=1;return 0
 if nc>39:return 0
 K=(b,w,k,s,nc*(nc>21));t=0;oa=a
 if K in TT:
  e,f,v,t=TT[K]
  if e>=d and p and(f<1 or(v>=B,v<=a)[f>1]):return v
 ms,ic=gm(b,w,k,s,d<1)
 if p<1 and G[4]:ms=[m for m in ms if{m[3],m[3][:4]}&G[4]]
 if not ms:return ev(b,w,k,s,nc)if d<1 and hs(b,w,k,s)else p-20000
 ex=ic and len(ms)<2 and p<22
 if ms[1:]:h,j=KL.get(p,(0,0));ms.sort(key=lambda m:-((m[3]==t)*2e6+(len(m[3])*5e4-m[2].bit_count()*2e4 if ic else(m[3]==h)*9e5+(m[3]==j)*8e5+(m[2]>k==k&m[2])*5e4+HS.get((s,m[3]),0))))
 V,O,N,S=-M,ms[0][3],0 if ic else nc+1,s^1
 for i,(x,y,z,m)in E(ms):
  nd=max(0,d-1+ex)
  if i<1 or d<1:v=-nm(x,y,z,S,N,nd,-B,-a,p+1)
  else:
   rd=not(ic or z>k==k&z)and d>3 and i>2;v=-nm(x,y,z,S,N,nd-rd,-a-1,-a,p+1)
   if G[2]<1 and v>a and(rd or v<B):v=-nm(x,y,z,S,N,nd,-B,-a,p+1)
  if G[2]:return 0
  if v>V:V,O=v,m
  if v>a:a=v
  if a>=B:
   if ic<1:
    c=KL.get(p,(0,))[0]
    if c!=m:KL[p]=(m,c)
    HS[s,m]=HS.get((s,m),0)+d*d
   break
 if p<1:G[3]=O
 if d and A(V)<19e3:TT[K]=(d,(V<=oa)*2+(V>=B),V,O)
 return V
def cm(q,l):
 if not l[1:]:return l[0]
 bs,ss,n=q.split();n=int(n)
 b,w,k=[sum(1<<i for i,c in E(bs)if c in z)for z in['bB','wW','BW']]
 s=ss>'b';G[:]=[0,35e3+2e4*((b|w).bit_count()<11),0,0,set(l)];KL.clear()
 O=l[0];pv=0
 for d in R(1,20):
  G[3]=0;a,B=(pv-40,pv+40)if d>3 else(-M,M);v=nm(b,w,k,s,n,d,a,B,0)
  if G[2]<1 and not a<v<B:G[3]=0;v=nm(b,w,k,s,n,d,-M,M,0)
  if G[2]:break
  pv=v
  if G[3]:O=G[3][:4+99*(G[3]in G[4])]
  if A(v)>19e3 or G[0]*2>=G[1]:break
 return O
if __name__=='__main__':
 u=os.environ['MAKEFUN_ENV_URL'].rstrip('/');h=-1
 p=lambda r,d:J.loads(Q.urlopen(Q.Request(u+r,J.dumps(d).encode(),{'Content-Type':'application/json'}),timeout=9).read())
 s=p('/game',{})
 while s['status'][0]!='d':
  if s['status'][0]=='y':
   g=s['game']
   if g!=h:TT.clear();HS.clear();h=g
   s=p('/move',{'game':g,'move':cm(s['position'],s['legal_moves'])})
  else:s=p('/game',{})
