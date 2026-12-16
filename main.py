import glob,re
f,=glob.glob('/input/*');w=open(f.replace('in','out'),'w')
for b in re.split('\d.*',open(f).read())[2:]:
 c=b.find('\n',1);g=b+'#'*c;d={g.find('S'):0};Q=[*d]
 for P in Q:
  for o in-1,1,-c,c:
   if('#'<g[n:=P+o])>(n in d):d[n]=d[P]+1;Q+=n,
 print(d.get(g.find('E'),-1),file=w)