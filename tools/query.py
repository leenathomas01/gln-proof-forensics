import numpy as np,re,pickle,collections,sys
O=np.fromfile('off.bin',np.uint64).astype(np.int64);E=np.memmap('edges.bin',np.int32,'r');NT=np.fromfile('nt.bin',np.uint32).astype(np.int64)
names=[];K=[]; idx={}
for i,l in enumerate(open('dn.tsv',encoding='utf8',errors='replace')):
    p=l.rstrip('\n').split('\t');K.append(p[0]);names.append(p[1])
    for x in p[1:]: idx[x]=i
src=dict(l.rstrip('\n').split('\t') for l in open('sources.tsv',encoding='utf8'))
def file(i):
    n=names[i]
    if n.startswith('_private.'):
        m=re.match(r'_private\.(.*?)\.0\.(.*)',n)
        if m: return m.group(1).replace('.','/')+'.lean'
    s=n
    while s:
        if s in src: return src[s]
        if '.' not in s: return None
        s=s.rsplit('.',1)[0]
    return None
def clo(roots,cut=()):
    vis=np.zeros(len(names),bool);cut=set(cut);fr=[r for r in roots if r not in cut]
    vis[fr]=True;st=list(fr);pos=0
    while pos<len(st):
        i=st[pos];pos+=1
        for j in np.unique(E[O[i]:O[i+1]]):
            if not vis[j] and int(j) not in cut: vis[j]=True;st.append(int(j))
    return vis
def users(t):
    hit=np.nonzero(np.asarray(E)==t)[0];return np.unique(np.searchsorted(O,hit,'right')-1)
