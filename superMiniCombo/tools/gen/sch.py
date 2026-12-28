import sys; sys.path.insert(0,'/tmp/claude-1000/s/791823787099/scratchpad/gen')
from lib import *
T='TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-%d-5.08_1x%02d_P5.08mm_Horizontal'
RF='Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal'; CF='Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P5.00mm'
C8='Capacitor_THT:CP_Radial_D8.0mm_P3.50mm'; C6='Capacitor_THT:CP_Radial_D6.3mm_P2.50mm'
DF='Diode_THT:D_DO-41_SOD81_P7.62mm_Horizontal'; PH='Connector_PinHeader_2.54mm:PinHeader_1x%02d_P2.54mm_Vertical'
JST='Connector_JST:JST_PH_B%dB-PH-K_1x%02d_P2.00mm_Vertical'; JDS='https://www.jst-mfg.com/product/pdf/eng/ePH.pdf'
H=dict(ro=(0,-1),vo=(0,1))
s=Sheet('Compact cosplay controller, ESP32-C3 SuperMini','cosplay-controller-c3.kicad_sch',1,'A3')
def res(ref,val,x,y,**k): s.sym('Device:R',ref,val,x,y,fp=RF,**k)
def cap(ref,val,x,y,**k): s.sym('Device:C',ref,val,x,y,fp=CF,ro=(1.2,-.4),vo=(1.2,.6),**k)
def ecap(ref,val,x,y,fp=C8,**k): s.sym('Device:C_Polarized',ref,val,x,y,fp=fp,ro=(1.2,-.4),vo=(1.2,.6),**k)
def bus(y,*xs):
    for a,b in zip(xs,xs[1:]): s.wire((a,y),(b,y))
def conn(ref,val,x,y,n,fp,nets,lib='Connector_Generic:Conn_01x%02d',l=1,gl=3,**k):
    s.sym(lib%n,ref,val,x,y,fp=fp,ro=(1.2,-.3),vo=(1.2,.7),**k)
    for i,net in enumerate(nets):
        if net is None: s.nc(ref,i+1)
        elif net in('GND','+3V3'): s.stub(ref,i+1,net,3 if net=='+3V3' else (8 if i+1<len(nets) else 2))
        else: s.stub(ref,i+1,net,l)
