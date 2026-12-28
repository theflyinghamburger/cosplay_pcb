import csv,re,xml.etree.ElementTree as E
from collections import defaultdict
S='/tmp/claude-1000/s/791823787099/scratchpad/'
SP={'ESP32-C3 SuperMini':('ESP32-C3 SuperMini, 16 pin','Module','','Measure before ordering boards. Plus 2 female headers 1x8, 2.54 mm'),
'SN74HCT125N':('TI SN74HCT125N','PDIP-14','https://robu.in/product/sn74hct125n-texas-instruments-buffer-74hct125-4-5-v-to-5-5-v-dip-14/','Not 74HC125. Plus DIP-14 socket'),
'ULN2803A':('ST ULN2803A or equivalent','PDIP-18','','Plus DIP-18 socket'),'IRLZ44N':('Infineon IRLZ44N, logic level','TO-220','','Not IRFZ44N, which needs 10 V gate drive'),
'P6KE6.8A':('P6KE6.8A, unidirectional','DO-15','','Bidirectional P6KE6.8CA also works: Q1 blocks reversed supply'),'1N5819':('1N5819','DO-41','','Optional'),
'T2.5A 5x20':('5x20 mm glass fuse, T2.5A 250 V','Fuse + 2 PCB clips','','Clips: Littelfuse 100 series pattern. Check clip spacing'),
'5V IN':('Phoenix MKDS 1,5/2-5,08 or same footprint','5.08 mm screw terminal','',''),'LOAD':('Phoenix MKDS 1,5/2-5,08 or same footprint','5.08 mm screw terminal','',''),'LED':('Phoenix MKDS 1,5/3-5,08 or same footprint','5.08 mm screw terminal','',''),
'RUN SWITCH':('JST B2B-PH-K-S','JST-PH 2 pin','https://spectra.in/jst-b2b-ph-k-s-ph-series-2-pin-2mm-pitch-relimate-male-straight-connector','Plus PHR-2 pigtail and a maintained toggle switch'),
'I2S MIC':('JST B6B-PH-K-S','JST-PH 6 pin','https://spectra.in/jst-b6b-ph-k-s-ph-series-6-pin-2mm-pitch-relimate-male-straight-connector','Plus PHR-6 pigtail and INMP441 module (https://robu.in/product/inmp441-mems-high-precision-omnidirectional-microphone-module-i2s/)'),
'MAX98357A':('Female header 1x7, 2.54 mm','8.5 mm high','https://probots.co.in/max98357-i2s-3w-class-d-amplifier-module-for-raspberry-pi-esp32.html','Link is a candidate module: confirm A version and pin order. Plus 8 ohm speaker'),
'MCU 5V LINK':('Pin header 1x2 + shunt, 2 A or more','2.54 mm','',''),'I2C':('Pin header 1x4','2.54 mm','','I2C profile only'),'SERVO':('Pin header 1x3','2.54 mm','','Servo profile only'),
'470u 16V':('470 uF 16 V low-ESR','D8 mm, 3.5 mm pitch','',''),'220u 16V':('220 uF 16 V low-ESR','D8 mm, 3.5 mm pitch','',''),'100u 16V':('100 uF 16 V','D6.3 mm, 2.5 mm pitch','',''),'100n 50V':('100 nF 50 V ceramic','Radial, 5.08 mm pitch','',''),
'0R':('Wire link or 0 ohm axial','7.62 mm pitch','','')}
g=defaultdict(list)
for c in E.parse(S+'net.xml').getroot().iter('comp'):
    r,v=c.get('ref'),c.find('value').text; ps={p.get('name') for p in c.findall('property')}
    if r[0]=='H' or r[:2]=='TP': continue
    k=re.sub(r' \d$','',v); g[(k,c.find('footprint').text,'dnp' in ps)].append(r)
nat=lambda r:(re.match(r'[A-Z]+',r)[0],int(re.search(r'\d+',r)[0]))
rows=[]
for (v,fp,d),rs in g.items():
    rs.sort(key=nat); m=SP.get(v) or (f'{v} 1/4 W 5 % axial','7.62 mm pitch','','')
    rows.append([' '.join(rs),len(rs),v,m[0],m[1],'DNP' if d else 'Fit',fp,m[2],'','','','',m[3]])
rows.sort(key=lambda r:(r[5]=='DNP',nat(r[0].split()[0])))
rows.append(['',4,'Nylon M3','M3 x 6 nylon machine screws','','Fit','','','','','','','Board to case. No longer than 6 mm. The lid snaps on'])
rows.append(['',4,'M3 inserts','M3 x 4 brass heat-set inserts, knurled, about 4.3 mm outside diameter','','Fit','','','','','','','In the case posts. Printed holes are 4.0 mm'])
w=csv.writer(open(S+'p/manufacturing/bom.csv','w',newline='')); w.writerow('Reference,Qty,Value,Manufacturer part / spec,Package,Fit,KiCad footprint,Supplier link (NOT stock-checked),Unit cost INR,Stock evidence,ETA to PIN code,Check date,Notes'.split(',')); w.writerows(rows); print(len(rows),'rows',sum(r[1] for r in rows),'parts')
