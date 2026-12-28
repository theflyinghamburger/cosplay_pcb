import uuid,re,json,pathlib
P=pathlib.Path('/home/czar/code/misc/cosplay_pcb/voiceChanger/hardware'); K=pathlib.Path('/tmp/claude-1000/s/192864931073/scratchpad/kicad/share/kicad/symbols')
NS=uuid.UUID('6a2f0c3e-1111-4222-8333-c3c3c3c3c3c3'); U=lambda s:str(uuid.uuid5(NS,s)); ROOT=U('root'); PRJ='voice-changer'
F=lambda s=1.27,x='':f'(effects (font (size {s} {s})){x})'
def custom(name,ref,desc,left,right,w,ds):
    n=max(len(left),len(right)); h=n*2.54/2+1.27
    s=f'(symbol "{name}" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)\n'
    for k,v,y,hide in [('Reference',ref,h+1.27,''),('Value',name,-h-1.27,''),('Footprint','',0,'(hide yes)'),('Datasheet',ds,0,'(hide yes)'),('Description',desc,0,'(hide yes)')]:
        s+=f' (property "{k}" "{v}" (at 0 {y:.2f} 0) {hide} {F()})\n'
    s+=f' (symbol "{name}_0_1" (rectangle (start {-w} {h:.3f}) (end {w} {-h:.3f}) (stroke (width 0.254) (type default)) (fill (type background))))\n (symbol "{name}_1_1"\n'
    for side,rows in((-1,left),(1,right)):
        for i,(num,nm,t) in enumerate(rows):
            y=(n-1)*1.27-i*2.54
            s+=f'  (pin {t} line (at {side*(w+5.08):.2f} {y:.2f} {0 if side<0 else 180}) (length 5.08) (name "{nm}" {F()}) (number "{num}" {F()}))\n'
    return s+' )\n)'
L=[(1,'5V','power_in'),(2,'GND','power_in'),(3,'3V3','power_out')]+[(4+i,f'GPIO{4-i}','bidirectional') for i in range(5)]
R=[(9+i,g,'bidirectional') for i,g in enumerate(['GPIO5','GPIO6','GPIO7','GPIO8','GPIO9','GPIO10','GPIO20','GPIO21'])]
C3DS='https://documentation.espressif.com/esp32-c3_datasheet_en.pdf'; AMDS='https://www.analog.com/media/en/technical-documentation/data-sheets/max98357a-max98357b.pdf'
AMP=[(1,'LRC','input'),(2,'BCLK','input'),(3,'DIN','input'),(4,'GAIN','passive'),(5,'SD','passive'),(6,'GND','power_in'),(7,'VIN','power_in')]
cust={'ESP32-C3_SuperMini':custom('ESP32-C3_SuperMini','U','ESP32-C3 SuperMini, 16 pads, numbered 1-8 and 9-16 from the USB end',L,R,12.7,C3DS),
      'MAX98357A_Breakout':custom('MAX98357A_Breakout','J','MAX98357A I2S amplifier breakout, 7-pin header',AMP,[],10.16,AMDS)}
(P/'symbols/voice.kicad_sym').write_text('(kicad_symbol_lib (version 20251024) (generator "kicad_symbol_editor") (generator_version "10.0")\n'+'\n'.join(cust.values())+'\n)\n')
libs={}
def lib(i):
    if i in libs: return
    a,b=i.split(':')
    t=cust[b] if a=='voice' else (lambda t:t[t.index('(symbol "'):t.rindex(')')].strip())((K/f'{a}.kicad_symdir/{b}.kicad_sym').read_text())
    libs[i]=t.replace(f'(symbol "{b}"',f'(symbol "{i}"',1)
out=[]; meta={}; cnt=0
def sym(i,ref,val,x,y,fp='',ds='',rp=None,vp=None,desc='',pins=(),hide=False):
    lib(i); u=U(ref)
    rp=rp or (x,y-5); vp=vp or (x,y+5)
    pw=ref.startswith('#')
    s=f'(symbol (lib_id "{i}") (at {x} {y} 0) (unit 1) (exclude_from_sim no) (in_bom {"no" if pw or ref[0]=="H" else "yes"}) (on_board yes) (dnp no) (uuid "{u}")\n'
    j='' if i.startswith('power') or i.startswith('voice') else '(justify left)'
    j2=lambda: f'(effects (font (size 1.27 1.27)) {j})'
    for k,v,(a,b),h in [('Reference',ref,rp,pw),('Value',val,vp,hide),('Footprint',fp,(x,y),1),('Datasheet',ds,(x,y),1),('Description',desc,(x,y),1)]:
        s+=f' (property "{k}" "{v}" (at {a} {b} 0) {"(hide yes)" if h else ""} {j2()})\n'
    for n in pins: s+=f' (pin "{n}" (uuid "{U(ref+"p"+str(n))}"))\n'
    s+=f' (instances (project "{PRJ}" (path "/{ROOT}" (reference "{ref}") (unit 1)))))'
    out.append(s)
    if not pw: meta[ref]=dict(uuid=u,value=val,fp=fp,ds=ds,desc=desc)