hd=lambda t,x,y: s.text(t,x,y,2,True)
# ---------------- 1 power
hd('1  5 V INPUT AND PROTECTION',5,6)
s.text('Regulated 5 V only, 2 A total for the whole board. No USB-PD or QC voltages.',5,8.2)
y=15; s.sym('Connector:Screw_Terminal_01x02','J1','5V IN',9,y,mir='y',fp=T%(2,2),ro=(0,-2.2),vo=(0,-1.4))
a=s.p('J1',1); b=s.p('J1',2); s.wire(a,(13,y)); s.lab('5V_IN',13,y); s.wire(b,(13,b[1])); s.lab('GND_IN',13,b[1])
s.lab('5V_IN',22,y,'l'); s.sym('Device:Fuse','F1','T2.5A 5x20',25.5,y,90,fp='Fuse:Fuseholder_Littelfuse_100_series_5x20mm',fields={'Note':'5x20 mm glass fuse, 2.5 A time-lag, in PCB clips'},**H)
bus(y,22,24); bus(y,27,33,38,45,51); s.lab('+5V_BUS',51,y); s.j((33,y),(38,y),(45,y)); s.flag(33,y)
s.sym('Device:D_Zener','D1','P6KE6.8A',38,y+1.5,270,fp='Diode_THT:D_DO-15_P10.16mm_Horizontal',ro=(1,-.4),vo=(1,.6),fields={'Note':'Unidirectional TVS, 5.8 V standoff'})
s.gnd(38,y+3); ecap('C1','470u 16V',45,y+1.5); s.gnd(45,y+3); s.wire((51,y),(51,y)); s.wire((51,y),(51,y)); 
cap('C2','100n 50V',58,y+1.5); s.stub('C2',1,'+5V_BUS',.5); s.stub('C2',2,'GND',.5)
# Q1 low side
s.sym('Transistor_FET:IRLZ44N','Q1','IRLZ44N',26,27,fp='Package_TO_SOT_THT:TO-220-3_Vertical',ro=(2.5,-.5),vo=(2.5,.5),fields={'Note':'Reverse-polarity protection in the ground return: drain to J1, source to board GND'})
s.stub('Q1',2,'GND_IN'); q=s.pos[('Q1','3')]; s.wire(q[:2],(q[0],q[1]+3)); s.gnd(q[0],q[1]+3)
g=s.p('Q1',1); res('R1','1k',14,g[1],rot=90,**H); s.lab('+5V_BUS',11,g[1],'l'); bus(g[1],11,12.5); bus(g[1],15.5,20,g[0]); s.j((20,g[1]))
res('R2','100k',20,g[1]+1.5); s.gnd(20,g[1]+3); s.wire((17,g[1]),(17,g[1])); s.lab('Q1_GATE',20,g[1]-1.5,'u'); s.wire((20,g[1]-1.5),(20,g[1]))
s.wire((q[0],q[1]+1.5),(q[0]+3,q[1]+1.5)); s.j((q[0],q[1]+1.5)); s.flag(q[0]+3,q[1]+1.5)
s.text('Reversed input: the gate never rises above the source, so Q1 stays off\\nand its body diode blocks. Rds(on) is specified at 5 V gate drive.',5,36,1.3)
hd('SERVICE LINK',44,24)
y=29; s.lab('+5V_BUS',44,y,'l'); s.sym('Jumper:Jumper_2_Open','JP1','MCU 5V LINK',48,y,fp=PH%2,ro=(0,-1.6),vo=(0,1),fields={'Note':'2.54 mm shunt, 2 A or more. Fitted in normal use'})
jp=s.p('JP1',1),s.p('JP1',2); bus(y,44,jp[0][0]); bus(y,jp[1][0],55,61,65); s.j((55,y),(61,y)); s.lab('5V_MCU',65,y); 
ecap('C3','100u 16V',55,y+1.5,C6); cap('C4','100n 50V',61,y+1.5); s.gnd(55,y+3); s.gnd(61,y+3)
s.wire((53,y),(53,y-2)); s.j((53,y)); s.flag(53,y-2)
s.text('JP1 open does NOT isolate USB: a powered module can still backfeed\\nthe board through its signal pins. Program with the module out of its socket.',44,35,1.3)
# ---------------- 2 MCU
hd('2  ESP32-C3 SUPERMINI AND RUN/STOP SWITCH',82,6)
s.sym('cosplay:ESP32-C3_SuperMini','U1','ESP32-C3 SuperMini',112,18,fp='cosplay:ESP32-C3_SuperMini_Socket',ro=(-4,-5.2),vo=(-4,6.6),fields={'Note':'On two 1x8 female headers. Verify pin order and size on the real module'})
for n,net in((1,'5V_MCU'),(4,'SWITCH_N'),(5,'LED1_3V3'),(7,'OUT2_CTL'),(8,'OUT1_CTL'),(9,'I2S_BCLK'),(10,'I2S_WS'),(11,'I2S_DOUT'),(14,'LED2_3V3'),(15,'AUX20'),(16,'AUX21')): s.stub('U1',n,net,2)
s.stub('U1',2,'GND',9); s.stub('U1',3,'+3V3',12)
for n in(6,12,13): s.nc('U1',n)
s.text('GPIO2, 8 and 9 are boot straps: leave unconnected.\\nGPIO21 is UART0 TX and sends boot messages.',103,26.5,1.3)
s.sym('Connector_Generic:Conn_01x02','J6','RUN SWITCH',88,34,mir='y',fp=JST%(2,2),ro=(0,-2.2),vo=(0,-1.4),fields={'Datasheet':JDS,'Note':'JST B2B-PH-K-S, mates with PHR-2'})
s.stub('J6',1,'SWITCH_N',2); s.stub('J6',2,'GND',2)
s.text('Maintained toggle: closed = RUN, open or unplugged = STOP.\\nPull-up is inside GPIO4. This is a signal, not a power switch.',103,33,1.3)
for i,(n,net) in enumerate((('+5V','+5V_BUS'),('GND','GND'),('+3V3','+3V3'))):
    s.sym('Connector:TestPoint',f'TP{i+1}',n,140+i*7,19,fp='TestPoint:TestPoint_THTPad_D1.5mm_Drill0.7mm',ro=(.8,-1.6),vo=(.8,-.7),bom=False); s.stub(f'TP{i+1}',1,net,1) if net!='+3V3' else (s.wire(s.p('TP3',1),(154,21),(157,21)),s.v33(157,21))
