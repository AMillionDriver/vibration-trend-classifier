import json
import math
import os
def M(a):
 s=sorted(a)
 return s[len(s)//2]
def D(a):
 m=M(a)
 return m,max(M([abs(x-m)for x in a]),.025)
def S(t,v):
 l=[math.log10(x)for x in v]
 s=sorted(l)
 g,j=max((s[i+1]-s[i],i)for i in range(len(t)-1))
 if g>.18 and M(s[:j+1])<-.5:t,l=zip(*[(a,b)for a,b in zip(t,l)if b>s[j]])
 if len(t)<15 or t[-1]-t[0]<14:return"insufficient_data",None
 T=t[-1]
 t,l=zip(*[(t[i],l[i])for i in range(len(t))if abs(l[i]-M(l[max(0,i-2):i+3]))<=.35])
 n=len(t)
 if n<15:return"insufficient_data",None
 k=[i for i in range(6,n-6)if t[i-1]-t[0]>=10 and t[-1]-t[i]>=14]
 w=[M(l[j:j+3])for j in range(n-2)]
 b=1+n//120
 c,j=max((((max(M(l[i:-5:b]or[0]),max(w[i:-6:b]or[0]))-D(l[:i:b])[0])/D(l[:i:b])[1],i)for i in k[::b]),default=(0,0))
 if c<2.2:
  for r in 2,5:
   if min(l[-r:])>M(l[:-r])+.12 and T-(t[-r-1]+t[-r])/2<7:return"insufficient_data",None
  return"no_change",None
 m,s=D(l[:j])
 i=next((i for i in k if min(l[i:i+3])>m+2.5*s),j)
 p=l[i:]
 d=len(p)//3
 a,b,c,x=M(p[:d]),M(p[d:2*d]),M(p[2*d:]),max(w[i:])
 e,y=x-m,c-m
 if y<.5*e and x-c>max(.15,3*s):return"spike_recovery",t[i]
 if y<2.2*s:return"no_change",None
 if c-a>.12:return"sustained_rise",t[i]
 return"step_stable",t[i]
G=os.environ.get
I=G("MAKEFUN_INPUT_DIR","/input")
O=G("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith(".in"):
  d=json.load(open(os.path.join(I,f)))
  l,o=S(d["timestamps"],d["values"])
  json.dump({"label":l,"onset_time":o},open(os.path.join(O,f[:-3]+".out"),"w"))