import os,re,sys,collections,hashlib
G=os.environ['GLN'];C=os.environ['CMP']
def files(r):
    for d,ds,fs in os.walk(r):
        if '.git' in ds: ds.remove('.git')
        for f in fs:
            if f.endswith('.lean') and f!='Challenge.lean': yield os.path.join(d,f)
def sig(l):
    l=' '.join(l.split())
    if len(l)<70 or l.startswith(('import','open','set_option','--','variable')): return None
    return l
def h(s): return hash(s)
import subprocess
srcs={'aac':C+'/aac/projects','sernau':C+'/sernau','lcrh':C+'/lcrh'}
sets={}
for k,p in srcs.items():
    s=set()
    for f in files(p):
        for l in open(f,errors='replace'):
            x=sig(l)
            if x: s.add(h(x))
    sets[k]=s; print(k,'distinct long lines',len(s),flush=True)
per=collections.defaultdict(collections.Counter);samefile=0;ex=[]
abase={}
for f in files(srcs['aac']):
    b=open(f,'rb').read(); abase[hashlib.sha1(b'\n'.join(x for x in b.split(b'\n') if not x.startswith(b'import'))).digest()]=f
chain=collections.Counter()
for f in files(G):
    rel=os.path.relpath(f,G);top=rel.split('/')[0] if not rel.startswith('GaussianModel') else '/'.join(rel.split('/')[:2])
    b=open(f,'rb').read()
    k=hashlib.sha1(b'\n'.join(x for x in b.split(b'\n') if not x.startswith(b'import'))).digest()
    per[top]['files']+=1
    if k in abase: per[top]['same']+=1; ex.append((rel,abase[k][len(srcs['aac'])+1:]))
    for l in b.decode(errors='replace').split('\n'):
        x=sig(l)
        if x:
            q=h(x);per[top]['n']+=1
            for s in sets:
                if q in sets[s]: per[top][s]+=1
tot=collections.Counter()
for t,c in sorted(per.items(),key=lambda x:-x[1]['n']):
    tot.update(c)
    print(f"{t:45s} files {c['files']:6d} identical {c['same']:6d} longlines {c['n']:8d} aac {100*c['aac']/max(1,c['n']):5.1f}% sernau {100*c['sernau']/max(1,c['n']):5.2f}% lcrh {100*c['lcrh']/max(1,c['n']):5.2f}%")
print(dict(tot)); print(ex[:12])
