import pcbnew as pn,json,sys,pathlib,re,math
import xml.etree.ElementTree as ET
S='/tmp/claude-1000/s/192864931073/scratchpad/'; HW='/home/czar/code/misc/cosplay_pcb/voiceChanger/hardware/'; KF=S+'kicad/share/kicad/footprints/'
MM=pn.FromMM; V=lambda x,y:pn.VECTOR2I(MM(x),MM(y)); OX,OY=100,80; B=lambda x,y:V(x+OX,y+OY)
F,Bk=pn.F_Cu,pn.B_Cu
# ---------- project footprints ----------
def line(p,l,pts,w=0.12,close=False):
    q=pts+[pts[0]] if close else pts
    for a,b in zip(q,q[1:]):
        s=pn.PCB_SHAPE(p,pn.SHAPE_T_SEGMENT); s.SetStart(V(*a)); s.SetEnd(V(*b)); s.SetLayer(l); s.SetWidth(MM(w)); p.Add(s)
rect=lambda x,y,X,Y:[(x,y),(X,y),(X,Y),(x,Y)]
def txt(p,t,x,y,l=pn.F_SilkS,s=0.8,a=0,th=None,j=0,inv=False):
    o=pn.PCB_TEXT(p); o.SetText(t); o.SetPosition(V(x,y)); o.SetLayer(l); o.SetTextSize(V(s,s)); o.SetTextThickness(MM(th or max(.12,s*.15))); o.SetTextAngleDegrees(a)
    o.SetHorizJustify({0:pn.GR_TEXT_H_ALIGN_CENTER,-1:pn.GR_TEXT_H_ALIGN_LEFT,1:pn.GR_TEXT_H_ALIGN_RIGHT}[j])
    if l in(pn.B_SilkS,): o.SetMirrored(True)
    p.Add(o)
def pad(f,n,x,y,d=1.7,h=1.0,first=False,np=False):
    p=pn.PAD(f); p.SetNumber(n); p.SetAttribute(pn.PAD_ATTRIB_NPTH if np else pn.PAD_ATTRIB_PTH)
    p.SetShape(pn.PAD_SHAPE_RECT if first else pn.PAD_SHAPE_CIRCLE); p.SetSize(V(d,d)); p.SetDrillSize(V(h,h)); p.SetPosition(V(x,y))
    p.SetLayerSet(p.UnplatedHoleMask() if np else p.PTHMask()); f.Add(p)
def fp(name,ref,desc,refpos):
    f=pn.FOOTPRINT(None); f.SetFPID(pn.LIB_ID('voice',name)); f.SetAttributes(pn.FP_THROUGH_HOLE); f.SetLibDescription(desc)
    f.Reference().SetText(ref+'**'); f.Reference().SetPosition(V(*refpos)); f.Value().SetText(name); f.Value().SetLayer(pn.F_Fab); f.Value().SetPosition(V(refpos[0],refpos[1]+1.5))
    for t in(f.Reference(),f.Value()): t.SetTextSize(V(.8,.8)); t.SetTextThickness(MM(.12))
    return f
def model(f,name,x,y,rot=0,z=0):
    m=pn.FP_3DMODEL(); m.m_Filename=('' if name[0]=='$' else '${KICAD10_3DMODEL_DIR}/')+name; m.m_Offset=pn.VECTOR3D(x,-y,z); m.m_Rotation=pn.VECTOR3D(0,0,rot); f.Models().push_back(m)
