# Writes test/expect.tsv: every key press and the characters it should give. Run from the repository folder.
import re
s=open('src/Bornona-base.keylayout',encoding='utf-8').read()
u=lambda o:''.join(chr(int(h,16)) for h in re.findall(r'&#x([0-9A-Fa-f]+);',o))
hx=lambda t:','.join(format(ord(c),'x') for c in t)
acts={}
for aid,body in re.findall(r'<action id="(\w+)">(.*?)</action>',s,re.S):
    acts[aid]={st:u(o) for st,o in re.findall(r'state="(\w+)" output="([^"]*)"',body)}
new={40:'ক্ষ',38:'জ্ঞ',8:'ঞ্চ',5:'ঙ্গ',9:'\u200d\u09cd\u09af',37:'॥',29:'0',18:'1',19:'2',20:'3',21:'4',23:'5',22:'6',26:'7',28:'8',25:'9',82:'0',83:'1',84:'2',85:'3',86:'4',87:'5',88:'6',89:'7',91:'8',92:'9'}
H='\u09cd'; L=[]; old=0
for i,body in re.findall(r'<keyMap index="(\d)">(.*?)</keyMap>',s,re.S):
    i=int(i)
    for k,kind,v in re.findall(r'<key code="(\d+)" (output|action)="([^"]*)"',body):
        k=int(k)
        if i==2 and k in new: continue
        old+=1
        if kind=='action':
            if 'none' in acts[v]: L.append((f'{i}:{k}',acts[v]['none']))
            if i<2: L.append((f'0:4+{i}:{k}',acts[v]['h']))
        else:
            L.append((f'{i}:{k}',u(v)))
            if i<3 and ord(u(v)[0])>=32 and k<114: L.append((f'0:4+{i}:{k}',H+u(v)))
for k,v in new.items(): L+=[(f'2:{k}',v),(f'0:4+2:{k}',H+v)]
seq=lambda *a:'+'.join(a)
L+=[(seq('0:15','2:9','0:0','0:11'),'\u09b0\u200d\u09cd\u09af\u09be\u09ac'),
    (seq('2:40','0:46','0:0'),'ক্ষমা'),(seq('2:38','0:0','0:45'),'জ্ঞান'),(seq('0:4','0:0','0:46','0:34'),'আমি')]
open('test/expect.tsv','w').write('\n'.join(f'{a}\t{hx(b)}' for a,b in L)+'\n'); print('old keys',old,'checks',len(L))
