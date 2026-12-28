import sys; S='/tmp/claude-1000/s/791823787099/scratchpad/'; sys.path.insert(0,S+'gen')
import pcbnew,pcb as g
from pcbnew import FromMM as mm,F_SilkS,B_SilkS,VECTOR2I
r=pcbnew.LoadBoard(S+'route/cosplay-controller-c3.kicad_pcb'); assert pcbnew.ImportSpecctraSES(r,S+'route/b.ses')
b,fps,path=g.build(False); V=g.V
pre=list(b.GetTracks()); n=0
def onpre(t): return any(q.GetLayer()==t.GetLayer() and q.GetNetname()==t.GetNetname() and q.HitTest(t.GetStart()) and q.HitTest(t.GetEnd()) for q in pre)
for t in r.GetTracks():
    via=t.Type()==pcbnew.PCB_VIA_T
    if not via and (t.IsLocked() or onpre(t)): continue
    if via: q=pcbnew.PCB_VIA(b); q.SetPosition(t.GetPosition()); q.SetWidth(mm(.8)); q.SetDrill(mm(.4)); print('via',t.GetNetname())
    else: q=pcbnew.PCB_TRACK(b); q.SetStart(t.GetStart()); q.SetEnd(t.GetEnd()); q.SetWidth(t.GetWidth()); q.SetLayer(t.GetLayer())
    q.SetNet(b.FindNet(t.GetNetname())); b.Add(q); n+=1
print('router items',n)
for t in b.GetTracks(): t.SetLocked(False)
def txt(s,x,y,size=.9,ang=0,layer=F_SilkS,just=0,ko=False,th=None):
    t=pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(V(x,y)); t.SetTextSize(VECTOR2I(mm(size),mm(size))); t.SetTextThickness(mm(th or max(.12,size*.15))); t.SetTextAngleDegrees(ang); t.SetLayer(layer)
    if layer==B_SilkS: t.SetMirrored(True)
    if ko: t.SetIsKnockout(True)
    t.SetHorizJustify({0:pcbnew.GR_TEXT_H_ALIGN_CENTER,-1:pcbnew.GR_TEXT_H_ALIGN_LEFT,1:pcbnew.GR_TEXT_H_ALIGN_RIGHT}[just]); b.Add(t)
def seg(pts,w,layer=F_SilkS):
    for a,c in zip(pts,pts[1:]):
        s=pcbnew.PCB_SHAPE(b,pcbnew.SHAPE_T_SEGMENT); s.SetLayer(layer); s.SetWidth(mm(w)); s.SetStart(V(*a)); s.SetEnd(V(*c)); b.Add(s)
REF={}
exec(open(S+'gen/silk.py').read())
for k,f in fps.items():
    R=f.Reference(); R.SetTextSize(VECTOR2I(mm(.8),mm(.8))); R.SetTextThickness(mm(.12))
    if k in REF:
        if REF[k] is None: R.SetVisible(False)
        else: x,y,a=REF[k]; R.SetPosition(V(x,y)); R.SetTextAngleDegrees(a)
    if k[0]=='H': R.SetVisible(False)
for r_,p_ in FULL:
    for q in fps[r_].Pads():
        if q.GetNumber()==p_: q.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
# ground stitching: a via wherever 0.8/0.4 fits clear of everything else
import math
def stitch():
    gnd=b.FindNet('GND'); pads=[p for f in fps.values() for p in f.Pads()]; items=list(b.GetTracks()); c=0; placed=[]
    ko=[(0,-6,24,8.2)]
    y=1.6
    pts=[(x*1.0+.6,yy*1.0+.6) for x in range(1,87) for yy in range(1,64)]
    for x,y in pts:
        if any(a-.5<x<c_+.5 and d-.5<y<e_+.5 for a,d,c_,e_ in ko): continue
        if any(math.hypot(x-u,y-v)<6 for u,v in placed): continue
        P=V(x,y); m=pcbnew.SHAPE_CIRCLE(P,mm(.4))
        if any(p.GetEffectiveShape(pcbnew.F_Cu).Collide(m,mm(.45)) for p in pads if abs(p.GetPosition().x-P.x)<mm(5) and abs(p.GetPosition().y-P.y)<mm(5)): continue
        if any(q.GetEffectiveShape().Collide(m,mm(.32)) for q in items): continue
        v=pcbnew.PCB_VIA(b); v.SetPosition(P); v.SetWidth(mm(.8)); v.SetDrill(mm(.4)); v.SetNet(gnd); b.Add(v); placed.append((x,y))
    print('stitch vias',len(placed))
stitch()
tb=b.GetTitleBlock(); tb.SetTitle('Compact cosplay controller, ESP32-C3 SuperMini'); tb.SetRevision('0.4 PRELIMINARY'); tb.SetDate('2026-12-25')
b.BuildConnectivity(); pro=g.HW+'cosplay-controller-c3.kicad_pro'; keep=open(pro).read()
pcbnew.SaveBoard(path,b); open(pro,'w').write(keep)
