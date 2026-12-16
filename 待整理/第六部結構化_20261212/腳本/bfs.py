import re,os,sys
T=os.environ['TEMP']+'/part6/'
B='大綱/06_仙途/19_今年浮石季/'
D239='決策/01_決策紀錄/D239_大綱推演與章綱釘板由AI團隊代決.md'
src=open(T+'fs1.txt',encoding='utf8').read()+open(T+'fs2.txt',encoding='utf8').read()
segs=[]
for blk in src.split('##SEG ')[1:]:
    head,*chs=blk.split('\n@@'); d,r=head.strip().split('|')
    cs=[]
    for c in chs:
        h,body=c.split('\n',1); t,tm,one,k,m=h.split('|'); cs.append((t,tm,one,k,m,body.strip()))
    segs.append((d,r,cs))
st=lambda u:f'**章綱已結構化，待獨立審查與代釘（[D239]({"../"*u}{D239})）**'
n=0;tbl='';rows='';idx=''
for i,(d,r,cs) in enumerate(segs):
    sid,name=d.split('_'); os.makedirs(B+d,exist_ok=True)
    a=f'# {name}\n\n> 狀態：**工作選定**；{st(4)}；正文仍凍結。收尾方向作者選定（[D325](../../../../決策/01_決策紀錄/D325_全書收尾選今年浮石季.md)）；事件、年份、新人物為工作創作・候選，不升 Canon。\n>\n> 範圍：第 {sid}-01–{len(cs):02d} 章（{len(cs)} 章）。{r}。\n>\n> 全卷總綱見[大綱](../大綱.md)；章號對照見[卷導覽](../README.md#章號對照)。\n\n## 章表\n\n| 章 | 標題 | 時線／年齡／境界 | 一句話 | 看點 | 埋／收 |\n|---|---|---|---|---|---|\n'
    rows+=f'| {d.replace("_"," ")} | 第 {sid}-01–{len(cs):02d} 章（{len(cs)} 章） | 第 {n+1}–{n+len(cs)} 章 | [{d}/]({d}/README.md) |\n'
    idx+=f'| {d.replace("_"," ")} | {sid}-01–{len(cs):02d} | {r} | %s | [章綱]({d}/章綱.md) |\n'
    det='\n## 細綱\n'
    for j,(t,tm,one,k,m,body) in enumerate(cs):
        n+=1; c=f'{sid}-{j+1:02d}'; a+=f'| {c} | {t} | {tm} | {one} | {k} | {m} |\n'
        body=body.replace('\n**因果**','\n\n**因果**').replace('\n**要守**','\n\n**要守**')
        body=re.sub(r'(?<!\n)\n(?!\n)','\n\n',body)
        det+=f'\n### 第 {c} 章　{t}\n\n{body}\n'; tbl+=f'| {c} | {t} | {n} |\n'
    nav='[卷導覽](../README.md)｜[全卷總綱](../大綱.md)'
    if i:p=segs[i-1][0];nav+=f'｜上一段：[{p.replace("_"," ")}](../{p}/章綱.md)'
    if i<len(segs)-1:p=segs[i+1][0];nav+=f'｜下一段：[{p.replace("_"," ")}](../{p}/章綱.md)'
    open(B+d+'/章綱.md','w',encoding='utf8',newline='\n').write(a+det+'\n---\n\n'+nav+'\n')
    open(B+d+'/README.md','w',encoding='utf8',newline='\n').write(f'# {d}\n\n> 狀態：**工作選定**；{st(4).strip("*")}；正文仍凍結。\n\n本資料夾收錄〈今年浮石季〉第 {sid}-01–{len(cs):02d} 章（{len(cs)} 章）的逐章章綱。\n\n- [章綱](章綱.md)\n- 對應正文資料夾：尚未建立（未解凍；解凍時建 `正文/06_仙途/19_今年浮石季/{d}/`）\n- [全卷總綱](../大綱.md)\n- [卷資料夾導覽](../README.md)\n')
G=open(T+'fs_g.md',encoding='utf8').read()
whats=re.findall(r'^%WHAT (.*)$',G,re.M); G=re.sub(r'^%WHAT .*\n','',G,flags=re.M)
G=G.replace('%IDX%',(idx%tuple(whats)).rstrip()).replace('%ST%',st(3))
open(B+'大綱.md','w',encoding='utf8',newline='\n').write(G)
open(B+'README.md','w',encoding='utf8',newline='\n').write(f'''# 《今年浮石季》資料夾導覽

> **狀態：工作選定**。{st(3)}；正文仍凍結。收尾方向作者選定（[D325](../../../決策/01_決策紀錄/D325_全書收尾選今年浮石季.md)）。唯一全卷總綱：[大綱.md](大綱.md)。

仙途與全書的最後一個故事（[全書總覽](../../全書故事順序總覽.md)第89D列）。陸沉約9380到9999歲。他在天邊的新岸上蓋了一條不會老的街，想把身邊的人都留下來；母親叫他把手拿開。往後六百年，人一個一個走了，街自己長了出來，九界的人照舊送來今年的石頭。

| 故事段落 | 段內章號 | 全卷連續章號 | 入口 |
|---|---|---|---|
{rows}
- [全卷唯一總綱](大綱.md)
- 正文：未解凍，尚未建資料夾

## 前後篇

- 前一篇：[劫藪](../16_劫藪/大綱.md)（約8080歲）；新岸「汀」出自[天自己的劫](../14_天自己的劫/大綱.md)
- 後一篇：無，全書到此

## 章號對照

依 [D167](../../../決策/01_決策紀錄/D167_段內章號.md)，各表一律用「段號-章號」；全卷連續章號只在本表維護。

| 識別碼 | 章名 | 全卷連續章號 |
|---|---|---|
{tbl}
## 討論區來源（追溯用，非第二套正式大綱）

- 三稿與獨立比較：[甲](../../../待整理/第六部結構化_20261212/今年浮石季競稿/甲.md)、[乙](../../../待整理/第六部結構化_20261212/今年浮石季競稿/乙.md)、[丙](../../../待整理/第六部結構化_20261212/今年浮石季競稿/丙.md)、[比較](../../../待整理/第六部結構化_20261212/今年浮石季競稿/比較.md)
''')
print(len(segs),'段',n,'章')
