S=/tmp/claude-1000/s/791823787099/scratchpad; cd $S; mkdir -p route; PY=kicad/AppDir/bin/python3.11
bash chk.sh | head -1; $PY gen/pcb.py && kicad-cli pcb drc --severity-all -o d0.txt route/cosplay-controller-c3.kicad_pcb | tail -2; grep -E '^\[' d0.txt | cut -d: -f1 | sort | uniq -c; grep -A4 -E '^\[(short|courtyards|clearance|tracks_cross|hole|copper_edge|solder|items)' d0.txt | head -${1:-70}
