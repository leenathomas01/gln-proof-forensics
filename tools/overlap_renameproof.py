import os,re,random,collections
G=os.environ['GLN'];C=os.environ['CMP']
def files(r):
    for d,ds,fs in os.walk(r):
        if '.git' in ds: ds.remove('.git')
        for f in fs:
            if f.endswith('.lean') and f!='Challenge.lean': yield os.path.join(d,f)
norm=lambda l:' '.join(l.split())
A={}
sk=set()
idr=re.compile(r"[A-Za-z_α-ωΑ-Ω𝔞-𝔷𝓐-𝔃₀-₉][\w'₀-₉.!?α-ω]*")
def skel(l):
    s=idr.sub('x',l); return s if len(l)>=90 and len(re.sub(r'[x\s]','',s))>=22 else None
for f in files(C+'/aac/projects'):
    for l in open(f,errors='replace'):
        l=norm(l)
        if len(l)<70 or l.startswith(('import','open','set_option','--','variable')): continue
        A.setdefault(hash(l),f)
        s=skel(l)
        if s: sk.add(hash(s))
def sks(p):
    S=set()
    for f in files(p):
        for l in open(f,errors='replace'):
            s=skel(norm(l))
            if s: S.add(hash(s))
    return S
ctl=sks(C+'/sernau')
print('skeletons aac',len(sk),'sernau',len(ctl))
random.seed(20261229)
hit=collections.defaultdict(list);cnt=collections.defaultdict(collections.Counter)
chain=set();st=['GaussianModel.Foundations.RiemannHypothesisAndCodes']
while st:
    m=st.pop();p=G+'/'+m.replace('.','/')+'.lean'
    if m in chain or not os.path.exists(p): continue
    chain.add(m); st+=[l.split()[-1] for l in open(p) if l.startswith('import ')]
chain={G+'/'+m.replace('.','/')+'.lean' for m in chain}
for f in files(G):
    t='RHCHAIN' if f in chain else os.path.relpath(f,G).split('/')[0]
    for l in open(f,errors='replace'):
        l=norm(l);s=skel(l)
        if s:
            cnt[t]['n']+=1;cnt[t]['aac']+=hash(s) in sk;cnt[t]['ctl']+=hash(s) in ctl
        if t in('ZilberPink','AbcConjecture') and len(l)>=90 and hash(l) in A: hit[t].append((f[len(G)+1:],A[hash(l)][len(C)+14:],l))
for t,c in sorted(cnt.items()): print(f"{t:20s} n {c['n']:8d} rename-proof match aac {100*c['aac']/c['n']:5.1f}%  control {100*c['ctl']/c['n']:5.1f}%")
for t in hit:
    print('\n##',t,len(hit[t]))
    for x in random.sample(hit[t],6): print(x[0],'\n   <->',x[1],'\n   ',x[2][:260])
