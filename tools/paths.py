import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'query.py')).read())
from collections import deque
def path(a,b):
    prev={a:None};q=deque([a])
    while q:
        i=q.popleft()
        if i==b: break
        for j in E[O[i]:O[i+1]]:
            j=int(j)
            if j not in prev: prev[j]=i;q.append(j)
    if b not in prev: return None
    p=[];x=b
    while x is not None: p.append(names[x]);x=prev[x]
    return p[::-1]
sc=idx['GaussianFoundations.Seed.claim'];rh=idx['GaussianFoundations.Main.riemann']
for r in ['p_curvature_theorem','section_conjecture_theorem','galois_to_automorphic']:
    print('\n',r,'-> RH:');[print('   ',x) for x in path(idx['Results.'+r],rh)]
d=idx['AbcFoundations.Diagonal.diagonal'];print('\nsection -> inherited diagonal');[print('   ',x) for x in path(idx['Results.section_conjecture_theorem'],d)]
print('users of diagonal',[names[i] for i in users(d)]);print('direct users of Main.riemann',[names[i] for i in users(rh)][:20]);w=idx['GaussianFoundations.Join.weilBound'];u=users(w);print('direct users of weilBound',len(u),[(names[i],file(i)) for i in u][:40])
f1=idx['GaussianFoundations.instFirstChargedBitModelsExist'];print('users of first world',len(users(f1)),[names[i] for i in users(f1)][:12])
# exclusive subtree sizes under weilBound for its major inputs
R=np.nonzero(clo([rh]))[0];isr={int(i) for i in R if (file(i) or '').startswith('GaussianModel')}
print('RH GaussianModel decls',len(isr))
for t in ['Seed.claim','instFirstChargedBitModelsExist','instHasLimits','RiemannRochFamily.instRiemannRoch','instCurvesHaveGraphs','codesGiveCurves','codesGiveWeil','Curve.weilInequality','Theta.weilBound']:
    n=idx.get('GaussianFoundations.'+t)
    if n is None: print(t,'?');continue
    a=clo([rh],[n]);b=clo([n]);print(f"{t:40s} own closure {sum(1 for i in isr if b[i]):6d}  used only via it {sum(1 for i in isr if not a[i]):6d}")
for a in ['RiemannRochFamily.instRiemannRoch','instCurvesHaveGraphs','instHasLimits','codesGiveWeil']:
    print(a,'uses seed:',bool(clo([idx['GaussianFoundations.'+a]])[sc]))
