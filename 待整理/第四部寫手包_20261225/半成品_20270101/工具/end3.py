import json,re,sys,itertools
sys.stdout.reconfigure(encoding='utf8'); B='C:/Users/larry_tsai/AppData/Local/Temp/claude/s/195747489862/scratchpad/'
o=json.load(open(B+'ends.json',encoding='utf8'))
bad=re.compile(r'^(>|#|\||---|- \*\*|（20|\*\*中間|\*\*(註|後台|結構化|改變|局面|要守|不寫|補註|視角|伏筆))|^\**（?(結構化|工作設計補註)')
for a in o:
    if a['how']!='段': continue
    ps=[q.strip() for q in a['sec'].split('\n') if q.strip() and not bad.search(q.strip())]
    if ps: a['end']=' '.join(ps[-2:]) if len(ps[-1])<40 else ps[-1]
json.dump(o,open(B+'ends.json','w',encoding='utf8'),ensure_ascii=False)
def cl(e): return re.sub(r'（[^（）]*(?:20\d\d|D\d|推力|去重|審查|接在|併入|改寫)[^（）]*(?:（[^（）]*）[^（）]*)*）','',e).strip(' *')
P={}
for f,g in itertools.groupby(o,key=lambda a:a['f']):
    k=f.split('/')[1][:2]; P.setdefault(k,[]).append('## '+f[3:-6].rstrip('/'))
    for a in g: P[k].append('%s %s［%s］ %s'%(a['i'],a['t'][:14],a['how'],cl(a['end'])[-130:]))
for k,v in P.items(): open(B+'frag/ends_%s.txt'%k,'w',encoding='utf8').write('\n'.join(v))
for k in ('04',):
    for l in P[k]:
        if l[:2]=='##': print('#',l[9:])
        elif '［段］' in l and not l.split('］',1)[1].strip().endswith('xx'): print(l[:5],l[-34:])
