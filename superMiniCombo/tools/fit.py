# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0"]
# ///
import sys; S='/tmp/claude-1000/s/791823787099/scratchpad/'; sys.path.insert(0,S+'p/mechanical/enclosure-generator')
from enclosure import *
tray,lid=make_tray(),make_lid()
b=import_step(S+'board.step'); bb=b.bounding_box(); print('board step bbox',[round(v,1) for v in(bb.min.X,bb.max.X,bb.min.Y,bb.max.Y,bb.min.Z,bb.max.Z)])
sol=b.solids(); print('solids',len(sol))
z=lambda s:s.bounding_box()
pcb=max(sol,key=lambda s:z(s).size.X*z(s).size.Y); off=ZB-z(pcb).max.Z; dx=-z(pcb).min.X; dy=-z(pcb).max.Y; print('pcb',[round(v,2) for v in(z(pcb).size.X,z(pcb).size.Y,z(pcb).size.Z)])
top=max(z(s).max.Z for s in sol)+off; print('tallest modelled part above board',round(top-ZB,1),'| board top to lid',HEADROOM)
extra={'SuperMini, antenna end':box(1.5,19.5,-21.0,1.6,ZB+11,ZB+15.5),'USB plug and cable':box(4,17,-75,-21.5,USB_Z-6,USB_Z+6),'Amp module + terminal':box(43.2,61.0,-64.7,-45.6,ZB+11,ZB+22),
 'Q1 TO-220':box(64.3,74.8,-54.1,-49.2,ZB,ZB+20),'J1 wires':box(64.3,72.4,-75,-60,ZB+2,ZB+8),'speaker wires':box(46,58,-75,-62,ZB+13,ZB+20),
 'JST plugs':box(20.5,42,-64.4,-58.8,ZB,ZB+12),'JST cables':box(22,41,-75,-60,ZB+13,ZB+22),'fuse':box(50,73.5,-37.5,-31.5,ZB,ZB+12),
 'load/LED wires':Compound([box(83,100,y-1.8,y+1.8,ZB+2,ZB+8) for y in(-8.55,-3.47,-19.85,-14.77,-36.25,-31.17,-26.09,-52.6,-47.52,-42.44)])}
def vol(a,c):
    q=a&c
    return 0 if q is None else sum(s.volume for s in (q.solids() if hasattr(q,'solids') else q))
bad=0
for n,e in extra.items():
    for m,c in(('tray',tray),('lid',lid)):
        v=vol(c,e)
        if v>.01: print('COLLISION',n,m,round(v,2)); bad+=1
for s in sol:
    s=Pos(dx,dy,off)*s; q=z(s)
    near=q.min.X<X0+.2 or q.max.X>X1-.2 or q.min.Y<Y0+.2 or q.max.Y>Y1-.2 or q.min.Z<FLOOR+STANDOFF+.05 or q.max.Z>RIM-2.5
    if near:
        for m,c in(('tray',tray),('lid',lid)):
            v=vol(c,s)
            if v>.01: print('COLLISION board solid',m,round(v,2),[round(x,1) for x in(q.min.X,q.max.X,q.min.Y,q.max.Y,q.min.Z,q.max.Z)]); bad+=1
c=Pos(USB_X,Y0-WALL-1.6,USB_Z)*Rot(-90,0,0)*make_usb_cover(); q=c.bounding_box(); print('usb cover y',round(q.min.Y,2),round(q.max.Y,2),'overlap tray/lid',round(vol(tray,c),2),round(vol(lid,c),2))
print('clip hold: overlap when lid is lifted 1 mm',round(vol(tray,Pos(0,0,1)*lid),2),'| bent-in clip vs parts',[round(vol(e,Pos(-s_*.6,0,0)*lid),2) for s_ in(1,-1) for e in extra.values()].count(0),'of',2*len(extra),'clear')
for sd,y in CLIPS:
    x=X1 if sd>0 else X0; reg=box(x-4,x+4,y-CLIP_W/2,y+CLIP_W/2,RIM-CLIP_L-1,RIM-3); c=lid&reg; q=z(c); hx=q.max.X if sd>0 else q.min.X
    print('clip',(sd,y),'hooks',round(abs(hx-x),2),'mm into wall | seated overlap',round(vol(tray,c),3),'| lifted 1 mm',round(vol(tray,Pos(0,0,1)*c),2),'| bent in by GRIP, lifted 1 mm',round(vol(tray,Pos(-sd*(GRIP+.01),0,1)*c),3))
print('collisions',bad,'| tray-lid overlap',round(vol(tray,lid),3))
