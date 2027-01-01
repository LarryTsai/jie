import sys; sys.path.insert(0,'C:/Users/larry_tsai/AppData/Local/Temp/claude/s/195747489862/scratchpad'); from hh6 import *
import json,re,os
f='待整理/人物長相短表_20261228.md'; s=g(f); K0=sys.argv[1]; skip=sys.argv[2].split(',') if len(sys.argv)>2 else []
T9={'52':'斷峰群候審與第八雷','54':'沉天鐘墟','55':'離樁渡與雷花','56':'三千花夜','57':'玉河鑄相會','58':'陽閘','59':'不二','60':'借壽崖','61A':'赤沙谷','61B':'梧心收火','40B':'日月未央','61':'聽鐘','62':'屋頂與九霄'}
rows=[];seen=set()
for k,n,t,src in json.load(open('C:/Users/larry_tsai/AppData/Local/Temp/claude/s/195747489862/scratchpad/sh3_%s.json'%K0,encoding='utf8')):
    nn=re.sub('（.*?）','',n)
    if nn in skip or nn in seen: continue
    seen.add(nn)
    if '| '+nn+' |' in s or '**'+nn+'**' in s: print('已有',nn); continue
    t=re.sub(r'，\*\*由這篇定\*\*.*$','，由〈%s〉定'%T9[k],t)
    if '可自訂' in t and '定' not in t.split('可自訂')[-1]: t+='，由〈%s〉定'%T9[k]
    srcs=list(dict.fromkeys(x.strip() for x in src.split('∥') if x.strip()))
    for x in srcs: assert os.path.exists(x),x
    rows.append('| %s | %s | %s |'%(nn,t,'、'.join('[%d](../%s)'%(i+1,x) for i,x in enumerate(srcs)) or '各篇沒寫'))
nl='\r\n' if '\r\n' in s else '\n'; i=s.index(nl+'## 四、對不上')
H='## 第三部常出場（2027-01-01 補）'
if H not in s: ins=nl+H+nl+nl+'寫「由某篇定」的，那一篇先寫、先訂，後面照用。'+nl+nl+'| 人 | 看得見的 | 出處 |'+nl+'|---|---|---|'+nl
else: ins=''
F[f]=s[:i].rstrip()+nl+ins+nl.join(rows)+nl+s[i:]
save(); print(len(rows))
