import AppKit
let dir=CommandLine.arguments[1]
func draw(_ px:Int,_ f:String){let r=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:px,pixelsHigh:px,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
 NSGraphicsContext.saveGraphicsState();NSGraphicsContext.current=NSGraphicsContext(bitmapImageRep:r);let s=CGFloat(px)
 NSColor.black.setFill();NSBezierPath(roundedRect:NSRect(x:0,y:s*0.06,width:s,height:s*0.88),xRadius:s*0.2,yRadius:s*0.2).fill()
 let font=NSFont(name:"KohinoorBangla-Semibold",size:s*0.82) ?? NSFont(name:"BanglaMN-Bold",size:s*0.82) ?? NSFont.boldSystemFont(ofSize:s*0.82)
 let line=CTLineCreateWithAttributedString(NSAttributedString(string:"ব",attributes:[.font:font]));let c=NSGraphicsContext.current!.cgContext
 let b=CTLineGetBoundsWithOptions(line,.useGlyphPathBounds);c.setBlendMode(.destinationOut);c.textPosition=CGPoint(x:(s-b.width)/2-b.minX,y:(s-b.height)/2-b.minY);CTLineDraw(line,c)
 NSGraphicsContext.restoreGraphicsState();try! r.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:dir+"/"+f))}
for (p,f) in [(16,"icon_16x16"),(32,"icon_16x16@2x"),(32,"icon_32x32"),(64,"icon_32x32@2x"),(128,"icon_128x128"),(256,"icon_128x128@2x")]{draw(p,f+".png")}
