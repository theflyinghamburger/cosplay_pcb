FULL=[('Q1','3'),('U3','9'),('U1','2'),('U2','4'),('J8','2'),('J9','1'),('J10','2'),('J10','6')]
B=dict(layer=B_SilkS)
Y4,Y5,Y2,Y3=8.55,19.85,36.25,52.6
for y,n in((Y4,1),(Y5,2)): txt('+5V',76.2,y,.9,90); txt(f'OUT{n}',76.2,y-5.08,.9,90)
for y,n in((Y2,1),(Y3,2)): txt('+5V',76.2,y,.9,90); txt(f'DATA{n}',76.2,y-5.08,.9,90); txt('GND',76.2,y-10.16,.9,90)
txt('+5V',62.1,60,1,90,th=.17); txt('GND',75.9,60,1,90,th=.17); txt('5V',79.0,58.6,1.3,ko=True,th=.22); txt('ONLY',79.0,61,1.1,ko=True,th=.18); txt('2A MAX',79,63.3,.8)
for i,q in enumerate(('3V3','GND','SDA','SCL')): txt(q,39.1+2.54*i,.95,.8)
for i,q in enumerate(('GND','5V','PWM')): txt(q,39.1+2.54*i,5.75,.8)
txt('J8 I2C',49.2,3.1,.8,90); txt('J9 SERVO',46.7,7.4,.8,90)
for i,q in enumerate(('3V','G','CK','WS','SD','LR')): txt(q,22.5+2*i,58.15,.8)
txt('SW',38.1,58.15,.8); txt('G',40.1,58.15,.8)
txt('J10 MIC',18.8,61,.8,90) ; txt('J6',34.6,58.15,.8)
for i,q in enumerate(('LRC','BCK','DIN','GA','SD','GND','5V')): txt(q,59.7-2.54*i,44.4,.8)
txt('J7 MAX98357A',53,42.9,.8); txt('SPEAKER SIDE',56,64.1,.8) if 0 else None
for i,q in enumerate(('5V','G','3V','4','3','2','1','0')): txt(q,1.15,19.68-2.54*i,.8)
for i,q in enumerate(('5','6','7','8','9','10','20','21')): txt(q,19.9,19.68-2.54*i,.8)
txt('ANTENNA',26,2,.9); txt('NO WIRES OR',26,3.8,.8); txt('METAL < 15mm',26,5.2,.8)
txt('USB CABLE PATH',10.5,38,1); txt('KEEP CLEAR',10.5,39.8,1)
seg([(10.5,41.3),(10.5,52)],.25); seg([(9,50.2),(10.5,52),(12,50.2)],.25)
txt('COSPLAY C3',25.6,31,1.3,th=.2); txt('REV 0.4 PRELIM',25.6,33,.9)
txt('MIC BUILD (J10):',25.4,36.4,.9); txt('LEAVE J8, J9 OFF',25.4,38,.9)
txt('PROGRAM WITH THE',25.4,49,.8); txt('MODULE UNPLUGGED',25.4,50.4,.8)
txt('+5V',23,41.9,.8); txt('GND',27,41.9,.8); txt('3V3',31,41.9,.8)
txt('F1 T2.5A',61.2,34.5,.9); txt('JP1',33.3,25.2,.8); txt('MCU 5V',34.6,26.6,.8) if 0 else None
REF.update({k:None for k in('J1','J2','J3','J4','J5','J6','J7','J8','J9','J10','F1','JP1','TP1','TP2','TP3')})
for k,f in fps.items():
    q=[p.GetPosition() for p in f.Pads()]
    if (k[0]=='R' or k[0]=='D' or (k[0]=='C' and 'Disc' in str(f.GetFPID().GetLibItemName()))):
        x=(q[0].x+q[1].x)/2e6-g.OX; y=(q[0].y+q[1].y)/2e6-g.OY; REF[k]=(x,y,90 if abs(q[0].x-q[1].x)<abs(q[0].y-q[1].y) else 0)
REF.update({'U1':(10.5,22.1,0),'U2':(51.0,21.3,90),'U3':(65.4,18.5,90),'Q1':(66.0,50.0,0),'C1':(40.3,38.9,0),'C3':(20.8,27.6,0),'C8':(35.15,39.4,0),'C9':(35.9,22.2,0),'C11':(61.6,1.2,0),'C13':(38.25,52,0),'C15':(30.5,17.5,0)})
txt('5V ONLY, 2A TOTAL. NO USB-PD.',19.5,37,1,**B); txt('OUT1/OUT2 ARE NOT 2A OUTPUTS: SEE README',19.5,39,.8,**B); txt('COSPLAY C3 REV 0.4 PRELIMINARY',19.5,41,1,**B)
for y,n in((Y4,1),(Y5,2)): txt('+',79.7,y,1.3,th=.22,**B); txt(f'OUT{n}',79,y-5.08,.9,**B)
for y,n in((Y2,1),(Y3,2)): txt('+',79.7,y,1.3,th=.22,**B); txt('D',79.7,y-5.08,1.1,**B); txt('G',79.7,y-10.16,1.1,**B)
for a_,b_ in(((0,-12),(50,-12)),((0,-13),(0,-11)),((50,-13),(50,-11))): seg([a_,b_],.15,pcbnew.Dwgs_User)
txt('50 mm scale bar - print at 100 %',25,-14.5,1.5,layer=pcbnew.Dwgs_User)
for k in('D1','D2','D3'):
    for g_ in list(fps[k].GraphicalItems()):
        if hasattr(g_,'GetText') and g_.GetText()=='K' and g_.GetLayer()==F_SilkS: fps[k].Remove(g_)
