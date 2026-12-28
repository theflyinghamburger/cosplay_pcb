S=/tmp/claude-1000/s/791823787099/scratchpad; cd $S; PY=kicad/AppDir/bin/python3.11
$PY gen/final.py || exit 1; cd p/hardware; P=cosplay-controller-c3.kicad_pcb
kicad-cli pcb drc --severity-all --schematic-parity --refill-zones --save-board -o $S/d2.txt $P | grep Found; grep -E '^\[' $S/d2.txt | cut -d: -f1 | sort | uniq -c
for s in top bottom; do kicad-cli pcb render --side $s -w 1700 --height 1350 --quality basic -o $S/r_$s.png $P >/dev/null 2>&1 & done
(kicad-cli pcb export pdf --mode-single -l F.SilkS,F.Mask,Edge.Cuts -o $S/k.pdf $P >/dev/null; pdftoppm -r 420 -x 780 -y 780 -W 1530 -H 1150 -png -singlefile $S/k.pdf $S/k) &
for l in F B; do (kicad-cli pcb export pdf --mode-single -l $l.Cu,Edge.Cuts -o $S/cu$l.pdf $P >/dev/null; pdftoppm -r 300 -x 560 -y 560 -W 1100 -H 830 -png -singlefile $S/cu$l.pdf $S/cu$l) & done; wait
