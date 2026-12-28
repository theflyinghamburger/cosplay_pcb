import re,uuid,math,os,json
LIB='/tmp/claude-1000/s/791823787099/scratchpad/kicad/AppDir/share/kicad/symbols/'
P='/tmp/claude-1000/s/791823787099/scratchpad/p/'; HW=P+'hardware/'
for d in ('docs','hardware/symbols','hardware/footprints/cosplay.pretty','firmware/bringup','manufacturing'): os.makedirs(P+d,exist_ok=True)
NS=uuid.UUID('6ba7b810-9dad-11d1-80b4-00c04fd430c8')
def U(s): return str(uuid.uuid5(NS,'cosplay-c3-'+s))
G=2.54; f=lambda v:('%.4f'%v).rstrip('0').rstrip('.') if '.' in '%.4f'%v else str(v)
def block(t,i):
    d=0;q=False;j=i
    while True:
        c=t[j]
        if q:
            if c=='\\': j+=1
            elif c=='"': q=False
        elif c=='"': q=True
        elif c=='(': d+=1
        elif c==')':
            d-=1
            if d==0: return t[i:j+1]
        j+=1
def libsym(l,n):
    t=open(LIB+l+'.kicad_symdir/'+n+'.kicad_sym').read(); b=block(t,t.index('(symbol "')); m=re.search(r'\(extends "([^"]+)"\)',b)
    if not m: return b
    base=libsym(l,m[1]).replace(f'(symbol "{m[1]}',f'(symbol "{n}')
    for q in re.finditer(r'\(property "([^"]+)"',b):
        pb=block(b,q.start()); i=base.find(f'(property "{q[1]}"')
        if i>=0: base=base.replace(block(base,i),pb,1)
    return base
# ---------- project symbols
hct=libsym('74xx','74LS125').replace('74LS125','SN74HCT125N')
hct=re.sub(r'(property "Datasheet" )"[^"]*"',r'\1"https://www.ti.com/lit/ds/symlink/sn74hct125.pdf"',hct)
hct=re.sub(r'(property "Description" )"[^"]*"',r'\1"Quad bus buffer, 3-state, TTL-compatible inputs, PDIP-14"',hct)
def prop(n,v,x,y,hide=False,just='',ang=0,size=1.27):
    return f'(property "{n}" "{v}" (at {f(x)} {f(y)} {ang}) {"(hide yes) " if hide else ""}(effects (font (size {size} {size})){" (justify "+just+")" if just else ""}))'
L=['0','1','2','3','4','3V3','GND','5V']; R=['21','20','10','9','8','7','6','5']
LN=[8,7,6,5,4,3,2,1]; RN=[16,15,14,13,12,11,10,9]
def esp():
    o='(symbol "ESP32-C3_SuperMini" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)'
    o+=prop('Reference','U',-10.16,12.7,just='left')+prop('Value','ESP32-C3_SuperMini',-10.16,-16.51,just='left')
    o+=prop('Footprint','cosplay:ESP32-C3_SuperMini_Socket',0,-20,True)+prop('Datasheet','https://documentation.espressif.com/esp32-c3_datasheet_en.pdf',0,-22,True)+prop('Description','ESP32-C3 SuperMini, 2x8 pins, drawn from the component side with the antenna up and USB down',0,-24,True)
    o+='(symbol "ESP32-C3_SuperMini_0_1" (rectangle (start -10.16 11.43) (end 10.16 -13.97) (stroke (width 0.254) (type default)) (fill (type background))) (text "ANTENNA" (at 0 9.906 0) (effects (font (size 1.27 1.27)))) (text "USB-C" (at 0 -12.446 0) (effects (font (size 1.27 1.27)))))'
    o+='(symbol "ESP32-C3_SuperMini_1_1"'
    for names,nums,x,a in ((L,LN,-15.24,0),(R,RN,15.24,180)):
        for i,(n,k) in enumerate(zip(names,nums)):
            ty={'3V3':'power_out','GND':'power_in','5V':'power_in'}.get(n,'bidirectional'); nm=n if not n.isdigit() else 'GPIO'+n
            o+=f'(pin {ty} line (at {x} {f(7.62-i*G)} {a}) (length 5.08) (name "{nm}" (effects (font (size 1.27 1.27)))) (number "{k}" (effects (font (size 1.27 1.27)))))'
    return o+'))'
