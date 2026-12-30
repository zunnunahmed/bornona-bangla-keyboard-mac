# Builds build/Bornona.bundle (and BornonaTest.bundle) from src/. Run from the repository folder.
import re,plistlib,os,shutil,sys
x=lambda s:''.join(f'&#x{ord(c):04X};' for c in s)
src=open('src/Bornona-base.keylayout',encoding='utf-8').read()
new={40:'ক্ষ',38:'জ্ঞ',8:'ঞ্চ',5:'ঙ্গ',9:'\u200d\u09cd\u09af',37:'\u0965'}
dig=dict(zip([29,18,19,20,21,23,22,26,28,25],'0123456789')); dig.update(zip([82,83,84,85,86,87,88,89,91,92],'0123456789'))
new.update(dig)
a,b=src.split('<keyMap index="2">'); m,c=b.split('</keyMap>',1)
keys={int(k):v for k,v in re.findall(r'<key code="(\d+)" output="([^"]*)"/>',m)}
for k,v in new.items():
    if k in keys: assert k>=82,(k,'Alt key already used')
    keys[k]=x(v)
m='\n'+'\n'.join(f'<key code="{k}" output="{v}"/>' for k,v in sorted(keys.items()))+'\n'
t=a+'<keyMap index="2">'+m+'</keyMap>'+c
def bundle(name,kid):
    d=f'build/{name}.bundle/Contents'; shutil.rmtree(f'build/{name}.bundle',ignore_errors=True); os.makedirs(d+'/Resources')
    s,n=re.subn(r'id="-?\d+" name="Bornona"',f'id="{kid}" name="{name}"',t,count=1); assert n==1
    open(f'{d}/Resources/{name}.keylayout','w',encoding='utf-8').write(s)
    shutil.copy('src/Bornona.icns',f'{d}/Resources/{name}.icns')
    ident='org.bornona.keyboardlayout.'+name.lower()
    plistlib.dump({'CFBundleIdentifier':ident,'CFBundleName':name,'CFBundleVersion':'3.0','CFBundleShortVersionString':'3.0','CFBundlePackageType':'BNDL','CFBundleInfoDictionaryVersion':'6.0',
      f'KLInfo_{name}':{'TISInputSourceID':f'{ident}.{name.lower()}','TISIntendedLanguage':'bn','TISIconIsTemplate':True,'TICapsLockLanguageSwitchCapable':False}},open(d+'/Info.plist','wb'))
bundle('Bornona',-21975); bundle('BornonaTest',-21976); print('added',len(new),'Alt outputs')
