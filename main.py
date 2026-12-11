from bisect import*
import os
f,=os.listdir("/input")
s=map(int,open("/input/"+f).read().split())
p=open("/output/"+f[:-2]+"out","w").write
for _ in[0]*next(s):
 t=[]
 for v in[next(s)for _ in[0]*next(s)]:
  k=bisect_left(t,v);t[k:k+1]=[v]
 p(f"{len(t)}\n")