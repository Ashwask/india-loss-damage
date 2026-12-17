"""Rough ASD-STE100 checker for india-loss-damage prose.
Rules scored per sentence (descriptive writing):
 R1 length <= 20 words (STE: procedural 20, descriptive 25; we use 20 as the target)
 R2 no passive voice (be-verb + past participle)
 R3 no -ing word used as noun/adjective (gerund or participle), except fixed names
 R4 one clause join at most (no ';' and at most one ', and'/', but'/', which')
 R5 no vague modals: may, might, could, should, would
Excluded: text inside quotes, headings, numbers-only lines, code."""
import re, html, json, sys, pathlib
ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else ".")
t = (ROOT/'index.html').read_text()
pre, post = t.split('<script src="data.js">', 1)
pre = re.sub(r'<style.*?</style>', '', pre, flags=re.S)
pre = re.sub(r'<(h1|h2|h3|th|summary|button)[^>]*>.*?</\1>', ' ', pre, flags=re.S)
blocks = [html.unescape(re.sub(r'<[^>]+>', ' ', b)) for b in re.findall(r'<(?:p|div class="take"|td)[^>]*>(.*?)</(?:p|div|td)>', pre, flags=re.S)]
js = re.findall(r"'((?:[^'\\]|\\.){30,})'", post)
js = [s for s in js if ' ' in s and not re.search(r'[{}$<>=]|https?:', s)]
d = json.loads((ROOT/'data.js').read_text()[len('window.LD = '):-2])
blocks += js + [f['desc'] for f in d['facts']] + [g['desc'] for g in d['gaps'] if not g['desc'].startswith('"')]
blocks += [p[k] for p in d['places'] for k in ('lost','paid','open')]
ING_OK = {'during','nothing','something','anything','everything','thing','things','king','ring','bring','string','spring','evening','morning','building','buildings','housing','funding','warning','warnings','planning','forecasting','spending','sharing','meeting','briefing','ceiling','offing','landing','Mausam'}
PASS = re.compile(r"\b(is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?(\w+ed|paid|set|made|given|held|kept|told|shown|found|known|built|taken|done|seen|left|sent|counted|read)\b", re.I)
def rules(s):
    core = re.sub(r'"[^"]*"', '"Q"', s)
    w = core.split()
    fails = []
    if len(w) > 20: fails.append('R1')
    if PASS.search(core): fails.append('R2')
    ings = [x for x in re.findall(r"\b[a-z]+ing\b", core) if x not in ING_OK and len(x) > 5]
    if ings: fails.append('R3')
    if ';' in core or len(re.findall(r', (and|but|which|while)\b', core)) > 1: fails.append('R4')
    if re.search(r'\b(may|might|could|should|would)\b', core, re.I): fails.append('R5')
    return fails
sents = []
for b in blocks:
    b = re.sub(r'\s+', ' ', b).strip()
    for s in re.split(r'(?<=[.!?])\s+(?=[A-Z"])', b):
        s = s.strip()
        if len(s.split()) < 5 or s.startswith('"') or re.fullmatch(r'[\d\s.,%Rs()a-z-]+', s): continue
        sents.append((s, rules(s)))
ok = sum(1 for _, f in sents if not f)
from collections import Counter
c = Counter(r for _, f in sents for r in f)
print(f'{len(sents)} sentences, {ok} pass all rules: {100*ok//len(sents)}%')
print('failures by rule:', dict(c))
if '-v' in sys.argv:
    for s, f in sents:
        if f: print(','.join(f), '|', s)
