import os,json,urllib.request
def Q(r,c):
 return r*4+((c-(r&1))//2)if 0<=r<8 and 0<=c<8 and (r+c)%2==0 else -1
S=[];J=[]
for i in range(32):
 r,q=i>>2,i&3;c=2*q+(r&1);s=[];j=[]
 for d in(1,-1):
  for e in(1,-1):
   k=Q(r+d,c+e)
   if k>=0:s.append((k,d))
   l=Q(r+2*d,c+2*e);m=Q(r+d,c+e)
   if l>=0:j.append((m,l,d))
 S.append(s);J.append(j)
P=[];K=[]
for i in range(32):
 r,q=i>>2,i&3;c=2*q+(r&1);a=6-abs(2*c-7);P.append(7*r+a);K.append(int(a*1.5+6-abs(2*r-7)))
W=[P[31-i]for i in range(32)]
N=[chr(97+2*(i&3)+((i>>2)&1))+str(1+(i>>2))for i in range(32)]
I=10**9;M=10**6;T={};n=0;B=12000
class X(Exception):pass
def C(b,k,w,x,v):
 if v==0:o,p,e,f,g,h=b,k,w,x,1,7
 else:o,p,e,f,g,h=w,x,b,k,-1,0
 t=[]
 def d(s,m,k2,e2,f2,q):
  z=0;y=(k2>>s)&1
  for a,l,dr in J[s]:
   if y or dr==g:
    if((e2|f2)>>a)&1 and not((m|k2|e2|f2)>>l)&1:
     z=1;A,B,D,E=m,k2,e2,f2
     if(D>>a)&1:D&=~(1<<a)
     else:E&=~(1<<a)
     A&=~(1<<s);B&=~(1<<s)
     if not y and(l>>2)==h:
      B|=1<<l;t.append((q+[l],(A,B,D,E)if v==0 else(D,E,A,B)))
     else:
      if y:B|=1<<l
      else:A|=1<<l
      u=(A,B,D,E)if v==0 else(D,E,A,B)
      if not d(l,A,B,D,E,q+[l]):t.append((q+[l],u))
  return z
 u=o|p
 while u:
  z=u&-u;s=z.bit_length()-1;u^=z;d(s,o,p,e,f,[s])
 return t
def V(b,k,w,x,v):
 z=C(b,k,w,x,v)
 if z:return z
 if v==0:o,p,e,f,g,h=b,k,w,x,1,7
 else:o,p,e,f,g,h=w,x,b,k,-1,0
 y=o|p|e|f;t=[];u=o|p
 while u:
  z=u&-u;s=z.bit_length()-1;u^=z;y2=(p>>s)&1
  for j,dr in S[s]:
   if(y2 or dr==g)and not(y>>j)&1:
    A,B=o&~(1<<s),p&~(1<<s)
    if not y2 and(j>>2)==h:B|=1<<j
    elif y2:B|=1<<j
    else:A|=1<<j
    t.append(([s,j],(A,B,e,f)if v==0 else(e,f,A,B)))
 return t
def E(b,k,w,x,v):
 s=0;a=c=0
 z=b
 while z:
  q=z&-z;i=q.bit_length()-1;s+=100+P[i];a+=1;z^=q
 z=k
 while z:
  q=z&-z;i=q.bit_length()-1;s+=175+K[i];a+=1;z^=q
 z=w
 while z:
  q=z&-z;i=q.bit_length()-1;s-=100+W[i];c+=1;z^=q
 z=x
 while z:
  q=z&-z;i=q.bit_length()-1;s-=175+K[i];c+=1;z^=q
 m=(b.bit_count()-w.bit_count())*100+(k.bit_count()-x.bit_count())*175
 s+=m*(16-a-c)//32
 return s if v==0 else -s
def A(b,k,w,x,v,d,a,F,p):
 global n;n+=1
 if n>B:raise X()
 z=(b,k,w,x,v);t=T.get(z)
 if t and t[0]>=d:
  y,f=t[1],t[2]
  if f==1 and y>=F:return y
  if f==2 and y<=a:return y
  if f==0:return y
 m=V(b,k,w,x,v)
 if not m:return -M+p
 if d<=0:return G(b,k,w,x,v,a,F,p)
 if len(m)>1:
  o=k if v==0 else x;u=P if v==0 else W;h=7 if v==0 else 0;y=t[3]if t else None
  m.sort(key=lambda mv:(0 if mv[0]==y else 1,-(len(mv[0])*50+u[mv[0][-1]]+(40 if not((o>>mv[0][0])&1)and(mv[0][-1]>>2)==h else 0))))
 e=-I;bp=None;g=a
 for q,(r2,s2,t2,u2) in m:
  sc=-A(r2,s2,t2,u2,1-v,d-1,-F,-g,p+1)
  if sc>e:e,bp=sc,q
  if sc>g:g=sc
  if g>=F:break
 f=0
 if e<=a:f=2
 elif e>=F:f=1
 T[z]=(d,e,f,bp)
 return e
def G(b,k,w,x,v,a,F,p):
 global n;n+=1
 if n>B:raise X()
 s=E(b,k,w,x,v)
 if s>=F:return F
 g=max(a,s)
 for q,(r2,s2,t2,u2) in C(b,k,w,x,v):
  sc=-G(r2,s2,t2,u2,1-v,-F,-g,p+1)
  if sc>=F:return F
  if sc>g:g=sc
 return g
def H(b,k,w,x,v,L):
 global n,B
 m=V(b,k,w,x,v)
 if len(m)==1:return m[0][0]
 T.clear();B=6000 if L>=100 else 12000;e=m[0][0]
 for d in range(1,13):
  n=0
  try:
   y=-I;g=-I;o=list(m)
   o.sort(key=lambda mv:0 if mv[0]==e else 1)
   for q,(r2,s2,t2,u2) in o:
    sc=-A(r2,s2,t2,u2,1-v,d-1,-I,-g,1)
    if sc>y:y,e=sc,q
    if sc>g:g=sc
   if d==12:break
  except X:break
 return e
U=os.environ["MAKEFUN_ENV_URL"]
def R(p,o):
 q=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with urllib.request.urlopen(q)as r:return json.load(r)
def main():
 while 1:
  s=R("/game",{})
  if s.get("status")=="done":break
  while s.get("status")=="your_move":
   z=s["position"].split();b=k=w=x=0
   for i,ch in enumerate(z[0]):
    if ch=="b":b|=1<<i
    elif ch=="B":k|=1<<i
    elif ch=="w":w|=1<<i
    elif ch=="W":x|=1<<i
   v=0 if z[1]=="b" else 1
   q=H(b,k,w,x,v,int(z[2]))
   s=R("/move",{"game":s["game"],"move":"".join(N[t]for t in q)})
if __name__=="__main__":main()
