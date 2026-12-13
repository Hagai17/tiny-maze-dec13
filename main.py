import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0]
t=open(i+'/'+f).read().split();j=1;a=''
while t[j:]:
 R,C=map(int,t[j:j+2]);j+=2;w=C+2;g='#'*w+'##'.join(t[j:j+R])+'#'*w;j+=R
 d={g.index('S'):0};q=[*d]
 for p in q:
  for u in 1,-1,w,-w:
   if g[x:=p+u]!='#'and x not in d:d[x]=d[p]+1;q+=x,
 a+=f"{d.get(g.index('E'),-1)}\n"
open(o+'/'+f[:-2]+'out','w').write(a)
