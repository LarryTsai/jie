# 同步小工具：sub(檔,[(舊,新)...]) 逐項替換一次；row(列號,[(舊,新)...]) 只改總覽該列；index(D號,整行)
import io
def _r(p): return open(p,encoding='utf8',newline='').read()
def _w(p,s): open(p,'w',encoding='utf8',newline='').write(s)
def sub(p,prs):
    s=_r(p)
    for a,b in prs:
        assert a in s,(p,a); s=s.replace(a,b,1)
    _w(p,s)
OV='大綱/全書故事順序總覽.md'; IX='決策/01_決策紀錄/README.md'
def row(n,prs):
    L=_r(OV).split('\n'); i=[k for k,l in enumerate(L) if l.startswith('| %s |'%n)][0]
    for a,b in prs:
        assert a in L[i],a; L[i]=L[i].replace(a,b,1)
    _w(OV,'\n'.join(L))
def index(d,line):
    s=_r(IX); assert '- [%s：'%d not in s
    L=s.split('\n'); n=int(d[1:])
    pos=[k for k,x in enumerate(L) if x.startswith('- [D') and x[4:7].isdigit() and 216<int(x[4:7])<n]
    L.insert(max(pos)+1,line); _w(IX,'\n'.join(L))
