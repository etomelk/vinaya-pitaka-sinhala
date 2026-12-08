import sys,re
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cst_tree import parse,words
f=sys.argv[1]; L=parse(f)
# sequential: chapter > title > subhead ; print title lines with list of (subhead short name:words)
ch=None; rows=[]
cur=None
def flush():
    pass
struct=[]  # (chapter,title,[ [sub,w,firstpara,lastpara] ], w_before_first_sub)
for tag,r,n,b in L:
    if r=='chapter' : struct.append(['C',b,0,None,None]); continue
    if r=='book': struct.append(['B',b,0,None,None]); continue
    if r=='title': struct.append(['T',b,0,None,None]); continue
    if r=='subhead': struct.append(['S',b,0,None,None]); continue
    if not struct: continue
    s=struct[-1]; s[2]+=words(b)
    if n:
        if s[3] is None: s[3]=n
        s[4]=n
mode=sys.argv[2] if len(sys.argv)>2 else 'full'
i=0
while i<len(struct):
    k,name,w,a,z=struct[i]
    if k in 'BCT':
        # aggregate following S
        j=i+1; subs=[]
        while j<len(struct) and struct[j][0]=='S': subs.append(struct[j]); j+=1
        tot=w+sum(s[2] for s in subs)
        ind={'B':'','C':' ','T':'   '}[k]
        if mode=='full' or not subs:
            print('%s%s %s own %d w%s'%(ind,k,name,w,(' §%s–%s'%(a,z) if a else '')))
            for s in subs: print('%s     S %-50s %6d w %s'%(ind,s[1][:50],s[2],('§%s–%s'%(s[3],s[4]) if s[3] else '')))
        else:
            ws=[s[2] for s in subs]
            first=subs[0][3] or a; last=[s[4] for s in subs if s[4]][-1] if any(s[4] for s in subs) else z
            print('%s%s %-40s total %6d w (own %d) | %d subheads, words min %d max %d | §%s–%s'%(ind,k,name[:40],tot,w,len(subs),min(ws),max(ws),a or first,last))
        i=j
    else: i+=1
