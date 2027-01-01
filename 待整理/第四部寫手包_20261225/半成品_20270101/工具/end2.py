import glob,re,json,sys,itertools
sys.stdout.reconfigure(encoding='utf8'); B='C:/Users/larry_tsai/AppData/Local/Temp/claude/s/195747489862/scratchpad/'
o=json.load(open(B+'ends.json',encoding='utf8'))
for f in sorted(x.replace('\\','/') for x in glob.glob('大綱/02_離鄉/01_第一次聖土/*/章綱.md')):
    t=open(f,encoding='utf8').read().replace('\r\n','\n')
    if any(a['f']==f for a in o): continue
    for m in re.finditer(r'^\*\*(\d\d-\d\d)　([^*]*)\*\*(.*?)(?=^\*\*\d\d-\d\d　|^## |\Z)',t,re.M|re.S):
        x=re.findall(r'收在\**[:：](.*)',m[3]); o.append(dict(f=f,i=m[1],t=m[2],how='收' if x else '段',end=x[-1].strip() if x else m[3].strip().split('\n')[-1],row='',sec=m[3]))
o.sort(key=lambda a:(a['f'],a['i']))
json.dump(o,open(B+'ends.json','w',encoding='utf8'),ensure_ascii=False)
def cl(e):
    return re.sub(r'（[^（）]*(?:20\d\d|D\d|推力|去重|審查|接在|併入|改寫)[^（）]*(?:（[^（）]*）[^（）]*)*）','',e).strip(' *')
L=[]
for f,g in itertools.groupby(o,key=lambda a:a['f']):
    g=list(g); L.append('## '+f[3:-6].rstrip('/'))
    for a in g: L.append('%s %s［%s］ %s'%(a['i'],a['t'][:14],a['how'],cl(a['end'])[-130:]))
# split by part
P={}
k=None
for l in L:
    if l.startswith('## '): k=l[3:5]
    P.setdefault(k,[]).append(l)
for k,v in P.items(): open(B+'frag/ends_%s.txt'%k,'w',encoding='utf8').write('\n'.join(v)); print(k,len(v),sum(map(len,v)))
