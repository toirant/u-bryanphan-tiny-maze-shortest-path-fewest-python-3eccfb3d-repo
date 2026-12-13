import os
n=os.listdir('/input')[0]
a=iter(open('/input/'+n).read().split())
o=''
for _ in range(int(next(a))):
 r,c=int(next(a)),int(next(a));w=c+1
 g='#'*w+'#'.join(map(next,[a]*r))+'#'*w
 e=g.index('E');f=v={g.index('S')};d=0
 while f and e not in f:
  d+=1;f={y+z for y in f for z in(1,-1,w,-w)if g[y+z]!='#'}-v;v|=f
 o+=f"{d*(e in f)or-1}\n"
open('/output/'+n[:-2]+'out','w').write(o)