LIB=HW+'footprints/voice.pretty'
def save(f): pn.PCB_IO_MGR.FindPlugin(pn.PCB_IO_MGR.KICAD_SEXP).FootprintSave(LIB,f)
# U1: origin pad 1 (5V), antenna towards -Y, USB towards +Y, seen from above with components up
u=fp('ESP32-C3_SuperMini_Socket','U','ESP32-C3 SuperMini on two 1x8 2.54 mm sockets, rows 15.24 mm apart, seen from the component side. Antenna at the top. Body 22.5 x 18 mm; antenna end is 3.1-3.5 mm past pads 8/16 depending on the source. Measure your module.',(7.62,-6))
for i in range(8): pad(u,str(1+i),0,-2.54*i,first=i==0); pad(u,str(9+i),15.24,-2.54*i)
b=rect(-1.38,-21.15,16.62,1.5); line(u,pn.F_CrtYd,rect(-1.63,-21.5,16.87,1.75),.05,True); line(u,pn.F_Fab,b,.1,True)
line(u,pn.F_Fab,rect(3.12,-3.9,12.12,3.4),.1,True); txt(u,'USB-C',7.62,0,pn.F_Fab); txt(u,'ANTENNA',7.62,-19.5,pn.F_Fab)
line(u,pn.F_SilkS,[(-1.5,1.62),(16.74,1.62)]); 
for x in(-1.5,16.74): line(u,pn.F_SilkS,[(x,1.62),(x,-18.9)])
for x in(0,15.24): model(u,'Connector_PinSocket_2.54mm.3dshapes/PinSocket_1x08_P2.54mm_Vertical.step',x,-17.78)
model(u,'${KIPRJMOD}/3dmodels/ESP32-C3_SuperMini.step',0,0)
save(u)
# J3: origin pad 1 (LRC); module body extends to +X, speaker terminal at the far end
a=fp('MAX98357A_Breakout_Socket','J','MAX98357A breakout (Adafruit 3006 outline 17.78 x 19.05 mm) on a 1x7 2.54 mm socket, component side up. Speaker terminal at +X. Clones vary: compare before ordering.',(9,3))
for i in range(7): pad(a,str(i+1),0,2.54*i,first=i==0)
b=rect(-2.54,-1.27,16.51,16.51); line(a,pn.F_CrtYd,rect(-2.7,-1.5,16.6,16.75),.05,True); line(a,pn.F_Fab,b,.1,True); line(a,pn.F_SilkS,b,.12,True)
line(a,pn.F_Fab,rect(9.5,4.1,16.51,11.1),.1,True); txt(a,'SPK',13,7.6,pn.F_Fab)
model(a,'Connector_PinSocket_2.54mm.3dshapes/PinSocket_1x07_P2.54mm_Vertical.step',0,0); model(a,'${KIPRJMOD}/3dmodels/MAX98357A_Breakout.step',0,0); save(a)
# J1: wire pads + strain relief holes
j=fp('PowerWire_1x02_P4.80mm_Relief','J','Two solder pads for 0.5-0.75 mm2 (20-18 AWG) wire, 4.8 mm apart, with strain-relief holes 5.5 mm away',(2.4,-3.2))
pad(j,'1',0,0,2.6,1.6,True); pad(j,'2',4.8,0,2.6,1.6)
for x in(0,4.8): pad(j,'',x,5.5,2.8,2.8,np=True); line(j,pn.F_SilkS,[(x,1.6),(x,3.8)])
line(j,pn.F_CrtYd,rect(-1.7,-1.6,6.5,7.2),.05,True); line(j,pn.F_Fab,rect(-1.3,-1.3,6.1,6.9),.1,True); save(j)
# ---------- board ----------
bd=pn.BOARD(); bd.SetFileName(HW+'voice-changer.kicad_pcb')
ds=bd.GetDesignSettings(); ds.SetBoardThickness(MM(1.6)); ds.SetCopperLayerCount(2)
tb=bd.GetTitleBlock(); tb.SetTitle('Cosplay voice changer carrier'); tb.SetDate('2026-12-25'); tb.SetRevision('0.7'); tb.SetComment(0,'PRELIMINARY - not released for fabrication')
ds.SetAuxOrigin(B(0,35))
W,H=55,35; NX0,NX1,NY=3.7,15.5,6.0
def edge(a,c,arc=None):
    s=pn.PCB_SHAPE(bd,pn.SHAPE_T_ARC if arc else pn.SHAPE_T_SEGMENT)
    if arc: s.SetArcGeometry(B(*a),B(*arc),B(*c))
    else: s.SetStart(B(*a)); s.SetEnd(B(*c))
    s.SetLayer(pn.Edge_Cuts); s.SetWidth(MM(.1)); bd.Add(s)
def outline(v):  # (x,y,radius) polygon with rounded corners
    n=len(v); seg=[]
    for i,(x,y,r) in enumerate(v):
        p,q=v[i-1],v[(i+1)%n]; un=lambda a:((a[0]-x)/math.dist(a[:2],(x,y)),(a[1]-y)/math.dist(a[:2],(x,y)))
        d,e=un(p),un(q); s=(x+d[0]*r,y+d[1]*r); t=(x+e[0]*r,y+e[1]*r); c=(x+(d[0]+e[0])*r,y+(d[1]+e[1])*r); m=(c[0]-(d[0]+e[0])*r/math.sqrt(2),c[1]-(d[1]+e[1])*r/math.sqrt(2)); seg.append((s,m,t))
    for i,(s,m,t) in enumerate(seg): edge(s,t,m); edge(t,seg[(i+1)%n][0])
