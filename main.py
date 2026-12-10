import os
from bisect import*
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
o=[]
for _ in[0]*next(d):
 n=next(d);s=[]
 for _ in[0]*n:
  i=bisect_left(s,x:=next(d));s[i:i+1]=[x]
 o+=str(len(s)),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
