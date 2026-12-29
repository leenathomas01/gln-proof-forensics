import os,re,pickle
import sys
R=os.path.abspath(sys.argv[1])  # path to a gln checkout; run from the graph/ folder
# source index
src={}
rx=re.compile(r'^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec|public|partial|unsafe|local|scoped) )*(theorem|lemma|def|abbrev|structure|class inductive|class|instance|inductive|opaque)\s+([^\s:({\[⦃]+)')
for d,ds,fs in os.walk(R):
    if '.git' in ds: ds.remove('.git')
    for f in fs:
        if not f.endswith('.lean') or f=='Challenge.lean': continue
        p=os.path.join(d,f);rel=p[len(R)+1:];st=[]
        for l in open(p,encoding='utf8',errors='replace'):
            if l.startswith('namespace '): st.append(l.split()[1]);continue
            if re.match(r'(noncomputable |public |@\[expose\] )*section\b',l): st.append('');continue
            if re.match(r'end\b',l):
                if st: st.pop()
                continue
            m=rx.match(l)
            if m:
                n=m.group(2);n=n[7:] if n.startswith('_root_.') else '.'.join([x for x in st if x]+[n])
                src.setdefault(n,rel)
open('sources.tsv','w',encoding='utf8').writelines(f'{k}\t{v}\n' for k,v in src.items());print('src names',len(src))