outline([(0,0,1),(NX0,0,.5),(NX0,NY,1),(NX1,NY,1),(NX1,0,.5),(W,0,1.5),(W,H,1.5),(0,H,1.5)])
nets={}; padnet={}
for n in ET.parse(S+'net.xml').iter('net'):
    i=pn.NETINFO_ITEM(bd,n.get('name')); bd.Add(i); nets[n.get('name')]=i
    for k in n.iter('node'): padnet[k.get('ref'),k.get('pin')]=i
meta=json.load(open(S+'gen/meta.json'))
place=dict(U1=(2.0,19.78,0),J3=(38.4,2.8,0),J2=(19.7,30.65,0),J4=(35.0,30.65,0),J1=(45,27,0),JP1=(30.84,22.6,-90),C1=(33.1,14.6,180),C2=(40.4,21.5,0),C3=(8.5,27.6,0),C4=(8.5,30.8,0),R2=(27.95,26.5,0),R3=(16.08,23.5,0),R4=(18.08,26.9,0),H1=(3,32,0),H2=(52.3,22.6,0))
fps={}
for r,(x,y,rot) in place.items():
    m=meta[r]; l,n=m['fp'].split(':'); f=pn.FootprintLoad(LIB if l=='voice' else KF+l+'.pretty',n); f.SetFPID(pn.LIB_ID(l,n))
    f.SetReference(r); f.SetValue(m['value']); bd.Add(f); f.SetPosition(B(x,y)); f.SetOrientationDegrees(rot)
    f.SetPath(pn.KIID_PATH('/'+m['uuid'])); f.SetSheetname('/'); f.SetSheetfile('voice-changer.kicad_sch')
    for k,q in(('Datasheet',m['ds']),('Description',m['desc'])): f.GetField(k).SetText(q)
    if r[0]=='H': f.SetExcludedFromBOM(True)
    for p in f.Pads():
        if (r,p.GetNumber()) in padnet: p.SetNet(padnet[r,p.GetNumber()])
    fps[r]=f
def P(r,n): q=[p for p in fps[r].Pads() if p.GetNumber()==str(n)][0].GetPosition(); return (pn.ToMM(q.x)-OX,pn.ToMM(q.y)-OY)
def tr(net,w,l,*pts):
    for a,c in zip(pts,pts[1:]):
        if math.dist(a,c)<1e-6: continue
        t=pn.PCB_TRACK(bd); t.SetStart(B(*a)); t.SetEnd(B(*c)); t.SetWidth(MM(w)); t.SetLayer(l); t.SetNet(nets[net]); bd.Add(t)
def via(net,x,y):
    t=pn.PCB_VIA(bd); t.SetPosition(B(x,y)); t.SetWidth(MM(.8)); t.SetDrill(MM(.4)); t.SetNet(nets[net]); bd.Add(t)
s=.25
def ch(x0,y0,x1,y1,c=.8):  # horizontal then up, 45 degree corner
    return [(x0,y0),(x1-c,y0),(x1,y0-c),(x1,y1)]