for i in range(4): s.sym('Mechanical:MountingHole',f'H{i+1}','M3',139+i*6,29,fp='MountingHole:MountingHole_3.2mm_M3',bom=False,vo=(1,.5),ro=(1,-.5))
s.text('Nylon screws only.',139,31,1.3)
# ---------------- 3 LED
hd('3  LED LEVEL SHIFTER AND OUTPUTS',5,44)
s.text('5 V WS2812B strips. SN74HCT125N only: a plain 74HC125 may not read 3.3 V as HIGH. No strip fuses: strip wiring must survive F1 (2.5 A).',5,46.2)
for i,(pa,poe) in enumerate(((2,1),(5,4))):
    n=i+1; y=53+i*13
    s.lab(f'LED{n}_3V3',14,y,'l'); s.sym('cosplay:SN74HCT125N','U2','SN74HCT125N',27,y,unit=n,fp='Package_DIP:DIP-14_W7.62mm_Socket',ro=(1,-2.4),vo=(1,-1.5))
    bus(y,14,17,24); s.j((17,y)); res(f'R{n+2}','10k',17,y+1.5); s.gnd(17,y+3); s.stub('U2',poe,'GND',.5)
    res(f'R{n+4}','330',38.5,y,rot=90,**H); bus(y,30,34,37); s.j((34,y)); s.wire((34,y),(34,y-1.5)); s.lab(f'LED{n}_BUF',34,y-1.5,'u')
    bus(y,40,41); s.lab(f'LED{n}_DATA',41,y)
    s.sym('Connector:Screw_Terminal_01x03',f'J{n+1}',f'LED {n}',76,y,fp=T%(3,3),ro=(1.2,-.3),vo=(1.2,.7)); s.wire((72,y),(74,y)); s.lab(f'LED{n}_DATA',72,y,'l')
    s.wire((74,y-1),(73,y-1),(73,y-4),(63,y-4),(55,y-4)); s.lab('+5V_BUS',55,y-4,'l'); s.j((63,y-4),(56,y-4))
    s.wire((74,y+1),(73,y+1),(73,y+2)); s.gnd(73,y+2)
    cap(f'C{n+5}','100n 50V',56,y-2.5); s.gnd(56,y-1); ecap(f'C{n+7}','470u 16V',63,y-2.5,dnp=True); s.gnd(63,y-1)
for un,pi,oe,o,x in((3,9,10,8,14),(4,12,13,11,33)):
    s.sym('cosplay:SN74HCT125N','U2','SN74HCT125N',x,78,unit=un,fp='Package_DIP:DIP-14_W7.62mm_Socket',ro=(1,-2.4),vo=(1,-1.5)); s.stub('U2',pi,'GND',1.5); s.stub('U2',oe,'GND',.5); s.nc('U2',o)
