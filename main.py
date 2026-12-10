import bisect,os
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*next(d):
 n=next(d);s=[]
 for _ in[0]*n:
  i=bisect.bisect_left(s,x:=next(d));s[i:i+1]=x,
 print(len(s),file=w)