def to(p,x,c=.8): return [(x,p[1]+c),(x+c,p[1]),p]
q=P('U1',10); d=P('J3',1); tr('/I2S_WS',s,F,q,(27.6,q[1]),(28.1,q[1]-.5),*to(d,28.1))
q=P('U1',9); d=P('J3',2); tr('/I2S_BCLK',s,F,q,(28.1,q[1]),(28.6,q[1]-.5),*to(d,28.6))
q=P('U1',11); d=P('J3',3); tr('/I2S_TX',s,F,q,(15.5,q[1]+1.74),(15.5,20.4),(16.3,21.2),(28.6,21.2),(29.1,20.7),*to(d,29.1))
a=P('U1',9); r=P('R3',1); tr('/I2S_BCLK',s,Bk,a,(17.24,22.34),r); tr('/MIC_SCK',s,Bk,P('R3',2),P('J2',3))
a=P('U1',10); r=P('R4',1); tr('/I2S_WS',s,Bk,a,(18.0,17.24),(18.7,17.94),(18.7,26.2),r); tr('/MIC_WS',s,Bk,P('R4',2),P('J2',4))
a=P('U1',4); tr('/SWITCH_N',s,Bk,a,(4.4,a[1]),(5.2,a[1]+.8),(5.2,24.85)); via('/SWITCH_N',5.2,24.85); d=P('J4',1)
tr('/SWITCH_N',s,F,(5.2,24.85),(32.7,24.85),(33.2,25.35),(33.2,28.85),d)
a=P('U1',5); tr('/I2S_RX',s,Bk,a,(5.3,a[1]),(6.1,a[1]+.8),(6.1,25.75)); via('/I2S_RX',6.1,25.75); r=P('R2',1); d=P('J2',5)
tr('/I2S_RX',s,F,(6.1,25.75),(6.6,25.75),(6.85,25.5),(26.95,25.5),r,(27.95,30.4),d)
a=P('U1',3); c=P('C3',1); d=P('J2',1); tr('+3V3',.5,Bk,a,(3.4,a[1]),(4.2,a[1]+.8),(4.2,26.8),(5,27.6),c,(8.5,29.2),(18.25,29.2),d); tr('+3V3',.5,Bk,(8.5,29.2),P('C4',1))
a=P('U1',1); b=P('JP1',2); tr('/MCU_5V',.8,F,a,(2,20.8),(3.2,22.0),(27.7,22.0),b)
# zones
def poly(z,pts):
    o=z.Outline(); o.NewOutline()
    for x,y in pts: o.Append(MM(x+OX),MM(y+OY))
