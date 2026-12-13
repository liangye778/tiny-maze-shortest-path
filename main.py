import os
import re
y=os.listdir('/input')[0]
t=open('/output/'+y[:-2]+'out','w')
for e in re.split(r'\d+ \d+',open('/input/'+y).read())[1:]:
 r=e.split();c=len(r[0])+1;a='#'.join(r)+'#'*c;d,x=map(a.index,'SE');s={d:0};b=[d]
 for n in b:
  for i in(n-c,n+c,n-1,n+1):
   if i not in s and a[i]>'#':s[i]=s[n]+1;b.append(i)
 print(s.get(x,-1),file=t)