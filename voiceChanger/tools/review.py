import pcbnew as pn,math
b=pn.LoadBoard('/home/czar/code/misc/cosplay_pcb/voiceChanger/hardware/voice-changer.kicad_pcb'); m=pn.ToMM; X=lambda v:(round(m(v.x)-100,2),round(m(v.y)-80,2))
for r in('U1','J3','J2','J4','J1','JP1','C1','C2'):
    f=b.FindFootprintByReference(r); print(r,[(p.GetNumber(),X(p.GetPosition()),p.GetNetname()) for p in f.Pads()])
L={}
for t in b.GetTracks():
    if t.Type()==pn.PCB_TRACE_T: k=(t.GetNetname(),t.GetLayerName(),m(t.GetWidth())); L[k]=L.get(k,0)+m(t.GetLength())
for k,v in sorted(L.items()): print(k,round(v,1),'mm')
ant=(7,-1.5,12.2,2); d=lambda p:math.hypot(max(ant[0]-p[0],0,p[0]-ant[2]),max(ant[1]-p[1],0,p[1]-ant[3]))
print('copper pads <15mm of antenna:',sorted((round(d(X(p.GetPosition())),1),p.GetParentFootprint().GetReference()+'.'+p.GetNumber()) for p in b.GetPads() if d(X(p.GetPosition()))<16))
for t in b.GetTracks():
    q=min(d(X(t.GetStart())),d(X(t.GetEnd())))
    if q<15: print('track',t.GetNetname(),t.GetLayerName(),X(t.GetStart()),X(t.GetEnd()),round(q,1))
for z in b.Zones():
    if not z.GetIsRuleArea():
        l=z.GetFirstLayer(); ps=z.GetFilledPolysList(l); print(z.GetZoneName(),'islands',ps.OutlineCount(),[round(ps.Outline(i).Area()/1e12,1) for i in range(ps.OutlineCount())],'min ant dist',round(min(d(X(ps.Outline(i).CPoint(j))) for i in range(ps.OutlineCount()) for j in range(ps.Outline(i).PointCount())),1))
z=[z for z in b.Zones() if z.GetZoneName()=='5V_F'][0]; ps=z.GetFilledPolysList(pn.F_Cu)
def width(ax,c):  # filled copper width along a cut line, mm
    n=0
    for i in range(0,3600):
        v=i*.02; p=pn.VECTOR2I(pn.FromMM(100+(c if ax=='x' else v)),pn.FromMM(80+(v if ax=='x' else c))); n+=ps.Contains(p)
    return round(n*.02,2)
print('5V copper width: cuts at y',{y:width('y',y) for y in(17,19,20,21.5,24,25,26)},'x',{x:width('x',x) for x in(32,34,36,38,42,44,45.4,46)})
