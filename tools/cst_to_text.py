"""Convert VRI CST romn XML (UTF-16) into the plain-text form tools/cstq.py reads.

Each <p>/<head> becomes one line; a numbered paragraph starts "N . " (or "N-M . ");
<note>x</note> becomes "(x)"; page breaks and other tags are dropped.
Usage: python3 tools/cst_to_text.py <romn folder> <cstall folder> name [name ...]
"""
import re, sys, os, html

def convert(xml):
    xml = re.sub(r'<pb [^>]*/>', '', xml)
    xml = re.sub(r'<note>(.*?)</note>', r'(\1)', xml, flags=re.S)
    xml = re.sub(r'<hi rend="paranum">([^<]*)</hi>(?:<hi rend="dot">\.</hi>|\.)\s*', r'\1 . ', xml)
    out = []
    for m in re.finditer(r'<(p|head|trailer)\b([^>]*)>(.*?)</\1>', xml, re.S):
        attrs, body = m.group(2), m.group(3)
        body = re.sub(r'<[^>]+>', '', body)
        body = html.unescape(re.sub(r'\s+', ' ', body)).strip()
        rend = re.search(r'rend="([^"]*)"', attrs)
        rend = rend.group(1) if rend else ''
        if rend == 'centre' and body.startswith('. '):
            body = body[2:]
        out.append(body)
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    src, dst, names = sys.argv[1], sys.argv[2], sys.argv[3:]
    os.makedirs(dst, exist_ok=True)
    for n in names:
        fn = [f for f in os.listdir(src) if f.startswith(n + '.')][0]
        raw = open(os.path.join(src, fn), 'rb').read().decode('utf-16')
        open(os.path.join(dst, n + '.txt'), 'w', encoding='utf-8').write(convert(raw))
        print('wrote', n)
