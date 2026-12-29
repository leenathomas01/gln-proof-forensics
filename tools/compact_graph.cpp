// compact graph: usage g  -> writes edges.bin(CSR), kinds; names resolved to file names.full (id\tname) only for decl ids
#include <bits/stdc++.h>
using namespace std; typedef uint32_t u;
int main(){vector<u> par(1,0);vector<u> off(1,0),len(1,0);string pool;{ifstream f("names.tsv");string l;while(getline(f,l)){size_t a=l.find('\t'),b=l.find('\t',a+1);u i=stoul(l),p=stoul(l.substr(a+1));if(par.size()<=i){par.resize(i+1);off.resize(i+1);len.resize(i+1);}par[i]=p;off[i]=pool.size();len[i]=l.size()-b-1;pool.append(l,b+1,string::npos);}}
 auto full=[&](u i){vector<u>s;while(i){s.push_back(i);i=par[i];}string r;for(size_t k=s.size();k--;){if(!r.empty())r+='.';r.append(pool,off[s[k]],len[s[k]]);}return r;};
 vector<int> node(par.size(),-1);FILE*f=fopen("decls.tsv","r");char*l=0;size_t c=0;ofstream dn("dn.tsv");u n=0;
 while(getline(&l,&c,f)>0){char*p=l+2;u first=strtoul(p,&p,10);node[first]=n;string al;while(*p==','){u x=strtoul(p+1,&p,10);node[x]=n;al+="\t"+full(x);}dn<<l[0]<<'\t'<<full(first)<<al<<'\n';n++;}
 rewind(f);ofstream E("edges.bin",ios::binary),O("off.bin",ios::binary),T("nt.bin",ios::binary);uint64_t o=0;O.write((char*)&o,8);
 while(getline(&l,&c,f)>0){char*p=l+2;while(*p!='\t')p++;p++;u nt=strtoul(p,&p,10);T.write((char*)&nt,4);p++;while(*p&&*p!='\n'){u x=strtoul(p,&p,10);int y=node[x];if(y<0){cerr<<"no node "<<full(x)<<"\n";y=0;}E.write((char*)&y,4);o++;while(*p==' ')p++;}O.write((char*)&o,8);}
 cerr<<n<<" nodes "<<o<<" edges\n";}
