import sys; S='/tmp/claude-1000/s/791823787099/scratchpad/'; sys.path[:0]=[S,S+'p/mechanical/enclosure-generator']
from rend import *; import enclosure as e, trimesh, numpy as np
from build123d import *
M=S+'p/mechanical/'
s=import_step(S+'board.step'); ex=e.box(1.5,19.5,-21,1.6,e.ZB+11,e.ZB+15.5)+e.box(43.2,61,-64.7,-45.6,e.ZB+11,e.ZB+13)+e.box(47,58,-64.7,-57,e.ZB+13,e.ZB+21)
export_stl(Pos(-50,50,e.ZB-1.51)*s,S+'b1.stl',tolerance=.1,angular_tolerance=.5); export_stl(ex,S+'b2.stl')
t,l,bd,m=[trimesh.load(x) for x in(M+'tray.stl',M+'lid.stl',S+'b1.stl',S+'b2.stl')]
for n,q in(('tray',t),('lid',l)): print(n,'watertight',q.is_watertight,'bodies',q.body_count)
la=l.copy(); la.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0])); la.apply_translation([0,-la.bounds[0][1]+(e.Y0-e.WALL),0]); la.apply_translation([0,0,e.RIM+e.LID-la.bounds[1][2]]); up=la.copy(); up.apply_translation([0,0,34])
B,G,D,O=(90,130,190),(70,150,90),(235,150,60),(150,90,170)
a=render([(t,B),(bd,G),(m,O),(up,D)],-60,32); c=render([(t,B),(la,D)],-62,38); d=render([(l,D)],-60,35)
from PIL import Image
w=Image.new('RGB',(a.width+c.width+d.width,a.height),'white'); x=0
for q in(a,c,d): w.paste(q,(x,0)); x+=q.width
w.save(M+'preview.png')
for n in('amp-support','usb-cover'): q=trimesh.load(M+n+'.stl'); print(n,q.is_watertight,q.body_count)