s.sym('cosplay:SN74HCT125N','U2','SN74HCT125N',52,78,unit=5,fp='Package_DIP:DIP-14_W7.62mm_Socket',ro=(2.2,-.5),vo=(2.2,.5)); s.stub('U2',14,'+5V_BUS',.5); s.stub('U2',7,'GND',.5)
cap('C5','100n 50V',65,78); s.stub('C5',1,'+5V_BUS',.5); s.stub('C5',2,'GND',.5)
# ---------------- 4 loads
hd('4  SWITCHED LOADS, LOW SIDE',88,44)
s.text('5 V relay coils or SSR inputs. Test target 200 mA per output, NOT 2 A. No mains wiring.',88,46.2)
s.sym('Transistor_Array:ULN2803A','U3','ULN2803A',106,60,fp='Package_DIP:DIP-18_W7.62mm_Socket',ro=(-3,-5.2),vo=(-3,-4.2))
for g_ in range(2):
    pts=[s.p('U3',g_*4+k) for k in(1,2,3,4)]; out=[s.p('U3',18-g_*4-k) for k in range(4)]
    for P_,X,d,net in((pts,100,'l',f'OUT{g_+1}_CTL'),(out,112,'r',f'SW{g_+1}_N')):
        for p in P_: s.wire(p,(X,p[1]))
        for p,q_ in zip(P_,P_[1:]): s.wire((X,p[1]),(X,q_[1]))
        s.j(*[(X,p[1]) for p in P_[1:3]]); s.lab(net,X,P_[0][1],d) if 0 else None
        s.j((X,P_[1][1])); s.wire((X,P_[1][1]),(X+(-1 if d=='l' else 1),P_[1][1])); s.lab(net,X+(-1 if d=='l' else 1),P_[1][1],d)
s.stub('U3',10,'+5V_BUS',2); s.stub('U3',9,'GND')
for i in range(2):
    y=54+i*9; n=i+1
    res(f'R{n+6}','10k',93+i*7,73.5); s.stub(f'R{n+6}',1,f'OUT{n}_CTL',.5); s.stub(f'R{n+6}',2,'GND',.5)
    s.sym('Connector:Screw_Terminal_01x02',f'J{n+3}',f'LOAD {n}',150,y,fp=T%(2,2),ro=(1.2,-.3),vo=(1.2,.7))
    s.lab('+5V_BUS',133,y,'l'); bus(y,133,140,148); s.lab(f'SW{n}_N',133,y+3,'l'); bus(y+3,133,140,146); s.wire((146,y+3),(146,y+1),(148,y+1)); s.j((140,y),(140,y+3))
    s.sym('Device:D',f'D{n+1}','1N5819',140,y+1.5,270,fp=DF,dnp=True,ro=(1,-.4),vo=(1,.6),fields={'Note':'Optional extra clamp. U3 already clamps to +5V_BUS'})
cap('C10','100n 50V',116,73.5); s.stub('C10',1,'+5V_BUS',.5); s.stub('C10',2,'GND',.5); ecap('C11','100u 16V',126,73.5,C6,dnp=True); s.stub('C11',1,'+5V_BUS',.5); s.stub('C11',2,'GND',.5)
# ---------------- 5 audio
hd('5  I2S AUDIO, PLUG-IN MAX98357A',5,86)
for i,(r,a_,b_) in enumerate((('R9','I2S_BCLK','AUD_BCLK'),('R10','I2S_WS','AUD_WS'),('R11','I2S_DOUT','AUD_DIN'))):
    y=92+i*4; res(r,'0R',17,y,rot=90,**H); s.stub(r,1,a_,.5); s.stub(r,2,b_,.5)
