import Carbon
import Foundation
let A=CommandLine.arguments, name=A[1]
if A.count>3{print("register",TISRegisterInputSource(URL(fileURLWithPath:A[3]) as CFURL))}
let l=TISCreateInputSourceList(nil,true).takeRetainedValue() as! [TISInputSource]
func p(_ s:TISInputSource,_ k:CFString)->String{guard let v=TISGetInputSourceProperty(s,k) else{return "-"};return Unmanaged<CFString>.fromOpaque(v).takeUnretainedValue() as String}
let ms=l.filter{p($0,kTISPropertyLocalizedName)==name}; print("found",ms.count,ms.map{p($0,kTISPropertyInputSourceID)})
guard let s=ms.first(where:{p($0,kTISPropertyInputSourceID).contains("bornona.keyboardlayout")}),let d=TISGetInputSourceProperty(s,kTISPropertyUnicodeKeyLayoutData) else{print("NOT FOUND");exit(2)}
if let v=TISGetInputSourceProperty(s,kTISPropertyInputSourceLanguages){print("languages",Unmanaged<CFArray>.fromOpaque(v).takeUnretainedValue() as! [String])}
print("icon",TISGetInputSourceProperty(s,kTISPropertyIconImageURL) != nil || TISGetInputSourceProperty(s,kTISPropertyIconRef) != nil)
let data=Unmanaged<CFData>.fromOpaque(d).takeUnretainedValue() as Data; let mods=[0,2,8,10,1,3,16]
func type(_ ks:[(Int,Int)])->String{var dead:UInt32=0;var o="";for (k,m) in ks{var n=0;var b=[UniChar](repeating:0,count:8);data.withUnsafeBytes{r in _=UCKeyTranslate(r.bindMemory(to:UCKeyboardLayout.self).baseAddress!,UInt16(k),UInt16(kUCKeyActionDown),UInt32(m),UInt32(LMGetKbdType()),0,&dead,8,&n,&b)};o+=String(utf16CodeUnits:b,count:n)};return o}
func hex(_ s:String)->String{s.utf16.map{String($0,radix:16)}.joined(separator:",")}
var ok=0,bad=0
for line in try! String(contentsOfFile:A[2],encoding:.utf8).split(separator:"\n"){let f=line.split(separator:"\t").map(String.init);let ks=f[0].split(separator:"+").map{q->(Int,Int) in let z=q.split(separator:":");return(Int(z[1])!,mods[Int(z[0])!])};let g=hex(type(ks));if g==f[1]{ok+=1}else{bad+=1;print("BAD",f[0],"want",f[1],"got",g)}}
print("ok",ok,"bad",bad)
