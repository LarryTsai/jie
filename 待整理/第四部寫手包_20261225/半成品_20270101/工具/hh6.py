import glob,sys
sys.stdout.reconfigure(encoding='utf8')
F={}; bad=[0]
def G(q):
    x=glob.glob(q); assert len(x)==1,(q,x); return x[0].replace('\\','/')
def g(p):
    if p not in F: F[p]=open(p,encoding='utf8',newline='').read()
    return F[p]
def r(p,a,b,n=1):
    s=g(p)
    if '\r\n' in s: a=a.replace('\n','\r\n'); b=b.replace('\n','\r\n')
    c=s.count(a)
    if c!=n: bad[0]+=1; print('!!',c,p[-40:],a[:60]); return
    F[p]=s.replace(a,b)
def save():
    if bad[0]: print('NOT SAVED',bad[0]); return
    for p,s in F.items(): open(p,'w',encoding='utf8',newline='').write(s)
    print('saved',*F,sep='\n ')
