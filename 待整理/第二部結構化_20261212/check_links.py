import sys,re,os,urllib.parse
bad=0;n=0
for root in sys.argv[1:]:
    fs=[root] if os.path.isfile(root) else [os.path.join(d,f) for d,_,x in os.walk(root) for f in x if f.endswith('.md')]
    for f in fs:
        if '原稿' in os.path.basename(f): continue
        for m in re.finditer(r'\]\(([^)#\s]+)(#[^)]*)?\)',open(f,encoding='utf8').read()):
            u=m.group(1)
            if '://' in u: continue
            n+=1
            if not os.path.exists(os.path.join(os.path.dirname(f),urllib.parse.unquote(u))): bad+=1; print(f,u)
print(n,'links',bad,'bad')
