import os
def build(B,title,short,segs,det,oldno,intro,nav_txt,origname,st='工作選定',oldlabel='舊定位號是改結構前單檔大綱的小節或條號。'):
    u=lambda n:'../'*n
    ST='**章綱已結構化，待獨立審查與代釘（[D239]({u}決策/01_決策紀錄/D239_大綱推演與章綱釘板由AI團隊代決.md)）**'
    allch=[];n=0
    for si,(d,t,chs) in enumerate(segs):
        sid=d[:2];name=d.split('_')[1];os.makedirs(B+d,exist_ok=True)
        a=f'# {name}\n\n> 狀態：**{st}**；{ST.format(u=u(4))}；正文仍凍結。2026-12-12 依 [D173]({u(4)}決策/01_決策紀錄/D173_卷大綱結構標準.md) 由單檔大綱拆章，原事件、勝敗、台詞不動；增補標「（2026-12-12 補）」。\n>\n> 範圍：第 {sid}-01–{len(chs):02d} 章（{len(chs)} 章）。{t}。\n>\n> 全卷總綱見[大綱](../大綱.md)；章號對照見[卷導覽](../README.md#章號對照)。\n\n## 章表\n\n| 章 | 標題 | 時線／年齡／境界 | 一句話 | 看點 | 埋 |\n|---|---|---|---|---|---|\n'
        for ci,(ti,tm,one,k,m) in enumerate(chs):
            n+=1;cid=f'{sid}-{ci+1:02d}';allch.append((cid,ti,n));a+=f'| {cid} | {ti} | {tm} | {one} | {k} | {m} |\n'
        a+='\n## 細綱\n'
        for ci,(ti,*_) in enumerate(chs):
            cid=f'{sid}-{ci+1:02d}';o,x=det[cid]
            a+=f'\n### 第 {cid} 章　{ti}\n\n**原稿照錄**\n\n{o}\n\n（2026-12-12 補）\n\n{x}\n' if o else f'\n### 第 {cid} 章　{ti}（2026-12-12 增章）\n\n{x}\n'
        nav='[卷導覽](../README.md)｜[全卷總綱](../大綱.md)'
        if si:p=segs[si-1][0];nav+=f'｜上一段：[{p.replace("_"," ")}](../{p}/章綱.md)'
        if si<len(segs)-1:p=segs[si+1][0];nav+=f'｜下一段：[{p.replace("_"," ")}](../{p}/章綱.md)'
        open(B+d+'/章綱.md','w',encoding='utf8',newline='\n').write(a+'\n---\n\n'+nav+'\n')
        fold=B.rstrip('/').split('/')[-1]
        open(B+d+'/README.md','w',encoding='utf8',newline='\n').write(f'# {d}\n\n> 狀態：**{st}**；{ST.format(u=u(4)).strip("*")}；正文仍凍結。\n\n本資料夾收錄〈{short}〉第 {sid}-01–{len(chs):02d} 章（{len(chs)} 章）的逐章章綱。\n\n- [章綱](章綱.md)\n- 對應正文資料夾：尚未建立（未解凍；解凍時建 `正文/06_仙途/{fold}/{d}/`）\n- [全卷總綱](../大綱.md)\n- [卷資料夾導覽](../README.md)\n')
    rows='';k=0
    for d,t,chs in segs:
        rows+=f'| {d.replace("_"," ")} | 第 {d[:2]}-01–{len(chs):02d} 章（{len(chs)} 章） | 第 {k+1}–{k+len(chs)} 章 | [{d}/]({d}/README.md) |\n';k+=len(chs)
    tbl=''.join(f'| {c} | {t} | {m} | {oldno.get(c,"增章")} |\n' for c,t,m in allch)
    cn='零一二三四五六七八九十'[len(segs)]
    open(B+'README.md','w',encoding='utf8',newline='\n').write(f'# 《{title}》資料夾導覽\n\n> **狀態：{st}**。{ST.format(u=u(3))}；正文仍凍結。2026-12-12 依 [D173](../../../決策/01_決策紀錄/D173_卷大綱結構標準.md) 由單檔大綱改成{cn}段 {n} 章；原事件、勝敗、代價不動，增補逐條列在總綱第七節。唯一全卷總綱：[大綱.md](大綱.md)。\n\n{intro}\n\n| 故事段落 | 段內章號 | 全卷連續章號 | 入口 |\n|---|---|---|---|\n{rows}\n- [全卷唯一總綱](大綱.md)\n- 正文：未解凍，尚未建資料夾\n\n## 前後篇\n\n{nav_txt}\n\n## 章號對照\n\n依 [D167](../../../決策/01_決策紀錄/D167_段內章號.md)，各表一律用「段號-章號」；全卷連續章號只在本表維護。{oldlabel}\n\n| 識別碼 | 章名 | 全卷連續章號 | 舊定位號 |\n|---|---|---|---|\n{tbl}\n## 討論區來源（追溯用，非第二套正式大綱）\n\n- [改結構前原稿](../../../待整理/第六部結構化_20261212/{origname})\n')
    print(cn,'段',n,'章')
