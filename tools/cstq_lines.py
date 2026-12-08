"""The lines of a converted CST file (cstall/<name>.txt, made by tools/cst_to_text.py): one <p> or heading per line,
a numbered paragraph opening "N . ", variant notes in round brackets. tools/check_site.py reads the Pāli from here."""
import os, unicodedata
BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cstall')
_c = {}
def lines(name):
    if name not in _c:
        _c[name] = open(os.path.join(BASE, name + '.txt'), encoding='utf-8').read().split('\n')
    return _c[name]
