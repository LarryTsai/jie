# 驗 frag：引文在檔、欄數
import sys,glob,os
sys.stdout.reconfigure(encoding='utf8')
for k in sys.argv[1:]:
    p='C:/Users/larry_tsai/AppData/Local/Temp/claude/s/195747489862/scratchpad/frag/%s.tsv'%k
    print('####',k); n=0
    for l in open(p,encoding='utf8').read().strip().split('\n'):
        c=[x.strip() for x in l.split('\t')]; t=c[0]; w={'長相':5,'樣子':5,'站位':6}.get(t)
        body=c[1:3] if t!='站位' else c[1:4]
        src=c[3:5] if t!='站位' else c[4:6]
        ok=True; q=''
        if len(src)==2 and src[0]:
            a=[x.strip() for x in src[0].split('∥')]; b=[x.strip() for x in src[1].split('∥')]
            if len(b)==1: b*=len(a)
            ok=len(a)==len(b) and all(os.path.exists(y) and x in open(y,encoding='utf8').read() for x,y in zip(a,b)); q=src[0]
        elif not any(z in l for z in('見短表','可自訂')): ok=False
        print('' if ok else '✗',t,'|',' | '.join(body),'«'+q[:int(os.environ.get('Q','90'))]+'»' if q else '')
