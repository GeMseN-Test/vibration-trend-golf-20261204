import os,json,math
M=lambda a:sorted(a)[len(a)//2]
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];t,v=json.load(open(I+'/'+f)).values()
z=[math.log(x)for x in v]
s=sorted(z);g,c=max((s[i+1]-s[i],s[i])for i in range(len(s)*4//5))
if g>.4:
 u=[y>c for y in z]
 if u!=sorted(u)or t[-1]-t[u.index(1)]<14:t,z=zip(*[p for p in zip(t,z)if p[1]>c])
n=len(z);L='insufficient_data';T=None
if n>=15 and t[-1]-t[0]>=14:
 B=[y for a,y in zip(t,z)if a-t[0]<=10]or z[:4]
 b=M(B);D=[abs(p-q)for p,q in zip(B,B[1:])]or[0];w=min(2*M(D),.3)
 k=-1
 for x in(.3,.12):
  x=max(x,w);y=b+x
  for i in range(6,n-1):
   if t[i]-t[0]>=10 and(u:=M(z[i:i+3]))>y and u-M(z[i-3:i])>.1 and M(z[i+2:i+9]or z[i:i+3])>y:k=i;break
  if k>=0:break
 if k>=0 and n-k>=7 and t[-1]-t[k]>=14:
  T=(t[k-1]+t[k])/2;p=z[k:];r=n-k;e=p[r*2//3:];pk=sorted(p)[-r//10]
  L='spike_recovery'if M(e)<b+.7*(pk-b)else'sustained_rise'if M(e)-M(p[r//3:r*2//3])>.12 else'step_stable'
 elif k<0 or M(z[k:])<=max(z[:k]):L='no_change'
open(O+'/'+f[:-2]+'out','w').write('{"label":"%s","onset_time":%s}'%(L,T or'null'))
