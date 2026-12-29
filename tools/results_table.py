import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'query.py')).read())
TOP={'AbcConjecture','AbelianVarieties','AlgebraicGeometry','AnabelianGeometry','ArtinConjecture','AutomorphicForms','ForMathlib','Functoriality','GaussianModel','Motives','PCurvature','PadicHodgeTheory','Reciprocity','Results','ZilberPink'}
top=lambda i:(lambda f:f.split('/')[0] if f and f.split('/')[0] in TOP else None)(file(i))
rh=idx['GaussianFoundations.Main.riemann'];c=clo([rh]);ids=np.nonzero(c)[0]
b=collections.defaultdict(list)
for i in ids:
    t=top(i)
    if t: b[t].append(i)
print('RH repo decls',{k:len(v) for k,v in b.items()},'files',len({file(i) for v in b.values() for i in v}))
for k,v in b.items():
    if k!='GaussianModel': print(k,[(names[i],file(i)) for i in v][:8])
print('GaussianModel outside Foundations',collections.Counter('/'.join(file(i).split('/')[:2]) for i in b['GaussianModel']))
key={'planar seed':'GaussianFoundations.Seed.claim','WeilBound(all K)':'GaussianFoundations.Join.weilBound','Mathlib-RH proof':'GaussianFoundations.Main.riemann','inherited diagonal':'AbcFoundations.Diagonal.diagonal'}
key={k:idx[v] for k,v in key.items() if v in idx};print('keys present in export',list(key))
print('AbcFoundations decls exported',sum(1 for n in names if n.startswith('AbcFoundations')))
res=[i for i,n in enumerate(names) if n.startswith('Results.') and n.count('.')==1 and K[i]=='T']
print('n results',len(res));tops=['GaussianModel','ArtinConjecture','Functoriality','Reciprocity','AnabelianGeometry','AbcConjecture','ZilberPink','PCurvature']
for r in res:
    v=clo([r]);T=clo(np.unique(E[O[r]:O[r]+NT[r]]).tolist())
    cc=collections.Counter(top(i) for i in np.nonzero(v&~c)[0]) 
    print(f"{names[r][8:]:46s}",' '.join(f"{k}={'Y' if v[j] else '-'}" for k,j in key.items()),'stmt-only-seed' if T[key['planar seed']] else '', 'decls',int(v.sum()),{t:cc[t] for t in tops if cc[t]})
