S=/tmp/claude-1000/s/192864931073/scratchpad; H=/home/czar/code/misc/cosplay_pcb/voiceChanger/hardware; cd $S/kicad
cp $H/voice-changer.kicad_pro $S/pro.keep; ./AppRun python3.11 $S/gen/pcb.py || exit 1; cp $S/pro.keep $H/voice-changer.kicad_pro
./AppRun kicad-cli pcb drc --severity-all --schematic-parity --all-track-errors -o $S/drc.txt $H/voice-changer.kicad_pcb & ./AppRun kicad-cli sch erc --severity-all -o $S/erc.txt $H/voice-changer.kicad_sch &
export KICAD10_3DMODEL_DIR=$S/kicad/share/kicad/3dmodels
(timeout 60 ./AppRun kicad-cli pcb render --quality basic -w 1500 -h 1000 --zoom 1.1 -o $S/top.png $H/voice-changer.kicad_pcb >/dev/null 2>&1)&
(./AppRun kicad-cli pcb export pdf --mode-single -l F.Cu,F.Mask,Edge.Cuts,F.Silkscreen,User.2 -o $S/f.pdf $H/voice-changer.kicad_pcb; ./AppRun kicad-cli pcb export pdf --mode-single -l B.Cu,Edge.Cuts -o $S/b.pdf $H/voice-changer.kicad_pcb; for x in f b; do pdftoppm -r 500 -x 1900 -y 1500 -W 1250 -H 850 -png $S/$x.pdf $S/$x; done)>/dev/null 2>&1 &
wait; tail -3 $S/erc.txt >/dev/null; grep 'ERC messages' $S/erc.txt; grep -A6 '^\[\|Found' $S/drc.txt | head -${1:-120}
