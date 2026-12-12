import sys,re,os,glob
from urllib.parse import unquote
bad=0
for root in sys.argv[1:]:
    for p in ([root] if root.endswith('.md') else glob.glob(root+'/**/*.md',recursive=True)):
        s=open(p,encoding='utf8').read()
        for m in re.finditer(r'\]\(([^)\s]+)\)',s):
            l=unquote(m[1])
            if l.startswith(('http','#')): continue
            t=os.path.normpath(os.path.join(os.path.dirname(p),l.split('#')[0]))
            if not os.path.exists(t): print(p,l); bad+=1
print('壞連結',bad)
