import os
import re
w=next(os.scandir('/input')).path
t=open(w.replace('in','out'),'w')
for h in re.split(r' \d+',open(w).read())[1:]:
   l=h.find('\n',1);r=h+l*'\n';b,n=map(r.find,'SE');s={b: 0};e=[b]
   for i in e:
      for a in (i-l,i+l,i-1,i+ 1):
         if a not in s and r[a]>'#':s[a]=s[i]+ 1;e.append(a)
   print(s.get(n,-1),file=t)
