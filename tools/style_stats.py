import sys,os,re,random,statistics as S,collections
def files(r):
    for d,ds,fs in os.walk(r):
        if '.git' in ds: ds.remove('.git')
        for f in fs:
            if f.endswith('.lean') and f!='Challenge.lean': yield os.path.join(d,f)
decl=re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable |nonrec )*(theorem|lemma|def|abbrev|structure|class|instance|inductive)\b',re.M)
for r in sys.argv[1:]:
    L=[];W=[];c=collections.Counter();lc=0
    for f in files(r):
        t=open(f,errors='replace').read(); ls=t.split('\n');L.append(len(ls))
        c['comment']+=len(re.findall(r'(?m)^\s*--',t));c['doc']+=t.count('/--')+t.count('/-!')
        c['sorry']+=len(re.findall(r'\bsorry\b',t));c['axiom']+=len(re.findall(r'(?m)^\s*axiom ',t));c['native']+=t.count('native_decide')
        c['by']+=len(re.findall(r'\bby\b',t));c['unsafe']+=len(re.findall(r'(?m)^\s*(unsafe|opaque|implemented_by)',t))
        c['grind']+=len(re.findall(r'\bgrind\b',t));c['aesop']+=t.count('aesop');c['simp']+=len(re.findall(r'\bsimpa?\b',t));c['chars']+=len(t);c['over100']+=sum(len(x)>100 for x in ls)
        for k in decl.findall(t): c['d_'+k]+=1
    n=sum(L);q=S.quantiles(L,n=10)
    print('\n##',r,'files',len(L),'lines',n,'median',S.median(L),'p10/p90',q[0],q[-1],'max',max(L))
    print({k:v for k,v in c.items()}); print('per 1k lines: simp %.1f grind %.2f aesop %.2f comments+docs %.2f over100 %.1f%%'%(1e3*c['simp']/n,1e3*c['grind']/n,1e3*c['aesop']/n,1e3*(c['comment']+c['doc'])/n,100*c['over100']/n))
