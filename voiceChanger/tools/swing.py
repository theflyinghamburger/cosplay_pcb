# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.15.0"]
# ///
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/home/czar/code/misc/cosplay_pcb/voiceChanger/enclosure')
from enclosure import *
a=float(sys.argv[1]); base,lid=make_base(),make_lid(); mt=ZB+MODULE_TOP
term=box(47.7,54.9,-13.92,-6.92,mt,mt+8.8); amp=box(35.86,54.91,-19.3,-1.5,mt-1.6,mt)
def ov(p,q):
    i=p&q; return 0 if i is None else sum(s.volume for s in i.solids())
best=None
for dy in (0,-.3,-.6,-.9,-1.2,-1.6):
  for dz in (0,.4,.8,1.2,1.7,2.3):
    L=Pos(0,Y1+dy,RIM-5.5+dz)*Rot(-a,0,0)*Pos(0,-Y1,-(RIM-5.5))*lid
    v=(ov(L,base),ov(L,term),ov(L,amp)); 
    if best is None or sum(v)<sum(best[0]): best=(v,dy,dz)
  if sum(best[0])<.01: break
print(f'{a:5.1f} deg: least clash base/terminal/amp mm3',[round(x,2) for x in best[0]],'shift',best[1:])
