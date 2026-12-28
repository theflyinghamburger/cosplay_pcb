# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0","pyvista"]
# ///
import sys,os,tempfile; sys.dont_write_bytecode=True; sys.path.insert(0,'/home/czar/code/misc/cosplay_pcb/voiceChanger/enclosure')
from mic_holder import *
b,c=make_base(),make_cap()
pcb=cyl(0,0,SEAT,SEAT+MODULE_T,MODULE_D)-cyl(0,0,0,20,1.2)
can=box(-2.4,2.4,-1.9,1.9,SEAT-1.1,SEAT)
wires=sum((cyl(x,y,SEAT-2.6,SEAT,1.8) for x in(-2.54,0,2.54) for y in(-3.81,3.81)),start=box(3,14,-2.6,2.6,FLOOR+.1,FLOOR+2.6))
foam=cyl(0,0,SEAT+MODULE_T,TOP,MODULE_D)
cable=Pos((CUP/2+1+TAIL+8)/2,0,FLOOR+CABLE_D/2)*Rot(0,90,0)*Cylinder(CABLE_D/2,TAIL+8-CUP/2-1)
scr=sum((cyl(0,y,TOP+CAP-1.4-7.9,TOP+CAP-1.4,1.5)+cyl(0,y,TOP+CAP-1.4,TOP+CAP-.1,3.8) for y in(-EAR_Y,EAR_Y)),start=cyl(0,EAR_Y,TOP+1,TOP+1.2,1))
P=dict(pcb=(pcb,'#6a3fa0'),can=(can,'#c9c9c9'),wires=(wires,'#cc3333'),foam=(foam,'#444444'),cable=(cable,'#333333'),screws=(scr,'#aaaaaa'))
n=0
for a,(s,_) in P.items():
    for m,q in(('base',b),('cap',c)):
        i=s&q; v=0 if i is None else sum(z.volume for z in i.solids())
        if v>.02: n+=1; print('CLASH',a,m,round(v,2))
v=(b&c); print('base/cap overlap',0 if v is None else sum(z.volume for z in v.solids()),'clashes',n,'height',TOP+CAP,'grille open mm2',round(19*3.1416*.85**2,1))
import pyvista as pv; pv.OFF_SCREEN=True; pl=pv.Plotter(off_screen=True,window_size=(1400,650),shape=(1,2)); d=tempfile.mkdtemp()
def add(s,col,dz=0):
    f=d+'/x.stl'; export_stl(s,f,tolerance=.03); m=pv.read(f); m.translate((0,0,dz),inplace=True); pl.add_mesh(m,color=col)
pl.background_color='white'
pl.subplot(0,0); add(b,'#4a6fa5'); add(c,'#e8923a',22); add(foam,'#555555',14); add(pcb,'#6a3fa0',7); add(can,'#c9c9c9',7); add(cable,'#333333'); pl.camera_position=[(55,-75,70),(5,0,14),(0,0,1)]
h=box(-60,60,0,60,-5,60); pl.subplot(0,1)
for s,col in((b,'#4a6fa5'),(c,'#e8923a'),*P.values()):
    r=s&h
    if r is not None: add(r,col)
pl.camera_position=[(4,-75,12),(6,0,5),(0,0,1)]; pl.screenshot(sys.argv[1])
