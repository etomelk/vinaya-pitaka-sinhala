import sys,re,html,json
def parse(f):
    t=open(f,encoding='utf-16').read()
    t=re.sub(r'<pb [^>]*/>','',t); t=re.sub(r'<note>.*?</note>','',t,flags=re.S)
    out=[]
    for m in re.finditer(r'<(p|head|trailer)\b([^>]*)>(.*?)</\1>',t,re.S):
        r=re.search(r'rend="([^"]*)"',m.group(2)); r=r.group(1) if r else ''
        n=re.search(r'<hi rend="paranum">([^<]*)</hi>',m.group(3)); n=n.group(1) if n else None
        b=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',m.group(3)))).strip()
        out.append((m.group(1),r,n,b))
    return out
def words(b): return len([w for w in re.sub(r'^\d+(-\d+)?\s*\.\s*','',b).split() if re.search(r'[a-zāīūṅñṭḍṇḷṃ]',w,re.I)])
if __name__=='__main__':
    f=sys.argv[1]; depth=sys.argv[2] if len(sys.argv)>2 else 'title'
    L=parse(f)
    lev={'book':0,'chapter':1,'title':2,'subhead':3,'subsubhead':4}
    stack=[]; nodes=[]
    for tag,r,n,b in L:
        if r in lev and (tag=='head' or r in('title','subhead','subsubhead','book','chapter')):
            node={'lev':lev[r],'name':b,'w':0,'paras':[],'subs':0}
            nodes.append(node)
            stack=[s for s in stack if s['lev']<lev[r]]
            for s in stack:
                if lev[r]==3: s['subs']+=1
            stack.append(node)
        else:
            w=words(b)
            for s in stack: s['w']+=w
            if n and stack:
                for s in stack: s['paras'].append(n)
    maxlev={'book':0,'chapter':1,'title':2,'subhead':3,'subsubhead':4}[depth]
    for nd in nodes:
        if nd['lev']<=maxlev:
            p=nd['paras']; rng=('§%s–%s'%(p[0],p[-1]) if p else '')
            print('%s%-58s %7d w  %s %s'%('  '*nd['lev'],nd['name'][:58],nd['w'],rng,('[%d subheads]'%nd['subs'] if nd['subs'] and nd['lev']<3 else '')))
