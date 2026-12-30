"""Fill the guide with the key map of Bornona.bundle, and write a test
file so macOS itself can confirm that every listed key sequence types its word.
Usage: python3 guide/make.py /path/to/node"""
import json, os, re, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, '..', 'Bornona.bundle/Contents/Resources/Bornona.keylayout')
s = open(src, encoding='utf-8').read()
u = lambda o: ''.join(chr(int(h, 16)) for h in re.findall(r'&#x([0-9A-Fa-f]+);', o))
codes = dict(zip("`1234567890-=QWERTYUIOP[]\\ASDFGHJKL;'ZXCVBNM,./",
    [50,18,19,20,21,23,22,26,28,25,29,27,24,12,13,14,15,17,16,32,34,31,35,33,30,42,0,1,2,3,5,4,38,40,37,41,39,6,7,8,9,11,45,46,43,47,44]))
acts = {}
for aid, body in re.findall(r'<action id="(\w+)">(.*?)</action>', s, re.S):
    m = re.search(r'state="none" output="([^"]*)"', body)
    acts[aid] = u(m.group(1)) if m else '\u09cd'
maps = []
for i in range(3):
    body = re.search(rf'<keyMap index="{i}">(.*?)</keyMap>', s, re.S).group(1)
    maps.append({int(k): (u(v) if t == 'output' else acts[v])
                 for k, t, v in re.findall(r'<key code="(\d+)" (output|action)="([^"]*)"', body)})
MAP = {k: [m.get(c, '') for m in maps] for k, c in codes.items()}
t = open(os.path.join(here, 'template.html'), encoding='utf-8').read()
js = json.dumps(MAP, ensure_ascii=True).replace('</', '<\\/')
page = re.sub(r'/\*MAP\*/.*?/\*END\*/', lambda _: js, t, count=1)
open(os.path.join(here, 'index.html'), 'w', encoding='utf-8').write(page)

core = page[page.index('/*CORE*/'):page.index('/*ENDCORE*/')]
node = f'''const MAP={js};{core}
const C={json.dumps(codes)};C.Space=49;let bad=0,n=0,L=[];
for(const alt of[true,false])for(const [t,d,ws] of LEVELS)for(const w of ws){{n++;const k=keysFor(w,alt),o=k&&typed(k).at(-1);
 if(!k||nf(o)!==nf(w)){{bad++;console.error('BAD',w,o)}}else L.push(k.map(([m,c])=>(m==='s'?1:m==='a'?2:0)+':'+C[c]).join('+')+'\\t'+[...Array(o.length).keys()].map(i=>o.charCodeAt(i).toString(16)).join(','))}}
console.error('page check: words',n,'bad',bad);console.log(L.join('\\n'))'''
r = subprocess.run([sys.argv[1], '-e', node], capture_output=True, text=True)
print(r.stderr.strip())
open(os.path.join(here, 'words.tsv'), 'w').write(r.stdout)
