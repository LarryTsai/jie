# 用法: python 代釘.py <篇資料夾> <決策檔名>：待代釘→已代釘
import sys,glob,os,re
B,D=sys.argv[1],sys.argv[2]; n=D.split('_')[0]; c=0
for p in glob.glob(B+'/**/*.md',recursive=True):
    s=open(p,encoding='utf8').read(); up=os.path.relpath('決策/01_決策紀錄/'+D,os.path.dirname(p)).replace(os.sep,'/')
    r=re.sub(r'章綱已結構化，待獨立審查與代釘（\[D239\]\([^)]*\)）|章綱已結構化，待獨立審查與代釘（D239）|章綱待代釘（D239）',lambda m:f'章綱作者選定（2026-12-12 D239 代釘，[{n}]({up})）',s)
    r=re.sub(r'(狀態：?)(\*{0,6})工作選定(\*{0,2})',lambda m:m[1]+m[2]+'作者選定（D239 代釘）'+m[3],r)
    r=r.replace('| 章綱代釘 | 待獨立審查 |',f'| 章綱代釘 | 已代釘（{n}） |')
    if r!=s: c+=1; open(p,'w',encoding='utf8',newline='\n').write(r)
print('改',c,'檔')