E32=esp()
open(HW+'symbols/cosplay.kicad_sym','w').write('(kicad_symbol_lib (version 20251024) (generator "kicad_symbol_editor") (generator_version "10.0")\n'+hct+'\n'+E32+'\n)\n')
open(HW+'sym-lib-table','w').write('(sym_lib_table\n  (version 7)\n  (lib (name "cosplay")(type "KiCad")(uri "${KIPRJMOD}/symbols/cosplay.kicad_sym")(options "")(descr "Project symbols"))\n)\n')
open(HW+'fp-lib-table','w').write('(fp_lib_table\n  (version 7)\n  (lib (name "cosplay")(type "KiCad")(uri "${KIPRJMOD}/footprints/cosplay.pretty")(options "")(descr "Project footprints"))\n)\n')
cache={}
def getsym(lid):
    if lid not in cache:
        l,n=lid.split(':'); s={'cosplay:SN74HCT125N':hct,'cosplay:ESP32-C3_SuperMini':E32}.get(lid) or libsym(l,n)
        pins={}
        for m in re.finditer(r'\(symbol "'+re.escape(n)+r'_(\d+)_(\d+)"',s):
            b=block(s,m.start())
            for q in re.finditer(r'\(pin \w+ \w+\s+\(at ([-\d.]+) ([-\d.]+) (\d+)\).*?\(number "([^"]*)"',b,re.S): pins[q[4]]=(int(m[1]),float(q[1]),float(q[2]),int(q[3]))
        cache[lid]=(s.replace(f'(symbol "{n}"',f'(symbol "{lid}"',1),pins)
    return cache[lid]
