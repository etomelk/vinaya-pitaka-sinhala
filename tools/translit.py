"""Roman (CST/IAST) Pāli -> Sinhala script, following the conventions of the user's Sinhala Pāli text."""
import re, unicodedata
V_IND={'a':'අ','ā':'ආ','i':'ඉ','ī':'ඊ','u':'උ','ū':'ඌ','e':'එ','o':'ඔ'}
V_SIGN={'a':'','ā':'ා','i':'ි','ī':'ී','u':'ු','ū':'ූ','e':'ෙ','o':'ො'}
CONS=[('kh','ඛ'),('gh','ඝ'),('ch','ඡ'),('jh','ඣ'),('ṭh','ඨ'),('ḍh','ඪ'),('th','ථ'),('dh','ධ'),('ph','ඵ'),('bh','භ'),
      ('k','ක'),('g','ග'),('ṅ','ඞ'),('c','ච'),('j','ජ'),('ñ','ඤ'),('ṭ','ට'),('ḍ','ඩ'),('ṇ','ණ'),('t','ත'),('d','ද'),('n','න'),
      ('p','ප'),('b','බ'),('m','ම'),('y','ය'),('r','ර'),('l','ල'),('v','ව'),('s','ස'),('h','හ'),('ḷ','ළ')]
VIR='්'; ZWJ='‍'
def translit(text):
    text=unicodedata.normalize('NFC',text)
    out=[];i=0;n=len(text)
    def cons_at(j):
        for r,s in CONS:
            if text.startswith(r,j) or text.startswith(r.capitalize(),j) and r.capitalize()!=r:
                return r,s
        low=text[j:j+2].lower()
        for r,s in CONS:
            if low.startswith(r): return r,s
        return None,None
    while i<n:
        ch=text[i]
        r,s=cons_at(i)
        if r:
            i+=len(r)
            # vowel following?
            lv=text[i:i+1].lower()
            if lv in V_SIGN:
                out.append(s+V_SIGN[lv]); i+=1
            else:
                r2,s2=cons_at(i)
                if r2:
                    out.append(s+VIR+(ZWJ if s2 in ('ය','ර') else ''))
                else:
                    out.append(s+VIR)
            continue
        lv=ch.lower()
        if lv in V_IND:
            out.append(V_IND[lv]); i+=1; continue
        if ch in 'ṃṁ': out.append('ං'); i+=1; continue
        out.append(ch); i+=1
    return ''.join(out)
if __name__=='__main__':
    import sys; print(translit(sys.argv[1]))
