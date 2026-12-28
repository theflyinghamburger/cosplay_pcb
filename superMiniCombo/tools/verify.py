# independent of the generators: pin tables typed from the handoff, part datasheets and SuperMini header order
import pcbnew,sys,math
from collections import defaultdict
b=pcbnew.LoadBoard(sys.argv[1]); G=defaultdict(set); ps={}
for f in b.GetFootprints():
    for p in f.Pads():
        if p.GetNumber(): G[p.GetNetname()].add((f.GetReference(),p.GetNumber())); ps[f.GetReference(),p.GetNumber()]=(p.GetPosition().x/1e6-50,p.GetPosition().y/1e6-50)
order={'5V':1,'GND':2,'3V3':3,4:4,3:5,2:6,1:7,0:8,5:9,6:10,7:11,8:12,9:13,10:14,20:15,21:16}
u=lambda g:{('U1',str(order[g]))}; P=lambda s:{tuple(x.split('.')) for x in s.split()}
exp=[P('J1.1 F1.1'),P('J1.2 Q1.2'),P('Q1.1 R1.2 R2.1'),u('5V')|P('JP1.2 C3.1 C4.1'),u('3V3')|P('J8.1 J10.1 C14.1 R13.1 R14.1 TP3.1'),
P('F1.2 D1.1 C1.1 C2.1 R1.1 JP1.1 U2.14 C5.1 J2.1 J3.1 C6.1 C7.1 C8.1 C9.1 J4.1 J5.1 U3.10 C10.1 C11.1 D2.1 D3.1 J7.7 C12.1 C13.1 J9.2 C15.1 TP1.1'),
u(4)|P('J6.1'),u(3)|P('U2.2 R3.1'),u(10)|P('U2.5 R4.1'),P('U2.3 R5.1'),P('U2.6 R6.1'),P('R5.2 J2.2'),P('R6.2 J3.2'),
u(0)|P('U3.1 U3.2 U3.3 U3.4 R7.1'),u(1)|P('U3.5 U3.6 U3.7 U3.8 R8.1'),P('U3.18 U3.17 U3.16 U3.15 J4.2 D2.2'),P('U3.14 U3.13 U3.12 U3.11 J5.2 D3.2'),
u(5)|P('R9.1'),u(6)|P('R10.1'),u(7)|P('R11.1'),P('R10.2 J7.1 J10.4'),P('R9.2 J7.2 J10.3'),P('R11.2 J7.3'),u(20)|P('J8.3 J10.5 R12.1 R13.2 R15.1'),u(21)|P('J8.4 R14.2'),P('R15.2 J9.3'),
u('GND')|P('Q1.3 R2.2 D1.2 C1.2 C2.2 C3.2 C4.2 C5.2 C6.2 C7.2 C8.2 C9.2 C10.2 C11.2 C12.2 C13.2 C14.2 C15.2 R3.2 R4.2 R7.2 R8.2 R12.2 J2.3 J3.3 J6.2 J7.6 J8.2 J9.1 J10.2 J10.6 U2.1 U2.4 U2.7 U2.9 U2.10 U2.12 U2.13 U3.9 TP2.1')]
got={frozenset(v) for k,v in G.items() if k and 'unconn' not in k}; want={frozenset(e) for e in exp}
print('nets',len(want),'| missing/wrong',[sorted(x) for x in want-got],'| extra',[sorted(x) for x in got-want])
print('unconnected pads',sorted(x for k,v in G.items() if 'unconn' in k for x in v))
w=defaultdict(float)
for t in b.GetTracks():
    if t.Type()!=pcbnew.PCB_VIA_T: w[t.GetNetname(),round(t.GetWidth()/1e6,2)]+=t.GetLength()/1e6
for n in('5V_IN','GND_IN','+5V_BUS','5V_MCU','SW1_N','SW2_N'): print(n,{k[1]:round(v,1) for k,v in sorted(w.items()) if k[0]==n})
print('signal vias',[t.GetNetname() for t in b.GetTracks() if t.Type()==pcbnew.PCB_VIA_T and t.GetNetname()!='GND'])
# antenna: module end at y=1.9-3.5..1.9-2.4, notch x 4.9..16.1; antenna region taken as x 4.5..16.5, y -1.6..4.5
def d(x,y): return math.hypot(max(4.5-x,0,x-16.5),max(-1.6-y,0,y-4.5))
print('nearest pads of other parts to the antenna region:',sorted((round(d(*v),1),k[0]) for k,v in ps.items() if k[0]!='U1')[:14])
print('connector pads:',{r:round(min(d(*v) for k,v in ps.items() if k[0]==r),1) for r in('J1','J2','J3','J4','J5','J6','J7','J8','J9','J10','Q1','F1','C15')})
cu=[t for t in b.GetTracks() if any(4.4<(q.x/1e6-50)<16.6 and (q.y/1e6-50)<7.6 for q in(t.GetStart(),t.GetEnd()))]; print('tracks/vias inside antenna window',len(cu))
B=b.GetBoardEdgesBoundingBox(); print('size',round(B.GetWidth()/1e6-.1,2),round(B.GetHeight()/1e6-.1,2))