s.text('0R wire links. Change to 22-47R only if the edges ring.',5,103,1.3)
conn('J7','MAX98357A',47,94,7,'cosplay:MAX98357A_Breakout_Socket',['AUD_WS','AUD_BCLK','AUD_DIN',None,None,'GND','+5V_BUS'],fields={'Datasheet':'https://www.analog.com/media/en/technical-documentation/data-sheets/max98357a-max98357b.pdf','Note':'1x7 female header. Pin order LRC BCLK DIN GAIN SD GND VIN: check your module'})
s.text('GAIN and SD: module defaults.\\nSpeaker connects to the module.\\nSPK- is not GND.',38,99.5,1.3)
cap('C12','100n 50V',58,93); s.stub('C12',1,'+5V_BUS',.5); s.stub('C12',2,'GND',.5); ecap('C13','220u 16V',66,93,dnp=True); s.stub('C13',1,'+5V_BUS',.5); s.stub('C13',2,'GND',.5)
# ---------------- 6 expansion
hd('6  MICROPHONE, OR I2C, OR SERVO (all share GPIO20: fit only one)',78,84)
s.text('This build: microphone (J10, R12, C14) fitted. Leave J8 and J9 off.',78,86.2)
hdr=dict(l=1.5,gl=2,dnp=True)
s.text('I2C, 3.3 V only',78,89,1.5,True); conn('J8','I2C',90,93,4,PH%4,['+3V3','GND','AUX20','AUX21'],**hdr)
for i in range(2): res(f'R{13+i}','4.7k',82+i*8,103,dnp=True); s.stub(f'R{13+i}',1,'+3V3',.5); s.stub(f'R{13+i}',2,f'AUX2{i}',.5)
s.text('SERVO',99,89,1.5,True); conn('J9','SERVO',111,93,3,PH%3,['GND','+5V_BUS','SERVO_SIG'],**hdr)
res('R15','220',104,98,rot=90,dnp=True,**H); s.stub('R15',1,'AUX20',.5); s.stub('R15',2,'SERVO_SIG',.5); ecap('C15','470u 16V',113,102,dnp=True); s.stub('C15',1,'+5V_BUS',.5); s.stub('C15',2,'GND',.5)
s.text('INMP441 MICROPHONE, 3.3 V only',122,87.3,1.5,True)
conn('J10','I2S MIC',140,93,6,JST%(6,6),['+3V3','GND','AUD_BCLK','AUD_WS','AUX20','GND'],l=1.5,gl=2,fields={'Datasheet':JDS,'Note':'JST B6B-PH-K-S, mates with PHR-6'})
cap('C14','100n 50V',150,93); s.stub('C14',1,'+3V3',.5); s.stub('C14',2,'GND',.5); res('R12','100k',157,93); s.stub('R12',1,'AUX20',.5); s.stub('R12',2,'GND',.5)
s.o=[o for o in s.o if not re.match(r'\(wire \(pts \(xy ([\d.]+ [\d.]+)\) \(xy \1\)',o)]
s.write(True)
def cls(n,tr,cl,pr): return {"name":n,"track_width":tr,"clearance":cl,"via_diameter":0.8,"via_drill":0.4,"microvia_diameter":0.3,"microvia_drill":0.1,"diff_pair_gap":0.25,"diff_pair_width":0.2,"diff_pair_via_gap":0.25,"line_style":0,"wire_width":6,"bus_width":12,"pcb_color":"rgba(0, 0, 0, 0.000)","schematic_color":"rgba(0, 0, 0, 0.000)","priority":pr}
json.dump({"board":{"design_settings":{"rules":{"min_clearance":0.2,"min_track_width":0.25,"min_via_diameter":0.7,"min_through_hole_diameter":0.3,"min_copper_edge_clearance":0.5,"min_hole_to_hole":0.25,"min_hole_clearance":0.25,"min_text_height":0.8,"min_text_thickness":0.1}}},"meta":{"filename":"cosplay-controller-c3.kicad_pro","version":3},
"net_settings":{"classes":[cls("Default",0.3,0.25,2147483647),cls("Power",1.2,0.25,0),cls("Medium",0.8,0.25,1),cls("V33",0.5,0.25,2)],"meta":{"version":5},"netclass_assignments":{**{n:["Power"] for n in("+5V_BUS","5V_IN","GND_IN","5V_MCU")},"SW1_N":["Medium"],"SW2_N":["Medium"],"+3V3":["V33"]},"netclass_patterns":[]}},open(HW+'cosplay-controller-c3.kicad_pro','w'),indent=2)
