import glob,re
f,=glob.glob('/input/*');w=open('/output'+f[6:-3]+'.out','w').write
for b in re.split('\d+ \d+',open(f).read())[1:]:
 c=b.find('\n',1);g=b+'#'*c;d={g.find('S'):0};q=[*d]
 for p in q:
  for n in p-1,p+1,p-c,p+c:
   if g[n]>'#'and n not in d:d[n]=d[p]+1;q+=n,
 w('%s\n'%d.get(g.find('E'),-1))