ROOT=U('root')
FP={}; 
class Sheet:
    def __init__(s,name,file,page,paper='A4'):
        s.name,s.file,s.page,s.paper=name,file,page,paper; s.su=U('sheet'+file); s.o=[];s.libs=set();s.n=0;s.pos={}
    def id(s): s.n+=1; return U(s.file+str(s.n))
    def sym(s,lid,ref,val,x,y,rot=0,mir='',unit=1,fp='',dnp=False,fields={},ro=None,vo=None,hidev=False,bom=True,hider=False):
        """x,y in grid units"""
        body,pins=getsym(lid); s.libs.add(lid); X,Y=x*G,y*G
        for n,(u,px,py,a) in pins.items():
            if u not in (0,unit): continue
            c,si=round(math.cos(math.radians(rot))),round(math.sin(math.radians(rot)))
            qx,qy=px*c-py*si,px*si+py*c
            dx,dy=-round(math.cos(math.radians(a))),-round(math.sin(math.radians(a)))
            ex,ey=dx*c-dy*si,dx*si+dy*c
            if mir=='y': qx,ex=-qx,-ex
            s.pos[(ref,n)]=((X+qx)/G,(Y-qy)/G,ex,-ey)
        ro=ro or (1,-.5); vo=vo or (1,.5)
        fa=90 if rot in(90,270) else 0   # keep text horizontal
        jr='left' if ro[0]>0 else ('right' if ro[0]<0 else ''); jv='left' if vo[0]>0 else ('right' if vo[0]<0 else '')
        if mir=='y': jr={'left':'right','right':'left','':''}[jr]; jv={'left':'right','right':'left','':''}[jv]
        o=f'(symbol (lib_id "{lid}") (at {f(X)} {f(Y)} {rot}) {"(mirror y) " if mir else ""}(unit {unit}) (exclude_from_sim no) (in_bom {"yes" if bom else "no"}) (on_board {"no" if ref[0]=="#" else "yes"}) (dnp {"yes" if dnp else "no"}) (uuid "{U("sym"+ref+str(unit))}")'
        o+=prop('Reference',ref,X+ro[0]*G,Y+ro[1]*G,ref[0]=='#' or hider,jr,fa)+prop('Value',val,X+vo[0]*G,Y+vo[1]*G,hidev,jv,fa)
        ds=re.search(r'property "Datasheet" "([^"]*)"',body); de=re.search(r'property "Description" "((?:[^"\\]|\\.)*)"',body)
        o+=prop('Footprint',fp,X,Y,True)+prop('Datasheet',fields.get('Datasheet',ds[1] if ds else ''),X,Y,True)+prop('Description',de[1] if de else '',X,Y,True)
        for k,v in fields.items():
            if k!='Datasheet': o+=prop(k,v,X,Y,True)
        for n,(u,*_) in pins.items(): o+=f'(pin "{n}" (uuid "{U("pin"+ref+str(unit)+n)}"))'
        o+=f'(instances (project "cosplay-controller-c3" (path "/{ROOT}" (reference "{ref}") (unit {unit})))))'
        s.o.append(o)
    def p(s,ref,n): return s.pos[(ref,str(n))][:2]
    def wire(s,*pts):
        for a,b in zip(pts,pts[1:]):
            if a==b: continue
            s.o.append(f'(wire (pts (xy {f(a[0]*G)} {f(a[1]*G)}) (xy {f(b[0]*G)} {f(b[1]*G)})) (stroke (width 0) (type default)) (uuid "{s.id()}"))')
    def j(s,*pts):
        for a in pts: s.o.append(f'(junction (at {f(a[0]*G)} {f(a[1]*G)}) (diameter 0) (color 0 0 0 0) (uuid "{s.id()}"))')
    def lab(s,net,x,y,d='r'):
        a,ju={'r':(0,'left'),'l':(180,'right'),'u':(90,'left'),'d':(270,'right')}[d]
        s.o.append(f'(global_label "{net}" (shape passive) (at {f(x*G)} {f(y*G)} {a}) (effects (font (size 1.27 1.27)) (justify {ju})) (uuid "{s.id()}") (property "Intersheetrefs" "${{INTERSHEET_REFS}}" (at {f(x*G)} {f(y*G)} 0) (hide yes) (effects (font (size 1.27 1.27)))))')
    pw=0
    def gnd(s,x,y): Sheet.pw+=1; s.sym('power:GND',f'#PWR{Sheet.pw:03}','GND',x,y,vo=(0,1.6),bom=False)
    def v33(s,x,y): Sheet.pw+=1; s.sym('power:+3V3',f'#PWR{Sheet.pw:03}','+3V3',x,y,vo=(0,-1.4),bom=False)
    fl=0
    def flag(s,x,y): Sheet.fl+=1; s.sym('power:PWR_FLAG',f'#FLG{Sheet.fl:02}','PWR_FLAG',x,y,vo=(0,-1.6),bom=False)
    def nc(s,ref,n): x,y=s.p(ref,n); s.o.append(f'(no_connect (at {f(x*G)} {f(y*G)}) (uuid "{s.id()}"))')
    def stub(s,ref,n,net,l=1):
        x,y,ex,ey=s.pos[(ref,str(n))]; q=(x+ex*l,y+ey*l); s.wire((x,y),q)
        if net=='GND': s.gnd(*q)
        elif net=='+3V3': s.v33(*q)
        else: s.lab(net,*q,{(1,0):'r',(-1,0):'l',(0,-1):'u',(0,1):'d'}[(ex,ey)])
    def text(s,t,x,y,size=1.5,bold=False):
        t=t.replace('\n','\\n')
        s.o.append(f'(text "{t}" (exclude_from_sim no) (at {f(x*G)} {f(y*G)} 0) (effects (font (size {size} {size}){" (bold yes)" if bold else ""}) (justify left top)) (uuid "{s.id()}"))')
    def write(s,root=False):
        o=f'(kicad_sch (version 20260306) (generator "eeschema") (generator_version "10.0") (uuid "{ROOT if root else U("file"+s.file)}") (paper "{s.paper}")\n(title_block (title "{s.name}") (company "Cosplay Prop Controller") (date "2026-12-25") (rev "0.4") (comment 1 "PRELIMINARY - not released for fabrication"))\n(lib_symbols {" ".join(getsym(l)[0] for l in sorted(s.libs))})\n'+'\n'.join(s.o)
        if root: o+='\n(sheet_instances (path "/" (page "1")))'
        o+='\n(embedded_fonts no)\n)\n'; open(HW+s.file,'w').write(o)
