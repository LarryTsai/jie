# 用法：python commit_own.py <訊息檔> <總覽列號,逗號> <決策號,逗號> <自己的路徑...>
# 共用檔（總覽、決策索引）只提交自己的列，其他 session 未提交的改動留在工作區。
import sys,os,subprocess,tempfile
msg,rows,ds,*paths=sys.argv[1:]
if not all(x.strip().rstrip('/') not in ('','.','*') for x in paths) or (not paths and rows=='-' and ds=='-'): sys.exit('路徑是空的或指到整個庫，不提交')
OV='大綱/全書故事順序總覽.md'; IX='決策/01_決策紀錄/README.md'
env=dict(os.environ,GIT_INDEX_FILE=os.path.join(tempfile.mkdtemp(),'index'))
def g(*a,inp=None): return subprocess.run(['git','-c','core.quotepath=false',*a],env=env,input=inp,stdout=subprocess.PIPE,check=True).stdout
BASE=g('rev-parse','HEAD').decode().strip()
g('read-tree',BASE)
if paths: g('add','-A','--',*paths)  # 沒給路徑時 git add -A 會掃整個庫
def put(p,fn):
    head=g('show',BASE+':'+p).decode('utf8').replace('\r\n','\n'); work=open(p,encoding='utf8',newline='').read().replace('\r\n','\n')
    new=fn(head.split('\n'),work.split('\n'))
    h=g('hash-object','-w','--stdin',inp='\n'.join(new).encode('utf8')).decode().strip()
    g('update-index','--cacheinfo','100644,%s,%s'%(h,p))
def ov(h,w):
    for r in [x for x in rows.split(',') if x and x!='-']:
        k='| %s |'%r
        i=[n for n,l in enumerate(h) if l.startswith(k)]; j=[l for l in w if l.startswith(k)]
        assert j,r
        if i: h[i[0]]=j[0]
        else:  # 新列：插在工作區前一列之後
            p=w[w.index(j[0])-1].split(' | ')[0]+' | '
            h.insert([n for n,l in enumerate(h) if l.startswith(p)][0]+1,j[0])
    return h
def ix(h,w):
    for d in [x for x in ds.split(',') if x and x!='-']:
        l=[x for x in w if x.startswith('- [%s：'%d)][0]
        i=[n for n,x in enumerate(h) if x.startswith('- [%s：'%d)]
        if i: h[i[0]]=l; continue
        num=int(d[1:]); pos=[n for n,x in enumerate(h) if x.startswith('- [D') and x[4:7].isdigit() and int(x[4:7])<num and int(x[4:7])>216]
        h.insert(max(pos)+1,l)
    return h
if rows!='-': put(OV,ov)
if ds!='-': put(IX,ix)
print(g('diff','--cached','--stat',BASE).decode('utf8'))
tree=g('write-tree').decode().strip()
new=g('commit-tree',tree,'-p',BASE,'-F',msg).decode().strip()
g('update-ref','-m','commit (commit_own)','refs/heads/main',new,BASE)  # HEAD 已被別人推進就會失敗，重跑即可
import time  # 共用索引要跟上 HEAD；撞到 index.lock 就重試，否則別人整批提交會退回這次的改動
for t in range(4):
    if subprocess.run(['git','reset','-q','HEAD','--',OV,IX,*paths]).returncode==0: break
    time.sleep(2)
else: print('警告：共用索引沒更新，請重跑 git reset -q HEAD -- <這次的路徑>')
print(subprocess.run(['git','push','origin','main'],capture_output=True,text=True).stderr[-400:])
