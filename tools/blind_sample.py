import re,os,random,collections
R=os.environ['GLN']  # path to a gln checkout
C=open(R+'/Challenge.lean').read()
print('### 1 anchors in Challenge.lean')
for k in ['riemannZeta','_root_.RiemannHypothesis','completedRiemannZeta','DirichletCharacter','LFunction','LSeries','ModularForm','CuspForm','WeierstrassCurve','Scheme','NumberField','HeightOneSpectrum','adicCompletion','AdeleRing','InfinitePlace','AlgebraicClosure','PadicAlgCl','GaloisRep','Gal(','AbelianVariety','haar','analyticOrder','IsSmooth','GeometricallyConnected','EtaleCohomology']:
    print(k,len(re.findall(re.escape(k)+(r'\b' if k[-1]!='(' else ''),C)),end='; ')
d=collections.Counter(re.findall(r'(?m)^(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable |nonrec )*(theorem|lemma|def|abbrev|structure|class|instance|inductive|axiom|opaque)\b',C));print('\n',d,'epsilon',C.count('Classical.epsilon'),'choose',len(re.findall(r'Classical\.choose|\.choose\b',C)))
for m in re.finditer(r'(?m)^(?:noncomputable )?(?:def|structure|class|abbrev) \S*(?:LFunction|Zeta|Scheme|Variety|Selberg)\S*.*',C): pass
names=re.findall(r'(?m)^(?:noncomputable )?(?:def|structure|class|abbrev) (\S*(?:LFunction|Zeta|Curve|Variety|GaloisRep)\S*)',C);print('own versions:',len(names),names[:40])
print('\n### 2 RH chain')
seen=set();st=['GaussianModel.Foundations.RiemannHypothesisAndCodes']
while st:
    m=st.pop();p=R+'/'+m.replace('.','/')+'.lean'
    if m in seen or not os.path.exists(p): continue
    seen.add(m)
    st+= [l.split()[-1] for l in open(p) if l.startswith('import ')]
th=[];lines=0
for m in sorted(seen):
    t=open(R+'/'+m.replace('.','/')+'.lean').read();lines+=t.count('\n')
    for b in re.split(r'\n\s*\n',t):
        x=re.match(r'(?:@\[[^\]]*\]\s*)?(?:variable .*\n|omit .*\n|include .*\n)*(?:private |protected |nonrec )*theorem (\S+)',b)
        if x: th.append((m,x.group(1),b))
one=sum(1 for a in th if a[2].count('\n')==0);triv=[a for a in th if re.search(r':\s*True\s*:=',a[2])]
print('files',len(seen),'lines',lines,'theorems',len(th),'single-line',one,'True-statements',len(triv))
ln=sorted(a[2].count('\n')+1 for a in th);print('median lines',ln[len(ln)//2],'p90',ln[int(.9*len(ln))],'max',ln[-1])
random.seed(20261229)
for a in random.sample(th,10): print('\n--',a[0],'::',a[1],'| lines',a[2].count('\n')+1,'\n',a[2][:900])
print('\nWarnings: sorry/axiom in chain', sum(len(re.findall(r'\b(sorry|native_decide)\b|^axiom ',open(R+'/'+m.replace('.','/')+'.lean').read(),re.M)) for m in seen))
