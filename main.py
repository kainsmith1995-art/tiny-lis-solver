import bisect,glob,os
f=glob.glob(os.getenv('MAKEFUN_INPUT_DIR','/input')+'/*')[0]
a=open(f).read().split();t=int(a[0]);p=1;r=[]
for _ in range(t):
 n=int(a[p]);p+=1;d=[]
 for x in map(int,a[p:p+n]):
  i=bisect.bisect_left(d,x)
  if i==len(d):d.append(x)
  else:d[i]=x
 p+=n;r.append(str(len(d)))
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f.rsplit('/',1)[1][:-3]+'.out','w').write('\n'.join(r))
