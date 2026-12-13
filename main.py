import os
import re
f=next(os.scandir('/input')).path
y=open(f.replace('in','out'),'w')
for d in re.split(r' \d+',open(f).read())[1:]:
   o=d.find('\n',1);r=d+o*'\n';b,n=map(r.find,'SE');s={b: 0};e=[b]
   for i in e:
      for a in (i-o,i+o,i-1,i+ 1):
         if a not in s and r[a]>'#':s[a]=s[i]+ 1;e.append(a)
   print(s.get(n, - 1), file=y)
