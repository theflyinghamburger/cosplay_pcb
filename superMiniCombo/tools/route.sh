S=/tmp/claude-1000/s/791823787099/scratchpad; cd $S; PY=kicad/AppDir/bin/python3.11
$PY gen/pcb.py; (kicad-cli pcb drc --severity-all -o d0.txt route/cosplay-controller-c3.kicad_pcb >/dev/null; grep -A4 -E '^\[(short|courtyards|clearance|tracks_cross|hole|copper_edge|solder|items)' d0.txt | head -40) &
python3 pd.py; (cd route; rm -f b.ses; timeout 100 ../fr/x/freerouting-2.6.0-linux-x64/bin/freerouting -de b.dsn -do b.ses -mp 40 --gui.enabled=false >fr.log 2>&1; ls -la b.ses; grep -i -E 'incomplete|unrouted|completed' fr.log | tail -4) & wait
