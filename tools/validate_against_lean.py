"""Compare the export-derived graph with dependencies read directly from compiled .olean files.
Usage (from graph/): python3 validate_against_lean.py lean_edges.tsv"""
import numpy as np,sys,collections
O=np.fromfile('off.bin',np.uint64).astype(np.int64);E=np.memmap('edges.bin',np.int32,'r')
idx={};names=[];kind=[]
for i,l in enumerate(open('dn.tsv',encoding='utf8',errors='replace')):
    p=l.rstrip('\n').split('\t');names.append(p[1]);kind.append(p[0])
    for x in p[1:]: idx[x]=i
same=diff=absent=0;tot=0;ex=[];ks=collections.Counter()
for l in open(sys.argv[1],encoding='utf8'):
    n,m,k,t,v=l.rstrip('\n').split('\t')
    if k not in 'TDO': continue
    i=idx.get(n)
    if i is None or names[i]!=n: absent+=1;continue
    want={idx.get(x,-1) for x in (t+' '+v).split(' ') if x};have=set(E[O[i]:O[i+1]].tolist());ks[k]+=1;tot+=len(have)
    if want==have: same+=1
    else:
        diff+=1
        if len(ex)<5: ex.append((n,sorted(names[j] if j>=0 else '?' for j in want^have)[:4]))
print('compared',same+diff,dict(ks),'edges',tot,'| identical',same,'different',diff,'| compiled but not in the export (unused by Results)',absent);print(ex)
