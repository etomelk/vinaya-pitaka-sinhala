import sys,re
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cst_tree import parse,words
for f in sys.argv[1:]:
    L=parse(f); cur=None; ch=[]
    for tag,r,n,b in L:
        if r=='chapter': ch.append([b,[['(before first subhead)',0]]]); continue
        if not ch: continue
        if r in('subhead','title'): ch[-1][1].append([b,0]); continue
        ch[-1][1][-1][1]+=words(b)
    for name,subs in ch:
        subs=[s for s in subs if s[1] or s[0][0]!='(']
        print('##',name,'|',len(subs),'parts |',sum(s[1] for s in subs),'w')
        print('   '+'; '.join('%s %d'%(re.sub(r'kathā$','k.',s[0]),s[1]) for s in subs))
