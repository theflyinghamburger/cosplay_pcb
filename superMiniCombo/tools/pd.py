import re
p='/tmp/claude-1000/s/791823787099/scratchpad/route/b.dsn';t=open(p).read()
t=t.replace('(width 200)','(width 300)').replace('(clearance 200)','(clearance 260)').replace('(circle F.Cu 600)','(circle F.Cu 800)').replace('(circle B.Cu 600)','(circle B.Cu 800)')
pw=['+5V_BUS','5V_MCU','5V_IN','GND_IN']
i=t.index('(class kicad_default'); h,k=t[:i],t[i:]; j=k.index('(circuit'); names=k[:j]
for n in pw+['+3V3']: names=re.sub(r'(?<=\s)"?'+re.escape(n)+r'"?(?=\s)','',names)
c=lambda n,ns,w:f'(class {n} {" ".join(chr(34)+x+chr(34) for x in ns)}\n      (circuit (use_via "Via[0-1]_600:300_um"))\n      (rule (width {w}) (clearance 260))\n    )\n    '
open(p,'w').write(h+c('PWR',pw,1200)+c('V33',['+3V3'],500)+names+k[j:])
