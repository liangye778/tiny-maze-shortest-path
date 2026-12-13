import os
import re
f=os.listdir('/input')[0]
o=''
for b in re.split(r'\d+ \d+',open('/input/'+f).read())[1:]:
 r=b.split();c=len(r[0])+1;g='#'.join(r)+'#'*c;s,e=map(g.index,'SE');d={s:0};q=[s]
 for x in q:
  for y in(x-1,x+1,x-c,x+c):
   if g[y]>'#'and y not in d:d[y]=d[x]+1;q.append(y)
 o+=str(d.get(e,-1))+'\n'
open('/output/'+f[:-2]+'out','w').write(o)
