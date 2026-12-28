S=/tmp/claude-1000/s/791823787099/scratchpad; cd $S
b(){ arduino-cli compile --warnings all --jobs 4 --fqbn esp32:esp32:esp32c3:CDCOnBoot=cdc --build-path $S/fwb/$1 --build-property "compiler.cpp.extra_flags=$2" p/firmware/bringup >fw_$1.log 2>&1; echo "$1 rc $?" $(grep -E 'Sketch uses' fw_$1.log); grep -E 'error|bringup.*warning' fw_$1.log | head -8; }
b default "" & b playback "-DEXPANSION=0" & b i2c "-DEXPANSION=2 -DENABLE_LOAD_TEST=1 -DENABLE_AUDIO_TEST=1" & b servo "-DEXPANSION=3 -DENABLE_AUDIO_TEST=1" & b mic "-DEXPANSION=1 -DENABLE_LOAD_TEST=1 -DENABLE_AUDIO_TEST=1" & wait
