import glob,sys,re,json
sys.stdout.reconfigure(encoding='utf8')
fs=sorted(f.replace('\\','/') for f in glob.glob('大綱/0*_*/**/章綱.md',recursive=True) if '九界金丹' not in f and '01_少年' not in f)
out=[]; miss=[]
for f in fs:
    t=open(f,encoding='utf8').read().replace('\r\n','\n'); L=t.split('\n')
    rows={}
    for l in L:
        m=re.match(r'\| \**(\d\d-\d\d)\**[^|]*\|([^|]*)\|',l)
        if m:
            c=[x.strip() for x in l.strip().strip('|').split('|')]
            rows.setdefault(m[1],c)
        else:
            m=re.match(r'\| \**(\d\d)\**[^|]*\|([^|]*)\|',l)
    # sections
    secs={}
    ms=list(re.finditer(r'^(#{2,5}) [^\d\n]{0,6}(?<!\d)(\d\d-\d\d)(?![\d\-–～~、])(.*)$',t,re.M))
    hd=[m.start() for m in re.finditer(r'^#{2,5} ',t,re.M)]
    for m in ms:
        lv=len(m[1]); e=len(t)
        for h in re.finditer(r'^(#{2,5}) ',t[m.end():],re.M):
            if len(h[1])<=lv: e=m.end()+h.start(); break
        secs.setdefault(m[2],(m[3],t[m.end():e]))
    ids=sorted(set(rows)|set(secs))
    if not ids: miss.append(f)
    for i in ids:
        b=secs.get(i,('',''))[1]; end='';how=''
        x=re.findall(r'\**收在\**[:：]\**[:：]?(.*)',b)
        if x: end=x[-1];how='收'
        if not end and i in rows:
            c=rows[i]; w=max(c[2:],key=len) if len(c)>2 else ''
            y=re.split(r'\*\*(?:牽引|章尾|後果|收在)\*\*[:：]',w)
            end=y[-1] if len(y)>1 else w; how='表'
        if not end:
            ps=[q.strip() for q in b.split('\n') if len(q.strip())>25 and not re.match(r'^[>（|#]|^[-*\s]*[（(]?20\d\d|^\**(註|後台|結構化|不寫|來源|工作設計|伏筆|埋|看點|連貫|承接|修為|能力|台詞|不可|帳|依據|自檢|六要素)',q.strip())]
            end=ps[-1] if ps else ''; how='段'
        ti=(rows.get(i) or ['',''])[1] or secs.get(i,('',))[0]
        out.append(dict(f=f,i=i,t=ti.strip('　 *｜|章')[:30],how=how,end=end.strip(' *'),row='|'.join(rows.get(i,[])),sec=b))
json.dump(out,open('C:/Users/larry_tsai/AppData/Local/Temp/claude/s/195747489862/scratchpad/ends.json','w',encoding='utf8'),ensure_ascii=False)
print(len(out),'miss',miss)
import collections
print(collections.Counter((o['f'].split('/')[1],o['how']) for o in out))
k=''
for o in out[::23]: print(o['f'][3:-6][-30:],o['i'],o['t'],o['how'],'→',o['end'][-90:])
