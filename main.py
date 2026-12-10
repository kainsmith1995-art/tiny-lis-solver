import bisect,glob
f=glob.glob('/input/*')[0]
for _ in range(t):
 n=int(a[p]);p+=1;d=[]
 for x in map(int,a[p:p+n]):
  i=bisect.bisect_left(d,x)
  if i==len(d):d.append(x)
  else:d[i]=x
 p+=n;r.append(str(len(d)))
open('/output/'+f.rsplit('/',1)[1][:-3]+'.out','w').write('\n'.join(r))
