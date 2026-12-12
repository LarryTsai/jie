# 用法: python 同步.py 列號 決策檔名 "段章" 分數 "裁定摘要" 仙途README列首詞 [舊狀態保留=作者選定則不動統計]
import sys,re
row,D,sc,score,summ,key=sys.argv[1:7]; n=D.split('_')[0]; title=D.split('_',1)[1][:-3].replace('章綱代釘','')
p='大綱/全書故事順序總覽.md'; s=open(p,encoding='utf8',newline='').read(); L=s.split('\n')
i=next(k for k,l in enumerate(L) if l.startswith(f'| {row} |')); cells=L[i].split(' | ')
old=cells[-2]; was=old.startswith('工作選定')
cells[-2]=f'**作者選定（D239 代釘）**（2026-12-12 [{n}](../決策/01_決策紀錄/{D})；{sc}，章綱釘板、正文凍結；原選定紀錄：{old}）'
L[i]=' | '.join(cells); s='\n'.join(L)
if was:
    m=re.compile(r'作者選定 (\d+)、工作選定 (\d+)').search(s,s.index('**統計**')); s=s[:m.start()]+f'作者選定 {int(m[1])+1}、工作選定 {int(m[2])-1}'+s[m.end():]
    j=s.index('個故事；',m.start())+4; s=s[:j]+f'2026-12-12 第{row}列依 [{n}](../決策/01_決策紀錄/{D}) 升作者選定；'+s[j:]
open(p,'w',encoding='utf8',newline='').write(s)
p='大綱/06_仙途/README.md'; L=open(p,encoding='utf8',newline='').read().split('\n')
i=next(k for k,l in enumerate(L) if l.startswith(f'| {key}')); c=L[i].split(' | ')
f=re.search(r'\((\d\d_[^/]+)/',c[-1])[1]
c[1]=f'作者選定（D239 代釘，[{n}](../../決策/01_決策紀錄/{D})）；{sc}'; c[-1]=f'[導覽]({f}/README.md)／[總綱]({f}/大綱.md) |'+('\r' if L[i].endswith('\r') else '')
L[i]=' | '.join(c); open(p,'w',encoding='utf8',newline='').write('\n'.join(L))
p='決策/01_決策紀錄/README.md'; s=open(p,encoding='utf8',newline='').read()
nl='\r\n' if '\r\n' in s else '\n'
cur=[m for m in re.finditer(r'- \[D3[1-3]\d：[^\n]*\n',s)][-1]
s=s[:cur.end()]+f'- [{n}：〈{title}〉章綱代釘]({D})（2026-12-12主編依 D239 代釘；{sc}；{summ}；獨立審查 {score} 分，必修修畢）'+nl+s[cur.end():]
open(p,'w',encoding='utf8',newline='').write(s)
print('ok',was)
