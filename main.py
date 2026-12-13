from glob import*
f=glob('/input/*')[0]
t=open(f).read().split()
o='';i=1
while t[i:]:
 r,c=map(int,t[i:(i:=i+2)]);g=('#'*c).join(t[i:(i:=i+r)])+'#'*2*c;s,e=map(g.index,'SE');v=q={s};d=0
 while q and e not in q:q={p+x for p in q for x in(1,-1,2*c,-2*c)if g[p+x]!='#'}-v;v|=q;d+=1
 o+=f'{d*(e in q)or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)