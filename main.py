import bisect,glob,os
q=glob.glob(os.getenv('MAKEFUN_INPUT_DIR','/input')+'/*')[0];f=open(q);t=int(f.readline());r=[]
for _ in range(t):
 n=int(f.readline());d=[]
 for x in map(int,f.readline().split()):
  i=bisect.bisect_left(d,x)
  if i==len(d):d.append(x)
  else:d[i]=x
 r.append(str(len(d)))
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+q.rsplit('/',1)[1][:-3]+'.out','w').write('\n'.join(r))