def zone(net,l,pts,pr,name,cl=.25,sp=.6):
    z=pn.ZONE(bd); z.SetLayer(l); z.SetNet(nets[net]); poly(z,pts); z.SetAssignedPriority(pr); z.SetLocalClearance(MM(cl)); z.SetMinThickness(MM(.25)); z.SetZoneName(name)
    z.SetPadConnection(pn.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(MM(.35)); z.SetThermalReliefSpokeWidth(MM(sp)); bd.Add(z)
full=rect(0,0,W,H)
zone('GND',F,full,0,'GND_F'); zone('GND',Bk,full,0,'GND_B')
zone('+5V_BUS',F,[(29.5,21.7),(31.9,21.7),(31.9,13.2),(35,13.2),(35,16.6),(40.2,16.6),(40.2,19.4),(47.6,19.4),(47.6,28.8),(43.2,28.8),(43.2,24.3),(29.5,24.3)],2,'5V_F',sp=1.2)
def keep(name,pts,tracks,pads,foot):
    z=pn.ZONE(bd); z.SetIsRuleArea(True); z.SetLayerSet(pn.LSET.AllCuMask()); z.SetZoneName(name); poly(z,pts)
    z.SetDoNotAllowZoneFills(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowTracks(tracks); z.SetDoNotAllowPads(pads); z.SetDoNotAllowFootprints(foot); bd.Add(z)
KX,KY=27.4,16.6
keep('ANT_END_no_tracks',rect(0,0,18.9,8.4),True,False,False)
keep('ANT_ESCAPE_required_tracks_only',rect(0,8.4,18.9,KY),False,False,False)
keep('ANT_SIDE_no_copper_no_parts',rect(18.95,0,KX,KY),True,True,True)
# stitching: only where clear of every other net on both layers
def seg(p,a,b):
    L=(b[0]-a[0])**2+(b[1]-a[1])**2; t=0 if L==0 else max(0,min(1,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/L)); return math.dist(p,(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
xy=lambda v:(pn.ToMM(v.x)-OX,pn.ToMM(v.y)-OY)
five=[[ (29.5,21.7),(35,24.3)],[(31.9,13.2),(35,24.3)],[(34,16.6),(40.2,24.3)],[(40,19.4),(47.6,28.8)]]
def free(x,y):
    if x<1.2 or x>W-1.2 or y>H-1.2 or y<1.2 or (x<KX+.8 and y<KY+.6): return False
    for t in bd.GetTracks():
        if seg((x,y),xy(t.GetStart()),xy(t.GetEnd()))<.4+.35+pn.ToMM(t.GetWidth() if t.Type()==pn.PCB_TRACE_T else t.GetWidth(F))/2: return False
    for f in fps.values():
        for p in f.Pads():
            if math.dist((x,y),xy(p.GetPosition()))<pn.ToMM(p.GetSize().x)/2+1.0: return False
    return not any(a[0]-.7<x<b[0]+.7 and a[1]-.7<y<b[1]+.7 for a,b in five)
nv=0
for x in [KX+1.0]+[1.5+3.1*i for i in range(18)]:
    for y in [1.6,4.6,7.4,10.2,13,17.6,20.2,23.9,28.7,33.6]:
        if free(x,y): via('GND',x,y); nv+=1
print('stitching vias',nv)
# silk
T=lambda t,x,y,**k: txt(bd,t,x+OX,y+OY,**k)
for r,f in fps.items():
    t=f.Reference(); t.SetLayer(pn.F_SilkS); t.SetTextSize(V(.8,.8)); t.SetTextThickness(MM(.12)); t.SetTextAngleDegrees(0); f.Value().SetVisible(False)
R=lambda r,x,y:fps[r].Reference().SetPosition(B(x,y))
R('U1',9.6,13.4); R('J3',46.5,16.6); R('J2',16.1,31.2); R('J4',41.4,30.6); R('J1',42,27); R('JP1',34.0,22.6); R('C1',32,18.6); R('C2',47.6,21.5); R('C3',6.5,27.9); R('C4',6.5,30.8); R('R3',19.9,23.5); R('R4',21.9,26.9); R('R2',31.5,26.5)
fps['H1'].Reference().SetVisible(False); fps['H2'].Reference().SetVisible(False)
T('VOICE CHANGER',22.9,13.6-1.2,s=.8,a=90); T('REV 0.7 PRELIM',24.6,12.4,s=.8,a=90)
T('ANTENNA END',9.6,7.4); T('NO WIRES/METAL',9.6,10.9); T('USB END',9.6,20.2)
for i,x in enumerate(['5V','GND','3V3','4','3']): T(x,3.4,19.78-2.54*i,j=-1)
for i,x in enumerate(['5','6','7']): T(x,15.8,19.78-2.54*i,j=1)
for i,x in enumerate(['LRC','BCLK','DIN','GAIN','SD','GND','5V']): T(x,39.8,2.8+2.54*i,j=-1)
T('MAX98357A',48.6,2.8); T('PLUG-IN AMP',48.6,4.4); T('5V ONLY',48.6,6.0); T('SPK SIDE >',50,9.6); T('SPK- IS NOT GND',48.2,12.9)
for x,X in zip(['3V3','G','CK','WS','SD','LR'],[19.2,21.7,23.7,25.7,27.7,29.7]): T(x,X,34.2)
T('BTN',34.7,34.2); T('GND',37.6,34.2); T('MIC',15.9,32.6); T('3V3!',15.9,33.9)
T('OFF IF J1+USB',29.6,20.25); T('+5V',45,24.7); T('GND',49.8,24.7); T('2A',47.4,29.2); T('MAX',47.4,30.6)
B2=dict(l=pn.B_SilkS)
for i,x in enumerate(['TAKE JP1 OFF','IF J1 AND USB','ARE BOTH IN']): T(x,9.7,17.9+1.6*i,s=.8,**B2)
for i,x in enumerate(['FUSE AND POLARITY','PROTECTION ARE IN','THE J1 HARNESS']): T(x,47.2,9+1.6*i,**B2)
T('+5V',45,24.7,s=.9,**B2); T('GND',49.8,24.7,s=.9,**B2)
D=dict(l=pn.Dwgs_User)
def dl(l,*p): line(bd,l,[(x+OX,y+OY) for x,y in p],.15)
dl(pn.Dwgs_User,(0,44),(50,44)); dl(pn.Dwgs_User,(0,42.5),(0,45.5)); dl(pn.Dwgs_User,(50,42.5),(50,45.5))
T('50 mm: MEASURE THIS. Print at 100 %, not fit to page',25,47,s=1.2,**D)
T('Dashed box: 15 mm from the assumed antenna area. No wires, metal or speaker inside, above or below',28,-19,s=1,**D)
for a,b in (((-8,-16.5),(27.2,-16.5)),((27.2,-16.5),(27.2,17)),((-8,17),(27.2,17)),((-8,-16.5),(-8,17))):
    n=18
    for i in range(0,n,2): dl(pn.Dwgs_User,*[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in(i,i+1)])
bd.BuildConnectivity(); pn.ZONE_FILLER(bd).Fill(bd.Zones())
pn.SaveBoard(HW+'voice-changer.kicad_pcb',bd,True)
