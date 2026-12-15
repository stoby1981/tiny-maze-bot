import re,glob
f,=glob.glob('/input/*');w=open('/output'+f[6:-3]+'.out','w').write
for b in re.split('\\d.*',open(f).read())[2:]:
 c=b.find('\n',1);g=b+'#'*c;d={g.find('S'):0};q=[*d]
 for p in q:
  for o in-1,1,-c,c:
   if'#'<g[n:=p+o]and n not in d:d[n]=d[p]+1;q+=n,
 w(f"{d.get(g.find('E'),-1)}\n")