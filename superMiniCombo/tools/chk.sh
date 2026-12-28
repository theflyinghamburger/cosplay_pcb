S=/tmp/claude-1000/s/791823787099/scratchpad; cd $S/p/hardware && python3 $S/gen/sch.py || exit 1
F=cosplay-controller-c3.kicad_sch
kicad-cli sch erc --severity-all -o $S/erc.txt $F | grep -i found; grep -A3 -E '^\[' $S/erc.txt | head -60
kicad-cli sch export netlist -o $S/net.xml --format kicadxml $F >/dev/null; kicad-cli sch export pdf -o $S/sch.pdf $F >/dev/null; pdftoppm -r 130 -png -singlefile $S/sch.pdf $S/sch
python3 -c "
import xml.etree.ElementTree as E
for n in E.parse('$S/net.xml').getroot().iter('net'):
    if 'unconn' not in n.get('name'): print(n.get('name'),' '.join(x.get('ref')+'.'+x.get('pin') for x in n.iter('node')))"