def w(*p):
    for a,b in zip(p,p[1:]): out.append(f'(wire (pts (xy {a[0]} {a[1]}) (xy {b[0]} {b[1]})) (stroke (width 0) (type default)) (uuid "{U(f"w{a}{b}")}"))')
def dot(x,y): out.append(f'(junction (at {x} {y}) (diameter 0) (color 0 0 0 0) (uuid "{U(f"j{x},{y}")}"))')
def lab(n,x,y,right=False): out.append(f'(label "{n}" (at {x} {y} 0) (effects (font (size 1.27 1.27)) (justify {"right" if right else "left"} bottom)) (uuid "{U(f"l{n}{x},{y}")}"))')
def nc(x,y): out.append(f'(no_connect (at {x} {y}) (uuid "{U(f"n{x},{y}")}"))')
def text(t,x,y,s=1.27,b=''): out.append(f'(text "{t}" (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {s} {s}) {b}) (justify left top)) (uuid "{U(f"t{x},{y}")}"))')
def box(x,y,X,Y): out.append(f'(rectangle (start {x} {y}) (end {X} {Y}) (stroke (width 0.15) (type dash)) (fill (type none)) (uuid "{U(f"b{x},{y}")}"))')
g=lambda n:round(n*1.27,2)
def pwr(n,x,y):
    global cnt; cnt+=1
    m={'+5V_BUS':'+5V','+3V3':'+3V3','GND':'GND','PWR_FLAG':'PWR_FLAG'}[n]
    sym('power:'+m,('#FLG' if n=='PWR_FLAG' else '#PWR')+f'{cnt:02d}',n,x,y,vp=(x,y+3.8 if n=='GND' else y-3.8),pins=(1,))
# --- power ---
box(g(9),g(12),g(104),g(43)); text('POWER',g(10),g(13),1.8,'bold')
sym('Connector_Generic:Conn_01x02','J1','5V IN',g(20),g(26),'voice:PowerWire_1x02_P4.80mm_Relief','',(g(18),g(23)),(g(18),g(31)),'Wire pads for the protected 5 V harness',(1,2))
# connector pins face left; feed from the left
w((g(16),g(26)),(g(14),g(26)),(g(14),g(20)),(g(70),g(20))); w((g(16),g(28)),(g(14),g(28)),(g(14),g(34)),(g(56),g(34)))
for i,(x,r,v,s,f,d) in enumerate([(34,'C1','220u 10V','Device:C_Polarized','Capacitor_THT:CP_Radial_D6.3mm_P2.50mm','Bulk capacitor, at J3'),(46,'C2','100n 50V','Device:C','Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm','5 V bypass, at J3')]):
    sym(s,r,v,g(x),g(27),f,'',(g(x+1.5),g(25)),(g(x+1.5),g(29)),d,(1,2)); w((g(x),g(24)),(g(x),g(20))); w((g(x),g(30)),(g(x),g(34))); dot(g(x),g(20)); dot(g(x),g(34))
