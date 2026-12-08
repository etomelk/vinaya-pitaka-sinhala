import json,sys,collections,re
tot=collections.Counter()
for f in sys.argv[1:]:
    d=json.load(open(f,encoding='utf-8'))
    pe=se=pt=st=mis=0; heads=[]; body_p=body_s=body_st=0; miss=0
    for pg in d['pages']:
        P=pg['pali']['entries']; S=pg['sinh']['entries']
        pe+=len(P); se+=len(S)
        if len(P)!=len(S): mis+=1
        pt+=sum(1 for e in P if e.get('text','').strip()); st+=sum(1 for e in S if e.get('text','').strip())
        for e in P:
            if e['type']=='heading' and e.get('level',0)>=2: heads.append('%d:%s'%(e['level'],e['text']))
        for i,e in enumerate(P):
            if e['type'] in('paragraph','gatha','unindented'):
                body_p+=1
                if i<len(S) and S[i].get('text','').strip(): body_st+=1
        miss+=sum(1 for e in S if 'missing' in e.get('text',''))
    pw=sum(len(e.get('text','').split()) for pg in d['pages'] for e in pg['pali']['entries'])
    print('%-18s pages %4d | Pāli entries %5d (text %5d) | Sinhala entries %5d (text %5d) | pages with unequal counts %d | body Pāli %5d, Sinhala beside it with text %5d | "missing" marks %d | Pāli words %d'%(f,len(d['pages']),pe,pt,se,st,mis,body_p,body_st,miss,pw))
    print('     ',' / '.join(heads)[:700])
    b=re.match(r'(atta-)?vp-([a-z]+)',f).group(0)
    for k,v in(('pe',pe),('pt',pt),('se',se),('st',st),('bp',body_p),('bs',body_st),('pw',pw),('miss',miss)): tot[(b,k)]+=v
print()
for b in sorted(set(k[0] for k in tot)):
    print(b,{k:tot[(b,k)] for k in('pe','pt','se','st','bp','bs','pw','miss')})
