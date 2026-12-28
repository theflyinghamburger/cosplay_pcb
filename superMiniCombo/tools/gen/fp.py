D='/tmp/claude-1000/s/791823787099/scratchpad/p/hardware/footprints/cosplay.pretty/'
def e(s,t=.12,j=''): return f'(effects (font (size {s} {s}) (thickness {t})){j})'
def ln(a,b,l,w): return f'(fp_line (start {a[0]:.3f} {a[1]:.3f}) (end {b[0]:.3f} {b[1]:.3f}) (stroke (width {w}) (type solid)) (layer "{l}"))\n'
def box(x0,y0,x1,y1,l,w):
    p=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]; return ''.join(ln(a,b,l,w) for a,b in zip(p,p[1:]))
def head(n,d,rx,ry): return f'(footprint "{n}" (version 20260206) (generator "pcbnew") (generator_version "10.0") (layer "F.Cu")\n(descr "{d}")\n(attr through_hole)\n(property "Reference" "REF**" (at {rx} {ry} 0) (layer "F.SilkS") {e(.8)})\n(property "Value" "{n}" (at {rx} {ry+1.5} 0) (layer "F.Fab") {e(.8)})\n'
def pad(n,x,y): return f'(pad "{n}" thru_hole {"rect" if n==1 else "circle"} (at {x} {y}) (size 1.7 1.7) (drill 1) (layers "*.Cu" "*.Mask"))\n'
# origin: midway between the rows, level with pads 8 (GPIO0) and 16 (GPIO21). Antenna -y, USB +y
o=head('ESP32-C3_SuperMini_Socket','ESP32-C3 SuperMini on two 1x8 2.54 mm sockets, rows 15.24 mm apart, component side up. Antenna end at -Y, USB-C at +Y. Module body about 22.5 x 18 mm; published drawings put the antenna edge 2.4 to 3.5 mm past pads 8/16. MEASURE THE REAL MODULE.',0,6.5)
o+=box(-9,-3.5,9,20.1,'F.Fab',.1)+box(-4.5,14,4.5,21.6,'F.Fab',.1)+ln((-9,-2.4),(9,-2.4),'F.Fab',.05)
for x in(-7.62,7.62): o+=box(x-1.8,-1.8,x+1.8,19.6,'F.CrtYd',.05)
o+=ln((-9,20.1),(-4.7,20.1),'F.SilkS',.12)+ln((4.7,20.1),(9,20.1),'F.SilkS',.12)
o+=f'(fp_text user "ANTENNA" (at 0 -1.6 0) (layer "F.Fab") {e(.8)})\n(fp_text user "USB-C" (at 0 18 0) (layer "F.Fab") {e(.8)})\n'
for i in range(8): o+=pad(i+1,-7.62,round(17.78-2.54*i,2))+pad(i+9,7.62,round(17.78-2.54*i,2))
open(D+'ESP32-C3_SuperMini_Socket.kicad_mod','w').write(o+')\n')
o=head('MAX98357A_Breakout_Socket','MAX98357A mono breakout (Adafruit 3006 pattern, 17.8 x 19.05 mm) on a 1x7 2.54 mm socket, component side up. Speaker terminal at +X. Clones differ: compare pin order and size before ordering.',9,3)
o+=box(-1.27,-1.27,17.78,16.51,'F.Fab',.1)+box(11,4,17.78,11.3,'F.Fab',.1)+box(-1.8,-1.8,1.8,17.04,'F.CrtYd',.05)
o+=ln((1.8,-1.27),(17.78,-1.27),'F.SilkS',.12)+ln((1.8,16.51),(17.78,16.51),'F.SilkS',.12)
for i in range(7): o+=pad(i+1,0,round(2.54*i,2))
open(D+'MAX98357A_Breakout_Socket.kicad_mod','w').write(o+')\n')
