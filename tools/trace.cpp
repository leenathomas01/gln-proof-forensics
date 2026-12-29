// trace: reachability vs. bottleneck analysis on the compact graph.
// Nodes are in export order, so every dependency has a smaller index than its user (checked below).
#include <bits/stdc++.h>
using namespace std; typedef int32_t I;
vector<uint64_t> O; vector<I> E; vector<string> nm; vector<char> kd; unordered_map<string,I> ix;
template<class T> vector<T> rd(const char*f){ifstream s(f,ios::binary|ios::ate);size_t n=s.tellg();vector<T>v(n/sizeof(T));s.seekg(0);s.read((char*)v.data(),n);return v;}
vector<char> reach(I r,const vector<I>&cut){vector<char>v(nm.size(),0);v[r]=1;for(I i=r;i>=0;i--)if(v[i]){if(find(cut.begin(),cut.end(),i)!=cut.end()){v[i]=0;continue;}for(auto k=O[i];k<O[i+1];k++)v[E[k]]=1;}for(I c:cut)v[c]=0;return v;}
int main(int c,char**a){O=rd<uint64_t>("off.bin");E=rd<I>("edges.bin");{ifstream f("dn.tsv");string l;I n=0;while(getline(f,l)){kd.push_back(l[0]);size_t p=2,q;bool first=true;do{q=l.find('\t',p);string s=l.substr(p,q==string::npos?q:q-p);if(first)nm.push_back(s);first=false;ix.emplace(s,n);p=q+1;}while(q!=string::npos);n++;}}
 I N=nm.size();size_t bad=0;for(I i=0;i<N;i++)for(auto k=O[i];k<O[i+1];k++)bad+=E[k]>=i&&E[k]!=i;printf("nodes %d edges %zu forward-edges %zu\n",N,E.size(),bad);
 auto id=[&](string s){auto t=ix.find(s);if(t==ix.end()){printf("missing %s\n",s.c_str());return -1;}return t->second;};string G="GaussianFoundations.";
 I seed=id(G+"Seed.claim"),fw=id(G+"instFirstChargedBitModelsExist"),wb=id(G+"Join.weilBound"),rh=id(G+"Main.riemann");
 vector<char> taint(N,0),trh(N,0);taint[seed]=1;trh[wb]=1;for(I i=0;i<N;i++)for(auto k=O[i];k<O[i+1];k++){taint[i]|=taint[E[k]];trh[i]|=trh[E[k]];}
 printf("declarations that transitively use seed: %ld; weilBound: %ld\n",count(taint.begin(),taint.end(),1),count(trh.begin(),trh.end(),1));
 {vector<char>nb(N,0);printf("direct users of seed:");for(I i=0;i<N;i++)for(auto k=O[i];k<O[i+1];k++)if(E[k]==seed){printf(" %s",nm[i].c_str());break;}puts("");}
 vector<string> R={G+"Main.riemann"};for(I i=0;i<N;i++)if(kd[i]=='T'&&!nm[i].compare(0,8,"Results.")&&count(nm[i].begin(),nm[i].end(),'.')==1)R.push_back(nm[i]);
 for(auto&rn:R){I r=id(rn);auto v=reach(r,{});long tot=0,t1=0,t2=0;for(I i=0;i<=r;i++)if(v[i]){tot++;t1+=taint[i];t2+=trh[i];}
  auto has=[&](vector<I> cut,I t){return (int)reach(r,cut)[t];};
  printf("\n%s closure=%ld using_seed=%ld using_primebound=%ld",rn.c_str(),tot,t1,t2);if(!v[seed]){puts(" NO SEED");continue;}
  printf(" | seed reachable after cutting: RH+primebound=%d first_world=%d first_world+maass=%d",r==rh?-1:has({rh,wb},seed),has({fw},seed),has({fw,id("Maass.HardSubspace₂.MatrixWeightRulesCost.exists_mul_sq_mul_bits_le_one"),id("Maass.HardSubspace₂.MatrixWeightRulesCost.instHasCostBitMergeColengthBound")},seed));
  // dominators from root r
  vector<I> dom(N,-1),dep(N,0);dom[r]=r;for(I i=r;i>=0;i--)if(dom[i]>=0)for(auto k=O[i];k<O[i+1];k++){I j=E[k];if(j==i)continue;if(dom[j]<0){dom[j]=i;}else{I x=dom[j],y=i;while(x!=y){if(x<y)x=dom[x];else y=dom[y];}dom[j]=x;}}
  vector<I> sz(N,0);for(I i=0;i<=r;i++)if(dom[i]>=0){sz[i]++;if(i!=r)sz[dom[i]]+=sz[i];}
  auto chain=[&](I t){if(dom[t]<0)return;printf("\n  must pass to reach %s:",nm[t].c_str());vector<I>p;for(I x=t;x!=r;x=dom[x])p.push_back(x);p.push_back(r);for(size_t q=p.size();q--;)printf(" > %s[%d]",nm[p[q]].c_str(),sz[p[q]]);};
  chain(seed);if(r!=rh&&v[wb])chain(wb);puts("");}
}
