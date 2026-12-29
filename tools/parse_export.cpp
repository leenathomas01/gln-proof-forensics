#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <string>
#include <vector>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
#include <algorithm>
using namespace std; typedef uint32_t u; typedef uint64_t U;
const u NO=0xFFFFFFFF, OV=0xFFFFFFFE; const U CAP=2600000000ull;
u*E; vector<uint64_t> bits(CAP/64+1); struct O{u c[3];u nm;}; vector<O> ov; vector<u> cstamp; u stamp=0;
static inline U num(const char*&p){while(*p<'0'||*p>'9')p++;U v=0;while(*p>='0'&&*p<='9')v=v*10+(*p++-'0');return v;}
static inline U key(const char*l,const char*k){const char*p=strstr(l,k);if(!p){fprintf(stderr,"missing %s in %.200s\n",k,l);exit(1);}p+=strlen(k);return num(p);}
vector<u> st,touched,deps; U visits=0;
void hit(u n){if(n>=cstamp.size())cstamp.resize(n*2+1000);if(cstamp[n]!=stamp){cstamp[n]=stamp;deps.push_back(n);}}
void walk(u r){st.push_back(r);while(!st.empty()){u e=st.back();st.pop_back();if(e==NO)continue;U w=e>>6,b=1ull<<(e&63);if(bits[w]&b)continue;bits[w]|=b;touched.push_back(e);visits++;
 u a=E[2*(U)e],c=E[2*(U)e+1]; if(c==OV){O&o=ov[a];for(u x:o.c)st.push_back(x);if(o.nm!=NO)hit(o.nm);} else if(a==NO){if(c!=NO)hit(c);} else {st.push_back(a);st.push_back(c);}}}
void begin(){stamp++;deps.clear();} void endd(){for(u e:touched)bits[e>>6]=0;touched.clear();}
int main(int c,char**v){int fd=open("exprs.bin",O_RDWR|O_CREAT|O_TRUNC,0600);if(ftruncate(fd,CAP*8))return 1;E=(u*)mmap(0,CAP*8,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0);
 FILE*fn=fopen("names.tsv","w"),*fo=fopen("decls.tsv","w");char*l=0;size_t cap=0;ssize_t n;U ln=0,ne=0,nd=0;setvbuf(stdin,0,_IOFBF,1<<22);
 auto dump=[&](const char*k,const vector<u>&names,u nt){fprintf(fo,"%s\t",k);for(size_t i=0;i<names.size();i++)fprintf(fo,"%s%u",i?",":"",names[i]);fprintf(fo,"\t%u\t",nt);for(size_t i=0;i<deps.size();i++)fprintf(fo,"%s%u",i?" ":"",deps[i]);fputc('\n',fo);nd++;};
 while((n=getline(&l,&cap,stdin))>0){ln++;if(ln%100000000==0){fprintf(stderr,"%llu M lines, exprs %llu decls %llu visits %llu\n",(unsigned long long)ln/1000000,(unsigned long long)ne,(unsigned long long)nd,(unsigned long long)visits);}
  const char*p=l+2; u a=NO,b=NO; U id;
  if(!strncmp(p,"app\"",4)){p+=4;a=num(p);b=num(p);id=num(p);}
  else if(!strncmp(p,"bvar",4)||!strncmp(p,"sort",4)){id=key(l,"\"ie\":");}
  else if(!strncmp(p,"const\"",6)){p+=6;b=num(p);id=key(p,"\"ie\":");}
  else if(!strncmp(p,"forallE",7)){b=key(l,"\"body\":");a=key(l,"\"type\":");id=key(l,"\"ie\":");}
  else if(!strncmp(p,"in\"",3)){p+=3;u i=num(p);const char*s=strstr(p,"\"str\":{");u pre=key(l,"\"pre\":");if(s){const char*q=strstr(s,"\"str\":\"");fprintf(fn,"%u\t%u\t%.*s\n",i,pre,(int)(strlen(q+7)-4>0?strlen(q+7)-4:0),q+7);}else fprintf(fn,"%u\t%u\t%llu\n",i,pre,(unsigned long long)key(l,"\"i\":"));continue;}
  else if(!strncmp(p,"ie\"",3)){p+=3;id=num(p);if(!strncmp(p,",\"lam\"",6)){b=key(p,"\"body\":");a=key(p,"\"type\":");}
    else if(!strncmp(p,",\"letE\"",7)){O o={{(u)key(p,"\"body\":"),(u)key(p,"\"type\":"),(u)key(p,"\"value\":")},NO};a=ov.size();ov.push_back(o);b=OV;}
    else if(!strncmp(p,",\"proj\"",7)){O o={{(u)key(p,"\"struct\":"),NO,NO},(u)key(p,"\"typeName\":")};a=ov.size();ov.push_back(o);b=OV;}
    else if(!strncmp(p,",\"mdata\"",8)){a=key(p,"\"expr\":");b=a;}
    else if(strncmp(p,",\"strVal\"",9)&&strncmp(p,",\"natVal\"",9)&&strncmp(p,",\"sort\"",7)){fprintf(stderr,"? %.200s",l);return 1;}}
  else if(!strncmp(p,"il\"",3)||!strncmp(p,"meta",4))continue;
  else if(!strncmp(p,"thm\"",4)||!strncmp(p,"def\"",4)||!strncmp(p,"opaque\"",7)||!strncmp(p,"axiom\"",6)||!strncmp(p,"quot\"",5)){begin();u nm=key(l,"\"name\":");walk(key(l,"\"type\":"));u nt=deps.size();if(strstr(l,"\"value\":"))walk(key(l,"\"value\":"));endd();char k[2]={(char)toupper(p[0]),0};dump(k,{nm},nt);continue;}
  else if(!strncmp(p,"inductive",9)){begin();vector<u> ns;const char*q=l;while((q=strstr(q,"\"type\":"))){q+=7;walk(num(q));}q=l;while((q=strstr(q,"\"rhs\":"))){q+=6;walk(num(q));}
    const char*T=strstr(l,"\"types\":[");q=T;while((q=strstr(q,"\"name\":"))){q+=7;ns.push_back(num(q));}q=l;while((q=strstr(q,"\"name\":"))&&q<T){q+=7;ns.push_back(num(q));}endd();u nt=deps.size();dump("I",ns,nt);continue;}
  else{fprintf(stderr,"?? %.200s",l);return 1;}
  if(id>=CAP){fprintf(stderr,"cap\n");return 1;}E[2*id]=a;E[2*id+1]=b;ne++;}
 fclose(fn);fclose(fo);fprintf(stderr,"DONE lines %llu exprs %llu decls %llu visits %llu\n",(unsigned long long)ln,(unsigned long long)ne,(unsigned long long)nd,(unsigned long long)visits);}
