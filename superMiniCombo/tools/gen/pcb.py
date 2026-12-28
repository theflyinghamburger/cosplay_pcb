import pcbnew,sys,xml.etree.ElementTree as ET,re
from pcbnew import VECTOR2I,FromMM as mm,F_Cu,B_Cu
S='/tmp/claude-1000/s/791823787099/scratchpad/'; HW=S+'p/hardware/'
LB=S+'kicad/AppDir/share/kicad/footprints/'
W,H=88,65; OX,OY=50,50
V=lambda x,y:VECTOR2I(mm(OX+x),mm(OY+y))
CX=10.5
PL={'U1':(CX,1.9,0),'U3':(61.6,9.2,0),'U2':(47.2,12.4,0),
'J4':(83,8.55,90),'J5':(83,19.85,90),'J2':(83,36.25,90),'J3':(83,52.6,90),'J1':(65.8,60,0),'J6':(38.1,61,0),'J10':(22.5,61,0),'J7':(59.7,46.9,270),
'J8':(39.1,3.1,90),'J9':(39.1,8.1,90),'JP1':(30,27.3,180),
'F1':(71.5,34.5,180),'Q1':(67,52.6,0),'D1':(45.6,54.6,0),'D2':(73.05,10.9,90),'D3':(73.05,22.3,90),
'C1':(46.3,34.5,180),'C2':(47.3,40.4,180),'C3':(25.5,24,180),'C4':(5.9,19.6,0),'C5':(54.5,9.2,180),'C6':(73.05,29.85,90),'C7':(67,47.2,0),
'C8':(36.9,34.5,180),'C9':(42.9,25,180),'C10':(58.2,23.5,270),'C11':(64.2,3.95,0),'C12':(44.46,50.4,0),'C13':(40,46.9,180),'C14':(22.5,55.8,0),'C15':(28.8,12.5,0),
'R1':(46,58.4,0),'R2':(46,61.5,0),'R3':(6.7,16.1,0),'R4':(58.2,10,270),'R5':(66,41,0),'R6':(66,44.05,0),'R7':(6.7,9.7,0),'R8':(6.7,12.9,0),
'R9':(16.6,24.6,270),'R10':(13.4,24.6,270),'R11':(10.2,24.6,270),'R12':(37.6,55.8,180),'R13':(36.9,11.5,0),'R14':(36.9,14.6,0),'R15':(36.9,17.7,0),
'TP1':(23,44,0),'TP2':(27,44,0),'TP3':(31,44,0),
'H1':(4,61,0),'H2':(84.2,61.2,0),'H3':(33.5,4,0),'H4':(57,4,0)}
net=ET.parse(S+'net.xml').getroot()
def build(route):
    path=S+'route/cosplay-controller-c3.kicad_pcb' if route else HW+'cosplay-controller-c3.kicad_pcb'
    b=pcbnew.CreateEmptyBoard(); ds=b.GetDesignSettings()
    nets={}
    for n in net.iter('net'):
        nn=n.get('name'); nn=nn.replace('/','{slash}') if nn.startswith('unconn') else nn; ni=pcbnew.NETINFO_ITEM(b,nn); b.Add(ni)
        for x in n.iter('node'): nets[(x.get('ref'),x.get('pin'))]=ni
    fps={}
    for c in net.iter('comp'):
        r=c.get('ref'); l,n=c.find('footprint').text.split(':')
        f=pcbnew.FootprintLoad((HW+'footprints/' if l=='cosplay' else LB)+l+'.pretty',n); f.SetFPID(pcbnew.LIB_ID(l,n))
        f.SetReference(r); f.SetValue(c.find('value').text)
        sp=c.find('sheetpath'); f.SetPath(pcbnew.KIID_PATH(sp.get('tstamps')+c.find('tstamps').text.split()[0])); f.SetSheetname(sp.get('names'))
        for q in c.findall('property'):
            if q.get('name')=='Sheetfile': f.SetSheetfile(q.get('value'))
            if q.get('name')=='dnp': f.SetDNP(True)
            if q.get('name')=='exclude_from_bom': f.SetExcludedFromBOM(True)
        d=c.find('datasheet')
        for fd in c.iter('field'):
            if fd.get('name') not in('Footprint','Datasheet','Description') and fd.text:
                f.SetField(fd.get('name'),fd.text)
        for nm,tag in(('Datasheet','datasheet'),('Description','description')):
            e=c.find(tag); 
            if e is not None and e.text and e.text!='~': f.SetField(nm,e.text)
        for fd in f.GetFields():
            if fd.GetName() not in('Reference',): fd.SetVisible(False)
        b.Add(f); x,y,a=PL[r]; f.SetPosition(V(x,y)); f.SetOrientationDegrees(a); fps[r]=f
        for p in f.Pads():
            k=nets.get((r,p.GetNumber()))
            if r[0] in 'UR' or r[0]=='C' or r in('J6','J7','J8','J9','J10','JP1'): p.SetLocalThermalSpokeWidthOverride(mm(.5))
            if k and not(route and k.GetNetname()=='GND'): p.SetNet(k)
    def line(pts,layer,w,n):
        for a,c in zip(pts,pts[1:]):
            t=pcbnew.PCB_TRACK(b); t.SetStart(V(*a)); t.SetEnd(V(*c)); t.SetWidth(mm(w)); t.SetLayer(layer); t.SetNet(b.FindNet(n)); t.SetLocked(True); b.Add(t)
    F,B=F_Cu,B_Cu
    # --- input
    line([(65.8,60),(62.6,56.8),(62.6,37.5),(65.6,34.5),(66.9,34.5),(71.5,34.5)],F,2.5,'5V_IN')
    line([(70.88,60),(70.88,56),(69.54,54.66),(69.54,52.6)],F,2.0,'GND_IN')
    # --- 5 V trunk
    line([(55.6,34.5),(51,34.5),(46.3,34.5)],F,3.2,'+5V_BUS')
    line([(55.6,34.5),(55.6,35.6),(57.6,37.6),(76.8,37.6),(78.15,36.25),(83,36.25)],B,3,'+5V_BUS')
    line([(78.8,36.25),(78.8,8.55),(83,8.55)],B,3,'+5V_BUS'); line([(78.8,19.85),(83,19.85)],B,3,'+5V_BUS'); line([(78.8,36.25),(78.8,52.6),(83,52.6)],B,3,'+5V_BUS')
    line([(46.3,34.5),(47.3,35.5),(47.3,40.4)],F,2,'+5V_BUS'); line([(47.3,40.4),(44.46,43.24),(44.46,46.9)],F,2,'+5V_BUS'); line([(44.46,46.9),(40,46.9)],F,2,'+5V_BUS')
    line([(44.46,46.9),(44.46,50.4),(45.6,51.54),(45.6,54.6)],F,1.6,'+5V_BUS')
    line([(69.22,29.52),(78.8,29.52)],B,1.5,'+5V_BUS'); line([(73.05,10.9),(78.8,10.9)],B,1.5,'+5V_BUS'); line([(73.05,22.3),(78.8,22.3)],B,1.5,'+5V_BUS')
    # --- module 5 V
    line([(30,24.76),(26.26,24.76),(25.5,24),(23.5,22),(5.2,22),(2.88,19.68)],F,1.2,'5V_MCU'); line([(5.9,19.6),(5.9,22)],F,1,'5V_MCU')
    # --- switched outputs and paralleled inputs
    line([(69.22,16.82),(69.22,9.2),(73.05,5.37),(73.05,3.28),(73.24,3.47),(83,3.47)],F,1.5,'SW1_N')
    line([(69.22,26.98),(69.22,19.36),(73.05,15.53),(73.05,14.68),(73.14,14.77),(83,14.77)],F,1.4,'SW2_N')
    line([(61.6,9.2),(61.6,16.82)],F,.4,'OUT1_CTL'); line([(61.6,19.36),(61.6,26.98)],F,.4,'OUT2_CTL')
    # outline with 2 mm corner radius
    import math
    def shp(t): s=pcbnew.PCB_SHAPE(b,t); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(.1)); b.Add(s); return s
    r=2; q=1; nx0,nx1,nd=CX-5.6,CX+5.6,6.3
    ang=math.sqrt(.5)
    P_=[('l',(r,0),(nx0-q,0)),('a',(nx0-q,0),(nx0-q+q*ang,q-q*ang),(nx0,q)),('l',(nx0,q),(nx0,nd-q)),('a',(nx0,nd-q),(nx0+q-q*ang,nd-q+q*ang),(nx0+q,nd)),('l',(nx0+q,nd),(nx1-q,nd)),('a',(nx1-q,nd),(nx1-q+q*ang,nd-q+q*ang),(nx1,nd-q)),('l',(nx1,nd-q),(nx1,q)),('a',(nx1,q),(nx1+q-q*ang,q-q*ang),(nx1+q,0)),
    ('l',(nx1+q,0),(W-r,0)),('l',(W,r),(W,H-r)),('l',(W-r,H),(r,H)),('l',(0,H-r),(0,r))]
    k=r*(1-ang)
    P_+=[('a',(0,r),(k,k),(r,0)),('a',(W-r,0),(W-k,k),(W,r)),('a',(W,H-r),(W-k,H-k),(W-r,H)),('a',(r,H),(k,H-k),(0,H-r))]
    for q_ in P_:
        if q_[0]=='l': s=shp(pcbnew.SHAPE_T_SEGMENT); s.SetStart(V(*q_[1])); s.SetEnd(V(*q_[2]))
        else: s=shp(pcbnew.SHAPE_T_ARC); s.SetArcGeometry(V(*q_[1]),V(*q_[2]),V(*q_[3]))
    def zone(rect,layers,n=None,keep=None,name=''):
        z=pcbnew.ZONE(b); ls=pcbnew.LSET(); [ls.AddLayer(l) for l in layers]; z.SetLayerSet(ls); o=z.Outline(); o.NewOutline(); x0,y0,x1,y1=rect
        for p in((x0,y0),(x1,y0),(x1,y1),(x0,y1)): o.Append(V(*p))
        z.SetZoneName(name)
        if keep:
            z.SetIsRuleArea(True); z.SetDoNotAllowZoneFills(True); z.SetDoNotAllowTracks(keep=='all'); z.SetDoNotAllowVias(keep=='all'); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        else:
            z.SetNet(b.FindNet(n)); z.SetLocalClearance(mm(.3)); z.SetMinThickness(mm(.3)); z.SetThermalReliefGap(mm(.35)); z.SetThermalReliefSpokeWidth(mm(1)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        b.Add(z)
    zone((CX-6.4,-6,CX+6.4,7.6),(F,B),keep='all',name='ANTENNA_NO_COPPER'); zone((0,-6,24,7.6),(F,B),keep='pour',name='ANTENNA_NO_POUR')
    if route:
        for q in((-1,-1,W+1,.9),(-1,H-.9,W+1,H+1),(-1,-1,.9,H+1),(W-.9,-1,W+1,H+1)): zone(q,(F,B),keep='all',name='EDGE')
    if not route:
        for l in(F,B): zone((.5,.5,W-.5,H-.5),(l,),'GND',name='GND_'+('TOP' if l==F else 'BOT'))
    return b,fps,path
if __name__=='__main__':
    import os,shutil
    os.makedirs(S+'route',exist_ok=True); b,_,p=build(True); pcbnew.SaveBoard(p,b); shutil.copy(HW+'cosplay-controller-c3.kicad_pro',S+'route/')
    b=pcbnew.LoadBoard(p); print('dsn',pcbnew.ExportSpecctraDSN(b,S+'route/b.dsn'))
