import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'query.py')).read())
rh=idx['GaussianFoundations.Main.riemann'];c=clo([rh]);ids=np.nonzero(c)[0]
print('RH closure',len(ids),collections.Counter(K[i] for i in ids)); print('axioms',[names[i] for i in ids if K[i]=='A'])
TOP={'AbcConjecture','AbelianVarieties','AlgebraicGeometry','AnabelianGeometry','ArtinConjecture','AutomorphicForms','ForMathlib','Functoriality','GaussianModel','Motives','PCurvature','PadicHodgeTheory','Reciprocity','Results','ZilberPink'}
def repo_file(i):  # None for Lean core and Mathlib, including their private helpers
    x=file(i);return x if x and x.split('/')[0] in TOP else None
f={i:repo_file(i) for i in ids};lib=[i for i in ids if f[i]]
print('from this repo',len(lib),'files',len({f[i] for i in lib})); print(collections.Counter('/'.join(f[i].split('/')[:3]) for i in lib).most_common(45))
print('theorems in repo part',sum(K[i]=='T' for i in lib)); 
odd=[(names[i],f[i]) for i in lib if not f[i].startswith('GaussianModel/Foundations')];print('outside Foundations',len(odd),odd[:20])
unk=[names[i] for i in ids if not f[i] and re.match(r'(Gaussian|Abc|_private\.Gauss)',names[i])];print('unmapped repo-ish',len(unk),unk[:5])
for t in ['GaussianFoundations.Seed.claim','GaussianFoundations.Join.weilBound','GaussianFoundations.CurvesHaveGraphs','AbcFoundations.Diagonal.diagonal']:
    if t in idx: print(t,'in RH closure:',bool(c[idx[t]]))
sc=idx['GaussianFoundations.Seed.claim'];u=users(sc);print('direct users of Seed.claim',[names[i] for i in u])
S=clo([sc]);sl=[i for i in np.nonzero(S)[0] if repo_file(i)];print('Seed.claim closure repo decls',len(sl))
wo=clo([rh],[sc]);print('repo decls of RH reachable without Seed.claim',sum(1 for i in np.nonzero(wo)[0] if f[i]), 'exclusive to seed', len(lib)-sum(1 for i in np.nonzero(wo)[0] if f[i]))
print('direct deps of weilBound',[names[j] for j in np.unique(E[O[idx['GaussianFoundations.Join.weilBound']]:O[idx['GaussianFoundations.Join.weilBound']+1]]) ][:40])
