S=/tmp/claude-1000/s/791823787099/scratchpad; M=$S/p/manufacturing; mkdir -p $M/drill $S/gb; cd $S/p/hardware; N=cosplay-controller-c3; K=kicad-cli
$K pcb export gerbers --no-protel-ext -l F.Cu,B.Cu,F.Mask,B.Mask,F.SilkS,B.SilkS,Edge.Cuts -o $S/gb/ $N.kicad_pcb >/dev/null 2>&1 &
$K pcb export drill --excellon-separate-th -o $S/gb/ $N.kicad_pcb >/dev/null 2>&1 &
$K pcb export pdf --mode-single -l F.SilkS,F.Mask,Edge.Cuts -o $M/assembly-view.pdf $N.kicad_pcb >/dev/null 2>&1 &
$K pcb export pdf --mode-single -l F.Fab,F.CrtYd,F.Mask,Edge.Cuts,Dwgs.User -o $M/fit-check-1to1.pdf $N.kicad_pcb >/dev/null 2>&1 &
$K pcb render --side top -w 1700 --height 1350 --quality basic -o $M/board-top.png $N.kicad_pcb >/dev/null 2>&1 &
$K sch export pdf -o $M/schematic.pdf $N.kicad_sch >/dev/null 2>&1 &
$K sch erc --severity-all -o $M/erc-report.txt $N.kicad_sch 2>&1 | grep Found &
$K pcb drc --severity-all --schematic-parity -o $M/drc-report.txt $N.kicad_pcb 2>&1 | grep Found &
wait
echo "Rev 0.4 PRELIMINARY - do not fabricate until 'Before ordering boards' in docs/bringup-checklist.md is complete." > $S/gb/PRELIMINARY-DO-NOT-FABRICATE.txt
cp $S/gb/*TH.drl $M/drill/; (cd $S/gb && python3 -m zipfile -c $M/gerbers-PRELIMINARY.zip *); ls -la $M $S/gb
