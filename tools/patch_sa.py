# Soßen & Dressings: eigener Filter, nicht im Wochenvorschlag
p='app/index.html';s=open(p,encoding='utf8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("['tm','Mit Thermomix']]","['tm','Mit Thermomix'],['sa','Soßen & Dressings']]")
rep("if(flt==='mach')l=l.filter(o=>!o.m);","if(flt==='sa')l=l.filter(o=>o.r.sa);else if(!ql)l=l.filter(o=>!o.r.sa);if(flt==='mach')l=l.filter(o=>!o.m);")
rep("for(const r of R){if(r.sw||","for(const r of R){if(r.sw||r.sa||")
rep("if(r&&!e.rest&&!r.sw)tags","if(r&&!e.rest&&!r.sw&&!r.sa)tags")
rep("R.filter(r=>!r.sw&&(S.fav","R.filter(r=>!r.sw&&!r.sa&&(S.fav")
rep("(r.sw&&sh.s!=='m'?5:0)","(r.sw&&sh.s!=='m'?5:0)+(r.sa?20:0)")
open(p,'w',encoding='utf8').write(s)
