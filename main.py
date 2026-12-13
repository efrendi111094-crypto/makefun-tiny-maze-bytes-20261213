O=open
from os import*
G=getenv;i=G('MAKEFUN_INPUT_DIR','/input');f=listdir(i)[0]
t=O(i+'/'+f).read().split();n=t.pop;o=''
for _ in[0]*int(n(0)):
 r,w=int(n(0)),int(n(0))+1;g='#'*w+'#'.join(n(0)for _ in[0]*r)+'#'*w;I=g.index;v=q={I('S')};e=I('E');d=0
 while q and e not in v:d+=1;q={j for x in q for a in(1,-1,w,-w)if g[j:=x+a]!='#'}-v;v|=q
 o+=str(d*(e in v)or-1)+'\n'
O(G('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(o)
