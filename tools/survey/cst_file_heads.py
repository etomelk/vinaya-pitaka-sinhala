import sys,re,collections
for f in sys.argv[1:]:
    t=open(f,encoding='utf-16').read()
    ps=re.findall(r'<(p|head)( [^>]*)?>(.*?)</\1>',t,flags=re.S)
    print('==',f)
    k=0
    for tag,attr,body in ps:
        r=re.search(r'rend="([a-z0-9]+)"',attr or '')
        r=r.group(1) if r else ''
        if r in('nikaya','book','chapter','centre','title') :
            print('   [%s] %s'%(r,re.sub(r'<[^>]+>','',body).strip()[:100])); k+=1
        if k>=7: break
    c=collections.Counter()
    for tag,attr,body in ps:
        r=re.search(r'rend="([a-z0-9]+)"',attr or ''); c[(tag,r.group(1) if r else '')]+=1
    print('   counts',{a+':'+b:n for (a,b),n in c.items() if b in('book','chapter','title','subhead','subsubhead')})
    print('   chapter heads:',' / '.join(re.sub(r'<[^>]+>','',b).strip() for tg,a,b in ps if 'rend="chapter"' in (a or ''))[:900])
    print('   book lines:',' / '.join(re.sub(r'<[^>]+>','',b).strip() for tg,a,b in ps if 'rend="book"' in (a or ''))[:300])
