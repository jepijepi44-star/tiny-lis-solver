import bisect,os
g=os.listdir('/input')[0]
u=open('/output/'+g[:-2]+'out','w')
e=map(int,open('/input/'+g).read().split())
for _ in range(next(e)):
 t=[]
 for _ in range(next(e)):i=bisect.bisect_left(t,y:=next(e));t[i:i+1]=y,
 print(len(t),file=u)