pwr('+5V_BUS',g(26),g(20)); dot(g(26),g(20)); pwr('GND',g(26),g(34)); dot(g(26),g(34))
pwr('PWR_FLAG',g(56),g(20)); dot(g(56),g(20)); pwr('PWR_FLAG',g(56),g(34))
sym('Jumper:Jumper_2_Open','JP1','SERVICE LINK',g(74),g(20),'Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical','',(g(72),g(16)),(g(69),g(23)),'Remove if J1 and USB are both connected',(1,2))
w((g(78),g(20)),(g(94),g(20))); lab('MCU_5V',g(94),g(20),1); pwr('PWR_FLAG',g(84),g(20)); dot(g(84),g(20))
text('Fuse and polarity protection are OFF BOARD,\\nin the J1 harness. Remove JP1 if J1 and USB\\nwill both be connected.',g(60),g(27))
# --- MCU ---
box(g(9),g(46),g(104),g(86)); text('ESP32-C3 SUPERMINI',g(10),g(47),1.8,'bold')
ux,uy=g(54),g(65)
sym('voice:ESP32-C3_SuperMini','U1','ESP32-C3 SuperMini',ux,uy,'voice:ESP32-C3_SuperMini_Socket',C3DS,(ux,uy-13),(ux,uy+13),'ESP32-C3 SuperMini on two 1x8 sockets',range(1,17))
yl=lambda i:round(uy-8.89+i*2.54,2); xl=round(ux-17.78,2); xr=round(ux+17.78,2)
w((xl,yl(0)),(g(22),yl(0))); lab('MCU_5V',g(22),yl(0))
w((xl,yl(1)),(g(18),yl(1)),(g(18),g(63))); pwr('GND',g(18),g(63))
w((xl,yl(2)),(g(28),yl(2)),(g(28),g(54)),) ; pwr('+3V3',g(28),g(54))
w((xl,yl(3)),(g(26),yl(3))); lab('SWITCH_N',g(26),yl(3))
w((xl,yl(4)),(g(26),yl(4))); lab('I2S_RX',g(26),yl(4))
for i in (5,6,7): nc(xl,yl(i)); nc(xr,yl(i))
for i in (3,4): nc(xr,yl(i))
for i,n in enumerate(['I2S_BCLK','I2S_WS','I2S_TX']): w((xr,yl(i)),(g(84),yl(i))); lab(n,g(84),yl(i),1)
text('GPIO2, 8 and 9 are boot straps; GPIO21 prints the boot log. All left open.\\nPads 1-8 and 9-16 count from the USB end. Compare with your module.',g(30),g(80))
# --- mic ---
box(g(108),g(12),g(224),g(43)); text('MICROPHONE (INMP441, on a cable)',g(109),g(13),1.8,'bold')
jx,jy=g(196),g(26)
sym('Connector_Generic:Conn_01x06','J2','MIC',jx,jy,'Connector_JST:JST_PH_B6B-PH-K_1x06_P2.00mm_Vertical','https://www.jst-mfg.com/product/pdf/eng/ePH.pdf',(jx-1,g(20)),(jx-1,g(34)),'INMP441 cable, JST-PH 6-pin',range(1,7))
py=lambda i:round(jy-5.08+i*2.54,2); px=round(jx-5.08,2)
w((px,py(0)),(g(122),py(0))); pwr('+3V3',g(122),py(0))
sym('Device:C','C3','100n 50V',g(130),g(27),'Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm','',(g(131.5),g(25)),(g(131.5),g(29)),'Mic supply bypass',(1,2))
w((g(130),py(0)),(g(130),g(24))); dot(g(130),py(0)); w((g(130),g(30)),(g(130),g(36))); 
w((px,py(1)),(g(186),py(1)),(g(186),g(36))); w((px,py(5)),(g(190),py(5)),(g(190),g(36))); w((g(130),g(36)),(g(190),g(36))); dot(g(186),g(36))
pwr('GND',g(150),g(36)); dot(g(150),g(36))
sym('Device:C','C4','10u 16V',g(141),g(27),'Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm','',(g(142.5),g(25)),(g(142.5),g(29)),'Mic supply reservoir, ceramic',(1,2))
w((g(141),py(0)),(g(141),g(24))); dot(g(141),py(0)); w((g(141),g(30)),(g(141),g(36))); dot(g(141),g(36))
sym('Device:R','R2','100k',g(170),g(33),'Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal','',(g(171.5),g(32)),(g(171.5),g(34)),'Pull-down on mic data',(1,2))
for i,n in ((2,'MIC_SCK'),(3,'MIC_WS')): w((px,py(i)),(g(174),py(i))); lab(n,g(174),py(i))
for r,x,a,b in (('R3',186,'I2S_BCLK','MIC_SCK'),('R4',206,'I2S_WS','MIC_WS')):
    sym('Device:R',r,'33',g(x),g(100),'Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal','',(g(x+1.5),g(99)),(g(x+1.5),g(101)),'Series resistor, mic cable clock',(1,2))
    w((g(x),g(97)),(g(x),g(95)),(g(x-10),g(95))); lab(a,g(x-10),g(95)); w((g(x),g(103)),(g(x),g(105)),(g(x-10),g(105))); lab(b,g(x-10),g(105))
box(g(154),g(89),g(224),g(110)); text('MIC CABLE DAMPING',g(155),g(90),1.8,'bold')
text('Only the mic\\nbranch is damped.\\nThe amplifier is\\nfed directly.',g(156),g(96))
w((px,py(4)),(g(158),py(4))); lab('I2S_RX',g(158),py(4)); dot(g(170),py(4))
w((g(170),py(4)),(g(170),g(30))) if py(4)!=g(30) else None
dot(g(170),g(36))
text('1 3V3 (3.3 V ONLY)\\n2 GND\\n3 SCK\\n4 WS\\n5 SD\\n6 L/R, to GND\\n   (left slot)',g(203),g(20),1.1)
# --- amp ---
box(g(108),g(46),g(224),g(86)); text('AMPLIFIER (MAX98357A breakout, plugs in)',g(109),g(47),1.8,'bold')
ax,ay=g(160),g(63)
sym('voice:MAX98357A_Breakout','J3','MAX98357A',ax,ay,'voice:MAX98357A_Breakout_Socket',AMDS,(ax,ay-12),(ax,ay+12),'MAX98357A breakout on a 1x7 socket',range(1,8))
ap=lambda i:round(ay-7.62+i*2.54,2); a0=round(ax-15.24,2)
for i,n in enumerate(['I2S_WS','I2S_BCLK','I2S_TX']): w((a0,ap(i)),(g(132),ap(i))); lab(n,g(132),ap(i))
nc(a0,ap(3)); nc(a0,ap(4))
w((a0,ap(5)),(g(140),ap(5)),(g(140),g(74))); pwr('GND',g(140),g(74))
w((a0,ap(6)),(g(122),ap(6)),(g(122),g(66))); pwr('+5V_BUS',g(122),g(66))
text('GAIN open = 9 dB. SD open = (L+R)/2, using the\\nbreakout 1M pull-up. Check that yours has it.\\n\\nThe speaker connects to the breakout, not here.\\nNEITHER speaker wire is GND.',g(174),g(56))
# --- button ---
box(g(9),g(89),g(104),g(110)); text('MODE BUTTON',g(10),g(90),1.8,'bold')
sym('Connector_Generic:Conn_01x02','J4','BUTTON',g(56),g(98),'Connector_JST:JST_PH_B2B-PH-K_1x02_P2.00mm_Vertical','https://www.jst-mfg.com/product/pdf/eng/ePH.pdf',(g(55),g(95)),(g(55),g(103)),'Mode button, JST-PH 2-pin',(1,2))
w((g(52),g(98)),(g(34),g(98))); lab('SWITCH_N',g(34),g(98)); w((g(52),g(100)),(g(48),g(100)),(g(48),g(104))); pwr('GND',g(48),g(104))
text('Normally open. Pressed = LOW.\\nUses the internal pull-up of GPIO4.',g(66),g(97))
# --- mech ---
box(g(108),g(89),g(150),g(110)); text('MOUNTING (M2)',g(109),g(90),1.8,'bold')
for i in (1,2): sym('Mechanical:MountingHole',f'H{i}','M2',g(104+i*14),g(100),'MountingHole:MountingHole_2.2mm_M2','',(g(106+i*14),g(99)),(g(106+i*14),g(101)),'M2 mounting hole')
hdr=f'(kicad_sch (version 20260306) (generator "eeschema") (generator_version "10.0") (uuid "{ROOT}") (paper "A4")\n(title_block (title "Cosplay voice changer carrier") (date "2026-12-25") (rev "0.7") (comment 1 "PRELIMINARY - not released for fabrication"))\n'
(P/f'{PRJ}.kicad_sch').write_text(hdr+'(lib_symbols '+'\n'.join(libs.values())+')\n'+'\n'.join(out)+'\n(sheet_instances (path "/" (page "1")))\n(embedded_fonts no)\n)\n')
json.dump(meta,open('/tmp/claude-1000/s/192864931073/scratchpad/gen/meta.json','w'))
for t,l,d in(('sym','symbols/voice.kicad_sym','symbols'),('fp','footprints/voice.pretty','footprints')):
    (P/f'{t}-lib-table').write_text(f'({t}_lib_table\n  (version 7)\n  (lib (name "voice")(type "KiCad")(uri "${{KIPRJMOD}}/{l}")(options "")(descr "Project {d}"))\n)\n')
d=json.load(open(P.parents[1]/'cosplay-controller/hardware/cosplay-controller.kicad_pro'))
d['meta']['filename']=PRJ+'.kicad_pro'; d['sheets']=[[ROOT,'Root']]
n=d['net_settings']; base=dict(n['classes'][0]); base.update(track_width=0.25,clearance=0.2)
n['classes']=[base,dict(base,name='Power',track_width=1.0,priority=0),dict(base,name='V33',track_width=0.5,priority=1)]
n['netclass_patterns']=[{'netclass':c,'pattern':p} for c,p in (('Power','+5V_BUS'),('Power','/MCU_5V'),('V33','+3V3'))]; n['netclass_assignments']=None
(P/f'{PRJ}.kicad_pro').write_text(json.dumps(d,indent=2).replace('cosplay-controller',PRJ)+chr(10))
