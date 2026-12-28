# ESP32-C3 SuperMini — Compact Cosplay Controller PCB Handoff

**Revision:** 0.4 (voice-changer design improvements: plug-in I2S amplifier, JST-PH interfaces, internal switch pull-up, optional I2S microphone, RF-aware mechanical and USB service plan; not fabrication release)  
**Date:** 25 December 2026  
**CAD:** KiCad, current installed stable version  
**Assembly:** Hand-soldered through-hole carrier PCB, removable preassembled ESP32-C3 SuperMini module  

This is the compact, single-supply variant of the original ESP32 Universal Cosplay Prop Controller handoff. It is intended for smaller props, lighting assemblies and accessories where only two addressable LED strips and two switched loads are needed. The larger DOIT-based design and dedicated voice-changer carrier remain separate projects.

**Rev 0.4 change scope:** incorporate useful mechanical and connector decisions from the smaller voice-changer Rev 0.6 and its enclosure v0.2. Preserve the 5 V-only architecture, HCT-buffered two-strip outputs, ULN groups (4+4), upstream protection, no LED branch fuses, and previous primary GPIO assignments. Unlike the voice-changer's momentary mode-cycle button, this controller retains its maintained run/stop switch semantics. Microphone capture is an optional population/configuration variant because GPIO3 is already reserved for LED1; do not silently take an LED, load, boot strap or USB pin for audio. The previous Rev 0.3 KiCad schematic and exported PDF are reference-only until regenerated against this handoff.

## 1. Confirmed requirements and proposed design choices

| Feature | Requirement / design choice |
|---|---|
| MCU | ESP32-C3 SuperMini (Wi-Fi/BLE, native USB-C programming); exact physical module must be verified |
| Power | Single regulated 5 V input from USB power bank; common GND |
| Removed | No 11.1 V/high-voltage rail, battery rail selector or high-voltage input |
| Lighting | Two independent 5 V WS2812B/NeoPixel channels; direct connection to protected +5V_BUS, no individual LED branch fuses |
| Level shifter | One SN74HCT125N DIP-14, using two of its four buffers |
| Output enables | Permanently grounded (active LOW); no separate enable transistor |
| Load driver | One ULN2803A DIP-18; two MCU GPIOs control two independently switched groups of four parallel Darlington channels |
| Connectors | 5.08 mm screw terminals for power, LEDs and switched loads; 2-pin JST-PH for switch; optional 6-pin JST-PH for mic; removable amp socket |
| Wiring limit | 2 A absolute operating ceiling per connector; **not** the ULN driver current rating |
| Power budget | Proposed 2 A aggregate input ceiling (or actual power-bank/cable rating, whichever is lower) |
| Components | Through-hole carrier parts; female headers for SuperMini and MAX98357A; sockets for both DIP ICs |
| Switch | Maintained toggle as firmware run/stop, GPIO4 internal pull-up, active LOW; fail OFF when open; physical upstream disconnect as necessary |
| Audio | Dedicated I2S transmit interface with optional plug-in 5 V MAX98357A module; optional external INMP441 for full-duplex operation, no UART audio |
| Expansion | Choose one: optional INMP441 capture OR I2C OR direct servo PWM; external I2C PWM controller if I2C + servo are required (no mic in that profile) |
| PCB size | Initial RF-aware placement target around 80 × 60 mm (not verified); aim smaller only after module, screw-terminal, wire and antenna clearance checks |
| Enclosure | Two-piece nonconductive printed tray/lid, approximately 92 × 84 × 35 mm starting envelope, subject to actual routed PCB; isolated antenna corner, strain relief and USB-C service corridor |
| Procurement | Reputable Indian B2C sources, exact parts and delivery ETA within seven days to be verified |

The project must remain low-voltage DC only. No mains switching, high-voltage input, USB-PD/QC voltage negotiation or battery charging is performed on this carrier.

## 2. Block diagram

```text
 USB POWER BANK — REGULATED 5 V
               |
       J1  [5V | GND]
               |
        F1 / input protection
               |
           +5V_BUS ------------------------------------------+
               |                 |                  |        |
       ESP32-C3 SuperMini     SN74HCT125N        LED1/2   ULN2803A COM
       5V via service link    VCC = 5 V        +5V feeds     |
               |                 |                  |     +5V loads
 GPIO3 --------+---------------> 1A -> 1Y -> 330R -> LED1 DIN
 GPIO10 -----------------------> 2A -> 2Y -> 330R -> LED2 DIN

 GPIO0 ----> ULN inputs 1–4 ----> collectors 1–4 tied --> OUT1 sink
 GPIO1 ----> ULN inputs 5–8 ----> collectors 5–8 tied --> OUT2 sink

 GPIO4 <---- J6 JST-PH maintained switch to GND, INPUT_PULLUP
 GPIO5 -----> I2S BCLK ------> plug-in amp BCLK (J7) + optional mic SCK (J10)
 GPIO6 -----> I2S WS --------> plug-in amp LRCLK (J7) + optional mic WS (J10)
 GPIO7 -----> I2S DOUT ------> plug-in amp DIN (J7)
 GPIO20 <---- optional INMP441 SD (J10), use only with voice-capture profile
 GPIO20/21 <--> optional I2C (J8); OR GPIO20 servo PWM (J9); mutually exclusive with mic

 All grounds common; LED/load current bypasses the MCU module.
```

## 3. Power entry and distribution

### 3.1 Supply and protection

- J1: 2-position 5.08 mm screw terminal, **5V IN | GND**. Connect a regulated 5 V USB power bank via an appropriately current-rated USB-to-wire harness. Check if USB-C-to-wire cables need a compliant sink arrangement; no higher-voltage negotiation.
- F1: DC-rated through-hole fuse and holder or suitably rated resettable protection. Select for source capability, harness ampacity, connectors, inrush and ambient. Establish an operating load ceiling of 2 A or the lower source/cable rating; a fuse does not precisely limit current.
- Provide low-loss reverse-polarity protection (select and verify an appropriately rated through-hole MOSFET design, or an intrinsically keyed, verified upstream protected harness). Do not select a series diode that causes the HCT or LED rail to brown out. Check voltage drop and heat at maximum current.
- Route protected +5V_BUS directly to LED connectors and paired load connectors, HCT supply and MCU 5 V header via a removable service link.
- Never feed LED, coil, audio amplifier or servo load current through the SuperMini's USB connector, 5 V pin/board traces or onboard 3.3 V regulator.
- The SN74HCT125N is specified for VCC 4.5–5.5 V. Verify actual voltage at the HCT and strips with USB cable loss and transient loads; target a stable 5 V.
- The SuperMini's 3V3 header is the logic reference/supply for low-current expansion only, including the optional INMP441; verify regulator headroom and noise with Wi-Fi active. It is not an additional external power input and must never receive 5 V.
- Ground all circuits together; arrange LED, coil, audio amplifier and servo return paths so their current does not flow through the narrow logic ground return.

### 3.2 Supply capacitors

| Location | Suggested initial population | Purpose |
|---|---|---|
| 5 V bus entry | 470 µF, 10/16 V low-ESR electrolytic + 100 nF ceramic | Bulk energy and high-frequency bypass |
| SuperMini 5 V header | 100 µF, 10/16 V + 100 nF ceramic | Local buffering for Wi-Fi bursts |
| HCT pin 14 to pin 7 | 100 nF radial ceramic, very short loop | Logic decoupling |
| Each LED output | 100 nF ceramic + optional footprint for 470 µF, 10/16 V | Branch supply buffering |
| ULN load supply near connector/COM | 100 nF ceramic; optional 100 µF, 10/16 V | Local load-rail transient buffering |
| I2S amplifier socket (J7) | 100 nF ceramic + optional 220–470 µF, 10/16 V | Place very close to VIN/GND; verify module capacitance, audio peaks and inrush |
| Optional mic 3.3 V connector (J10) | 100 nF ceramic, and verify local bypass on INMP441 module | Low-noise 3.3 V supply, not 5 V; populate only with mic profile |
| Optional servo connector | Optional 470–1000 µF, 10/16 V | Local transient reservoir, subject to inrush/stall test |

For a long harness, add 500–1000 µF across the strip supply near the first pixel as appropriate. Do not blindly populate every electrolytic: USB banks may trip on startup inrush, or auto-off at low idle current. Validate actual bank and load combinations. Use correct polarity, voltage rating and footprint.

### 3.3 Current budget

```text
I_LED1 + I_LED2 + I_C3_AND_LOGIC + I_LOAD1 + I_LOAD2
+ I_AUDIO_AMP + I_OTHER_EXPANSION <= min(2 A, rated source current, rated cable current)
```

Use 0.5 A initial controller/logic allowance until actual peak Wi-Fi consumption is measured. For example, if both switched loads draw 0.2 A each, a 2 A supply and 0.5 A controller allowance leave 1.1 A for LEDs and expansion before further safety margin. At a conservative 60 mA per RGB pixel at unrestricted full white, that is about 18 pixels total if no other loads are attached. Actual LED current varies with type and brightness; measure it and enforce both per-strip and global firmware caps. Reserve measured headroom for amplifier peaks and include optional microphone regulator draw in I_OTHER_EXPANSION (measured at the 5 V source). For example, 3 W audio output at 5 V and 85% efficiency would consume about 0.71 A average supply current during sustained output, before other loads. Prefer a suitable 8 Ω speaker and limit volume if necessary to respect the shared 2 A budget.

Both LED connectors may be physically rated for 2 A, but they cannot each draw 2 A simultaneously from a single 2 A input. Fuse selection, wire ampacity, PCB copper and connector ratings must account for actual aggregate and branch currents. The two LED connectors are wired directly to protected +5V_BUS with no branch fuses or fuse footprints. Enforce individual brightness/current budgets and a global measured current budget in firmware. Firmware controls expected operating current, not physical faults such as shorts or damaged wiring: retain F1 upstream, and rate every LED harness/connector/trace for the maximum current the protected source can supply under fault conditions. Do not directly parallel independent power-bank outputs.

### 3.4 USB programming and backfeed

ESP32-C3 SuperMini boards are sold by many vendors and some connect USB VBUS directly to the labelled 5 V pad; assume no reliable onboard isolation until measured.

Default safe service workflow: disconnect external 5 V and loads, remove the SuperMini from the carrier socket, program using its native USB-C port, and refit with power OFF. Provide a removable MCU power service link for troubleshooting, but **opening the link alone is not a complete USB isolation solution**: the powered C3 could still backfeed unpowered carrier logic through signal clamps.

Reserve a USB-C service opening and clear cable path in the enclosure (section 9.4); a slim data-capable USB-C male-to-female extension may bring the recessed native receptacle to the panel. This mechanical convenience does **not** change the electrical service procedure: remove the unpowered SuperMini from the carrier for default programming. If in-circuit programming is required, implement and test verified source isolation/power selection, including HCT power sequencing and USB backfeed through every connected logic line, as well as amp/mic, LED/load and optional expansion supply paths. Do not simultaneously plug powered PC USB and external 5 V into an unverified SuperMini. Do not drive HCT inputs with HCT unpowered, or LED data with the strips unpowered. Disable data and loads before disconnection; fix branch power faults before re-enabling outputs.

## 4. Proposed GPIO allocation

The common SuperMini exposes two rows of eight pads, with 5 V, GND, 3V3 and GPIO0–10, GPIO20, GPIO21. Verify actual pin order, orientation and module markings against the physical board.

| Function | ESP32-C3 GPIO | Net name | Notes |
|---|---:|---|---|
| LED strip 1 data | 3 | LED1_3V3 | HCT buffer 1 |
| LED strip 2 data | 10 | LED2_3V3 | HCT buffer 2; documented short LOW power-up glitch; scope during boot |
| ULN output group 1 | 0 | OUT1_CTL | Four ULN input pins together; active HIGH |
| ULN output group 2 | 1 | OUT2_CTL | Four ULN input pins together; active HIGH |
| External switch | 4 | SWITCH_N | Internal pull-up, active LOW, J6; fail OFF when open |
| I2S BCLK | 5 | I2S_BCLK | Shared amp BCLK and optional mic SCK |
| I2S WS/LRCLK | 6 | I2S_WS | Shared amp LRCLK and optional mic WS |
| I2S DOUT | 7 | I2S_DOUT | Dedicated data out to amplifier DIN |
| Optional mic I2S DIN / I2C SDA / servo PWM | 20 | AUX20 | Select exactly one hardware/firmware profile; mic SD is input to C3 |
| Optional I2C SCL | 21 | AUX21 | I2C profile only, UART0 TX at boot; not for actuators; NC in mic/servo profile |
| Boot straps | 2, 8, 9 | RESERVED | Do not load or pull arbitrarily; GPIO8 often drives onboard LED, GPIO9 BOOT |
| Native USB | 18, 19 | USB_D− / USB_D+ | Already on module USB-C; not normally exposed |
| 5 V, GND, 3V3 | — | +5V_BUS through service link / GND / +3V3 | Power/reference only |

GPIO4–7 can serve as external JTAG signals; do not use external GPIO JTAG with switch/I2S active. Use native USB Serial/JTAG for programming/debug. GPIO20/21 are UART0 RX/TX; GPIO21 may actively transmit ROM/boot logs before firmware takes control, and GPIO20 has a documented short LOW power-up glitch. Only connect optional I2C devices after validating boot behavior, bus contention and idle state; leave optional headers disconnected until verified. Do not attach actuators to GPIO21; test GPIO20 servo startup.

I2S is the dedicated audio interface on GPIO5/6/7. The C3 has one I2S peripheral; use standard transmit mode with BCLK, WS and DOUT through the GPIO matrix, selecting an amplifier which needs no MCLK. Only GPIO20/21 remain for optional expansions without using strapping pins. The optional INMP441 uses GPIO20 as I2S DIN/RX (UART0 RX pin; do not use UART0 on that pin in this profile; test boot and ensure microphone SD is not actively driven into a transient MCU output state), while GPIO3 remains LED1. Alternatively GPIO20 can be I2C SDA or servo PWM; these are mutually exclusive. Allocate TX and RX on the same I2S peripheral with shared BCLK and WS for the mic profile. If both I2C and servo are required, use a suitable external I2C PWM controller in the I2C profile with verified startup and power budget. That profile does not support the mic. GPIO21 remains unloaded when not used for I2C. No UART audio interface or external GPIO JTAG breakout is required.

Do not connect any GPIO directly to 5 V. Avoid GPIO2/8/9 because these are strapping pins; avoid changing their startup levels or disabling native USB. This map is proposed rather than physically validated: verify every pin against the Espressif C3 datasheet and actual SuperMini sample. External pull-downs keep outputs off when GPIOs float, but do not guarantee suppression of an actively driven boot pulse.

## 5. NeoPixel level shifting

### 5.1 U2: SN74HCT125N

- Texas Instruments SN74HCT125N, PDIP-14, socketed, 7.62 mm row spacing.
- TTL-compatible input: HIGH guaranteed from 2.0 V, LOW up to 0.8 V across rated 4.5–5.5 V supply. This makes 3.3 V C3 logic suitable for driving 5 V-buffered LED data.
- SN74AHCT125N is an alternate pin-compatible option. **Do not substitute plain 74HC125**; its HIGH threshold at 5 V is not guaranteed for 3.3 V signals.
- Two buffers are used for LEDs. All four active-low OE pins are permanently grounded as agreed. Ground the unused A inputs; leave their outputs unconnected and mark them NC. No separate transistor or enable GPIO.
- The unused buffers are not required to drive the ULN. Direct C3 drive is the baseline; verify the four-parallel-input loading described in section 6 rather than assume more 5 V logic drive is necessary.

| IC pin(s) | Signal | Wiring |
|---|---|---|
| 14 | VCC | +5V_BUS |
| 7 | GND | GND |
| 1, 4, 10, 13 | 1OE, 2OE, 3OE, 4OE (active LOW) | GND |
| 2 / 3 | 1A / 1Y | GPIO3 / LED1_BUF |
| 5 / 6 | 2A / 2Y | GPIO10 / LED2_BUF |
| 9 / 8 | 3A / 3Y | GND / NC |
| 12 / 11 | 4A / 4Y | GND / NC |

Each used channel:

```text
ESP32-C3 GPIO ---+--- HCT A     HCT Y --- 330R --- LEDx_DATA --> strip DIN
                 |
                10k
                 |
                GND

+5V_BUS --------------------------- J_LED +5V
GND -------------------------------- J_LED GND
```

- Two 10 kΩ pull-downs on HCT inputs for defined idle/reset state.
- Two 330 Ω, 1/4 W axial output series resistors. Locate PCB footprints close to the connector; for long harnesses evaluate receiver-end placement near first pixel and actual edge quality using an oscilloscope. Do not arbitrarily add large capacitance to data signals.
- One 100 nF ceramic directly adjacent to HCT supply pins.
- 800 kHz data rate is comfortably within typical HCT switching speed; validate real harness and first pixel timing.

### 5.2 Light channel connectors

J2/J3: identical three-position screw terminals **5V | DATA | GND**. Use regulated 5 V WS2812B-compatible strips only; verify pinout and first pixel DIN orientation.

Run data with a close GND return, keep leads short, use rated wire/ferrules, avoid hot-plugging and test the longest intended prop harness. Place bulk capacitance near strip entry where required.

## 6. Two switched load channels — ULN2803A

### 6.1 Grouping and pin map

U3: one ULN2803A, DIP-18, socketed, 7.62 mm row spacing. Eight Darlington stages are used as two independent groups of four. Each group is controlled by exactly one C3 GPIO.

| Group | C3 GPIO | ULN input pins tied together | ULN output pins tied together | Output net |
|---|---:|---|---|---|
| OUT1 | 0 | 1, 2, 3, 4 | 18, 17, 16, 15 | SW1_N |
| OUT2 | 1 | 5, 6, 7, 8 | 14, 13, 12, 11 | SW2_N |

- Pin 9: GND, short/wide path to power ground.
- Pin 10 (COM): +5V_BUS, common cathode of the internal inductive clamp diodes.
- Two 10 kΩ pull-down resistors, one on each grouped control signal.
- The ULN2803A has individual internal input resistors. Tie the four inputs together on each group, not the two groups to one another. Tie the corresponding four collector outputs together separately.
- Use approximately symmetric, short copper paths to each grouped collector and avoid narrow ground necks.
- Check the exact manufacturer pinout, data sheet and current-sharing behavior.

```text
 OUT1_CTL (GPIO0) --+-- IN1       OUT1 --+
                    +-- IN2       OUT2 --+
                    +-- IN3       OUT3 --+---- SW1_N --> J4 switched negative
                    +-- IN4       OUT4 --+
                    |
                   10k
                    |
                   GND

 OUT2_CTL (GPIO1) --+-- IN5       OUT5 --+
                    +-- IN6       OUT6 --+
                    +-- IN7       OUT7 --+---- SW2_N --> J5 switched negative
                    +-- IN8       OUT8 --+
                    |
                   10k
                    |
                   GND

 U3 GND (pin 9) --> GND
 U3 COM (pin 10) --> +5V_BUS
```

J4/J5: two-position screw terminals **+5V | SWx−**. Connect the load between +5 V and the switched negative. When the GPIO goes HIGH, its group sinks current to ground; when LOW, it is OFF. This is not a dry relay contact, a high-side output or a voltage-regulated output. Use compatible 5 V DC relay coils, SSR inputs or other validated low-current DC loads.

### 6.2 Current, drive and thermal limitations

**Grouping 4 × 500 mA nominal individual channels does not produce a guaranteed 2 A output.** The individual maximum rating is subject to device operating conditions; simultaneous grouped output capability is constrained by unequal current sharing, input drive, Darlington saturation voltage, total package dissipation and enclosure ambient. Do not print a 2 A driver rating on the board.

The ULN2803A is intended for TTL/5 V logic but can be driven by 3.3 V at appropriately derated collector current. For example, the ST datasheet specifies a maximum input voltage of 2.4 V for a 200 mA collector-current test at VCE = 2 V; that test is not a guarantee of low saturation drop. Four internal input networks in parallel draw several times the current of one, so verify the C3 GPIO's actual loaded HIGH voltage and aggregate input current against Espressif's source-current/VOH specifications. Do not assume 500 mA per element with 3.3 V drive.

**Proposed initial test target: 200 mA continuous per grouped output, both groups active** (400 mA total ULN load, not including the LED load). Begin with smaller test loads, then validate this target; it is not a production rating. Measure each group's voltage drop, GPIO HIGH level and package temperature. If actual loads or enclosure conditions require less, reduce the approved limit.

Estimate output dissipation as P ≈ sum(I_load × measured VCE(on)). At both groups drawing 0.2 A with a 1.2 V measured VCE, total output dissipation would be about 0.48 W, plus input dissipation. Use the selected manufacturer's thermal data and actual enclosure measurements to estimate junction temperature, derate and leave margin. ST cites 55 °C/W junction-to-ambient for its test conditions only; real socketed boards and enclosed props can differ substantially.

The Darlington voltage drop also reduces the voltage available to a 5 V relay coil (e.g. about 3.8 V if drop is 1.2 V at a 5 V bus). Check coil pull-in/hold and SSR input thresholds across actual minimum supply voltage before accepting the design. If necessary use a low-loss MOSFET driver topology instead in a future revision.

If a real load needs 1–2 A continuously, specify a separately validated 3.3 V logic-level N-MOSFET stage or gate driver with flyback and thermal design. Do not use the ULN grouping as a substitute for a genuine 2 A switch.

### 6.3 Flyback protection

Each inductive 5 V load returns its turn-off energy through the ULN's integrated clamp diodes to COM/+5V_BUS. Connect COM directly to the same 5 V supply as the coil. Provide optional through-hole external diode footprints near J4/J5: anode to SWx_N, cathode to +5V_BUS. For remote coils, put appropriately rated diode suppression at the coil itself if required. Verify turn-off transients and duty cycle; choose part ratings based on actual load and stored energy.

SSR input modules are generally optocoupler/driver inputs, not inductive coils. Verify polarity, input current and specification. No mains AC or high-voltage load circuitry on this board.

## 7. Toggle switch and expansion

### 7.1 External maintained toggle (primary, not a mode-cycle button)

J6: **2-pin JST-PH B2B-PH-K-S**, keyed vertical through-hole 2.00 mm pitch, with matching PHR-2 pigtail. Pin 1 = SWITCH_N (GPIO4); pin 2 = GND.

```text
GPIO4 (INPUT_PULLUP) -------- J6 pin 1 --- N.O. maintained toggle --- J6 pin 2 (GND)
```

Open/disconnected = HIGH/OFF; closed = LOW/ON. Enable GPIO4's internal pull-up at firmware initialization (`pinMode(4, INPUT_PULLUP)` or ESP-IDF equivalent). No external pull-up, series resistor or switch-node capacitor is fitted in the baseline. Use 20–50 ms software debouncing, default OFF until the state is read and the system is ready. GPIO4 is not a strapping pin, but check reset/JTAG behavior. Firmware stop clears both LED strips, de-energizes both load groups and mutes audio. Keep the switch harness short with paired ground; route away from LED power, ULN coil and speaker wiring. If noise testing shows a problem, revise to a stronger external pull-up and an appropriately tested series/RC/ESD network. Optional DNP pull-up/cap footprints and a bypassable series element are acceptable only if space permits; do not require them in the default schematic or BOM.

This is a logic run/stop control, not a power disconnect. For true master OFF provide a DC-rated inline switch upstream of +5 V input (rated for actual current, inrush and cable), accessible without opening a worn prop. It must physically interrupt the only external supply.

### 7.2 Dedicated I2S audio output — plug-in MAX98357A

J7: **1×7, 2.54 mm vertical female socket**, through-hole, with matching male pins soldered to the preassembled module. Assume common amplifier pin order below, *not* a universal physical pinout. Check and lock exact module variant before PCB routing.

| J7 pin | MAX98357A signal | Carrier connection |
|---:|---|---|
| 1 | LRC / LRCLK | GPIO6 / I2S_WS |
| 2 | BCLK | GPIO5 / I2S_BCLK |
| 3 | DIN | GPIO7 / I2S_DOUT |
| 4 | GAIN | NC at carrier; verify module has correct onboard default |
| 5 | SD_MODE / SD | NC at carrier; verify onboard enable/channel default |
| 6 | GND | Common ground |
| 7 | VIN | Protected +5V_BUS |

- Choose the **MAX98357A**, standard I2S 3.3 V-compatible logic, 2.5–5.5 V supply range; the B variant is left justified. No MCLK, level shifter or bare SMD IC to solder. Mount beside controller on the carrier but away from the Wi-Fi antenna, with speaker terminals toward a wiring edge. Use a nonconductive printed clip or enclosure support for the single-row cantilevered module; do not rely solely on socket friction when worn.
- Playback-only profile: standard Philips I2S, MCU clock master; start at 44.1/48 kHz with appropriate PCM and stereo slot framing. Mic profile: change both RX/TX to matching 32 kHz / stereo / 32-bit slots (64 BCLK per frame, 2.048 MHz) as in the smaller voice changer, and copy processed mono to both TX slots. See 7.3.
- Keep BCLK, WS and data traces short with continuous ground reference. Optional footprints for 22–47 Ω source-series damping only if layout/testing requires it; populate 0 Ω/bypass by default where fitted. Avoid unvalidated shunt signal capacitors. Preserve short stubs to the optional mic.
- Connect VIN directly to protected +5V_BUS, not the MCU. Place 100 nF bypass close to J7, optional 220–470 µF bulk after peak/inrush testing; verify the breakout's own local capacitors. Account for audio draw in global current/brightness/volume budget.
- Start with a compatible appropriately rated 8 Ω speaker; evaluate 4 Ω only after current/thermal validation. Speaker connects directly to breakout SPK+ and SPK−, not carrier GND (bridge-tied Class-D output). Keep pair twisted and short, away from I2S signals, relay coils, microphone and antenna; do not tie speaker minus to GND.
- Verify GAIN and SD_MODE defaults on the selected breakout before power-up. No dedicated mute GPIO is assumed. Start clocks coherently with silence, ramp volume and mute prior to stopping. Hardware mute/SD control only after safe voltage and pin allocation are verified, especially since an unknown SD pull-up may be 5 V. Test startup pops, clipping, supply sag and audio with both LED and ULN groups active under Wi-Fi.

### 7.3 Optional external I2S microphone (INMP441)

This is a selectable **DNP-by-default** expansion for voice capture/effects; it is not required for LED/load/audio playback controller. It uses the same I2S clocks as the amplifier. Unlike the small voice-changer board (which uses GPIO3 for microphone RX), GPIO3 is still LED1 here. Use GPIO20 as I2S DIN, not a strapping pin.

J10: keyed **6-pin JST-PH B6B-PH-K-S**, 2.00 mm pitch, vertical THT, PHR-6 pigtail. Carrier pin order (wire by signal; confirm actual microphone breakout labels):

| J10 pin | INMP441 signal | Carrier connection |
|---:|---|---|
| 1 | VDD | +3V3 only |
| 2 | GND | Common ground |
| 3 | SCK | GPIO5 / I2S_BCLK |
| 4 | WS | GPIO6 / I2S_WS |
| 5 | SD | GPIO20 / AUX20 / I2S_DIN |
| 6 | L/R | GND (left slot) |

- Populate 100 kΩ axial SD pull-down and 100 nF radial bypass for J10 **only in the mic profile**; verify local bypass near INMP441 capsule. Do not attach the pull-down to AUX20 in I2C or servo profile. Keep module cable short and use close ground returns; validate scope waveforms at the actual costume cable length. The I2S microphone is 3.3 V only; no HCT level shifter.
- Allocate full-duplex TX and RX on the single C3 I2S controller using matching standard Philips clock/slot timing and separate data signals. Start at 32 kHz, two 32-bit slots, capture left slot's signed 24-bit audio, verify alignment, process locally and copy mono to both TX slots. No MCLK. Start at low volume; implement measured low-latency blocks with limiter and click-free switching. Keep mic near mouth away from speaker; feedback and acoustic fit must be tested.
- Do not use UART0 on GPIO20 while mic is selected. Leave GPIO21 unloaded. Start with baseline loopback, then test voice processing together with Wi-Fi, two RMT outputs and ULN loads. Single-core C3 DSP performance is not guaranteed; test CPU load, latency and underruns under worst-case concurrent workload. Preserve lighting/load stop safety irrespective of DSP.
- No additional mode button or GPIO is assumed. Keep master run/stop semantics; voice effect selection, if needed, can be via firmware/Wi-Fi while running. Separate dedicated voice-changer remains available if this controller's processing/budget conflicts arise.

### 7.4 Mutually exclusive optional expansion profiles

I2S playback takes priority; use GPIO20/21 in one of the following hardware/firmware profiles only. Silkscreen a clear configuration warning. Either use exclusive population/no-connect options or a verified jumper scheme; do not leave multiple peripheral outputs on AUX20. Keep the other connector(s), microphone pull-down/decoupling and conflicting I2C pulls DNP when not selected.

| Profile | Connector | Signals / notes |
|---|---|---|
| Playback only | J7 | No AUX expansion; J8/J9/J10 DNP |
| Optional voice capture | J10 | GPIO20 I2S RX with shared BCLK/WS; J8/J9 DNP; GPIO21 NC |
| Optional I2C | J8 | 3V3 / GND / SDA GPIO20 / SCL GPIO21; 3.3 V only, optional 4.7 kΩ pull-ups only if not fitted elsewhere. J9/J10 DNP. Validate UART0 boot activity/contention and idle state before attaching devices. |
| Optional direct servo | J9 | GND / 5V / PWM GPIO20; J8/J10 DNP. Optional 100–220 Ω series resistor; verify 3.3 V PWM threshold, boot state, stalled peak current and supply budget. GPIO21 NC. |

For simultaneous I2C and servo, use a compatible external I2C PWM controller on J8 (I2C profile only, no mic) instead of assigning another MCU pin. Verify output-disabled startup before attaching servo. Native USB is the programming/debug interface.

Amplifier and servo supply must come from protected 5 V distribution; the onboard 3.3 V regulator is only for MCU and verified low-current logic accessories. If peak/stall current exceeds headroom, do not attach the accessory. Higher-power external modules need their own safe power architecture, not a new high-voltage carrier rail or directly paralleled positive supplies.

### 7.5 Consolidated carrier connector map

| Ref | Type | Pin order / function |
|---|---|---|
| J1 | 2-pos 5.08 mm screw | 5V IN, GND |
| J2/J3 | 3-pos 5.08 mm screw | +5V_BUS, LEDx_DATA, GND |
| J4/J5 | 2-pos 5.08 mm screw | +5V_BUS, SWx− (low-side sink) |
| J6 | JST-PH 2-pin | SWITCH_N (GPIO4), GND |
| J7 | 1×7 female socket 2.54 mm | LRC, BCLK, DIN, GAIN (NC), SD_MODE (NC), GND, VIN; verify actual amp |
| J8 | Optional I2C THT | 3V3, GND, SDA AUX20, SCL AUX21 |
| J9 | Optional servo THT | GND, 5V, PWM AUX20 |
| J10 | Optional JST-PH 6-pin | 3V3, GND, SCK, WS, SD AUX20, L/R (GND) |
| U1 USB | Native USB-C on SuperMini | Service opening/extension; no additional USB-C PCB receptacle assumed |

Use only one of J8/J9/J10 per population; J7 playback remains compatible with each. J1–J5 maintain screw terminals for load current; J6/J10 are low-current peripherals. Speaker terminals are on the removable amp module.

## 8. Preliminary through-hole BOM

Quantities per PCB. Choose exact component part numbers, dimensions and ratings before assigning footprints. DNP = do not populate unless needed.

| Reference/group | Qty | Part / specification |
|---|---:|---|
| U1 | 1 | ESP32-C3 SuperMini module (actual variant/sample verified) |
| U1 sockets | 2 | 1×8 female headers, 2.54 mm pad pitch |
| U2 | 1 | TI SN74HCT125N PDIP-14 |
| U3 | 1 | ULN2803A PDIP-18 (e.g. ST) |
| IC sockets | 2 | DIP-14 and DIP-18, 7.62 mm row spacing |
| J1 | 1 | 2-position 5.08 mm screw terminal for 5 V input |
| J2–J3 | 2 | 3-position 5.08 mm screw terminals (LEDs) |
| J4–J5 | 2 | 2-position 5.08 mm screw terminals (loads) |
| J6 | 1 | JST-PH B2B-PH-K-S 2-pin vertical THT, 2.00 mm; PHR-2 pigtail |
| J7 | 1 | 1×7 vertical female socket 2.54 mm, pin order verified against actual MAX98357A module |
| J8–J9 | 2 optional | I2C/servo THT headers, DNP unless selected; shared GPIO20 |
| J10 | 1 optional | JST-PH B6B-PH-K-S 6-pin vertical THT, 2.00 mm; PHR-6 pigtail; DNP unless mic profile |
| Plug-in amplifier | 1 optional | MAX98357A preassembled standard I2S module, matching male pin strip, retained in J7; external rated speaker |
| External microphone | 1 optional | INMP441 I2S 3.3 V breakout on short six-wire harness (J10) |
| R_LED_SER | 2 | 330 Ω axial 1/4 W |
| R_LED_PULL | 2 | 10 kΩ axial 1/4 W |
| R_ULN_PULL | 2 | 10 kΩ axial 1/4 W |
| R_SW_PULL / R_SW_SER | 0 baseline | GPIO4 internal pull-up, direct switch wiring; optional DNP noise-remediation network only after testing |
| R_MIC_SD | 1 optional | 100 kΩ axial 1/4 W, only when J10 mic profile populated |
| R_I2S_SER | 3 | Optional 22–47 Ω axial or 0 Ω links; evaluate edge quality |
| R_I2C_PULL | 2 | Optional 4.7 kΩ axial |
| R_SERVO_SER | 1 | Optional 100–220 Ω axial |
| C_5V_BULK | 1 | 470 µF, 10/16 V radial electrolytic |
| C_MCU_BULK | 1 | 100 µF, 10/16 V electrolytic |
| C_LED_BULK | 2 | 470 µF, 10/16 V optional electrolytics |
| C_LOAD_BULK | 1 | 100 µF, 10/16 V optional |
| C_AUDIO_BULK | 1 | 220–470 µF, 10/16 V optional |
| C_SERVO_BULK | 1 | 470–1000 µF, 10/16 V optional |
| C_5V, C_MCU, C_HCT, C_LED1/2, C_LOAD, C_AUDIO | 7 | 100 nF radial ceramic; 25–50 V rating suitable |
| C_MIC | 1 optional | 100 nF radial ceramic, populate only if J10 fitted, confirm local mic bypass |
| F1 | 1 | THT input fuse/protection sized to actual supply, harness, inrush |
| Reverse protection | 1 set | Verified low-loss THT solution or approved keyed protected upstream harness |
| D_FLYBACK | 2 | Optional THT diode footprints, exact parts selected per load |
| Service link | 1 | Removable MCU power disconnect sized for measured controller peak |
| Test points | As needed | 5 V, GND, 3V3, LED inputs/outputs, ULN input/sink outputs |
| Mounting hardware | As needed | Insulating edge supports or NPTH holes, nylon screws, plastic module clip, strain relief; avoid metal near antenna |
| USB service extension | 1 optional | Slim short USB-C male-to-female data-capable lead with selected panel insert; exact form factor verified |

### Procurement

Retain the same HCT part already identified in the parent design:

- [Robu.in — TI SN74HCT125N DIP-14](https://robu.in/product/sn74hct125n-texas-instruments-buffer-74hct125-4-5-v-to-5-5-v-dip-14/)

Suggested additional domestic sourcing examples (confirm live stock and ETA separately):

- [Spectra — JST-PH B2B-PH-K-S 2-pin](https://spectra.in/jst-b2b-ph-k-s-ph-series-2-pin-2mm-pitch-relimate-male-straight-connector)
- [Spectra — JST-PH B6B-PH-K-S 6-pin](https://spectra.in/jst-b6b-ph-k-s-ph-series-6-pin-2mm-pitch-relimate-male-straight-connector)
- [Spectra — matching PHR-6 housing](https://spectra.in/jst-phr-6-ph-series-6-pin-2-0-mm-pitch-disconnectable-crimp-style-housing-connectors)
- [Probots — candidate MAX98357 breakout](https://probots.co.in/max98357-i2s-3w-class-d-amplifier-module-for-raspberry-pi-esp32.html) (confirm A variant and actual pin order)
- [Robu — INMP441 I2S mic breakout](https://robu.in/product/inmp441-mems-high-precision-omnidirectional-microphone-module-i2s/)

Source the SuperMini, exact ULN2803A DIP-18, terminals, sockets, passives and protection from Indian B2C suppliers such as Robu, Robocraze, Probots, Thingbits or other reliable sources. Do not treat an online listing as stock confirmation. Verify actual package, dimensions, manufacturer, stock and delivery time to destination. Make a procurement CSV with part number, supplier URL, quantity, cost, stock/ETA and date. Target delivery within seven calendar days; flag imported long-lead-time alternatives. No live price/availability or delivery guarantee is made here.

## 9. KiCad implementation

### 9.1 Schematic

Create a small top-level schematic with clearly grouped blocks:

1. Single 5 V input, protection, supply capacitors, service link.
2. SuperMini, GPIO mapping, external switch.
3. HCT and two NeoPixel outputs.
4. ULN and two grouped low-side load connectors.
5. Dedicated plug-in I2S amplifier socket, optional J10 mic and exclusive I2C/servo/mic population options.

Use one +5V_BUS and GND; use +3V3 only for MCU low-current logic/mic expansion. Use distinct signal names from sections 4–6. PWR_FLAG only at genuine driven supply nets; mark unused outputs and pads NC. Ensure multi-unit HCT power pins are connected and unused inputs are not floating. No 11.1 V or VLOAD selector symbols/footprints/net labels should remain from the parent version.

### 9.2 Footprints

- U1: custom/verified **ESP32-C3 SuperMini 2 × 8 header footprint**. Measure the actual board's 2.54 mm pad pitch, row spacing, overall outline, USB-C protrusion, antenna position, buttons and installed height. Do not confuse it with the similarly named ESP32-S3/C3 Zero/other modules.
- Common 16-pad SuperMini layouts have two rows (5V, GND, 3V3, 4, 3, 2, 1, 0 and 5, 6, 7, 8, 9, 10, 20, 21, from the USB end along each row). Confirm orientation, which is left/right from the component side and exact variant; physically test a 1:1 printed footprint before release.
- U2: Package_DIP:DIP-14_W7.62mm or socket-compatible equivalent.
- U3: Package_DIP:DIP-18_W7.62mm or socket-compatible equivalent.
- J6: `Connector_JST:JST_PH_B2B-PH-K_1x02_P2.00mm_Vertical`; J10: `Connector_JST:JST_PH_B6B-PH-K_1x06_P2.00mm_Vertical`. Check installed KiCad library, plug clearance and exact parts. J7: 1×7 2.54 mm vertical pin socket (e.g. `Connector_PinSocket_2.54mm:PinSocket_1x07_P2.54mm_Vertical` in KiCad 10; confirm library naming on installed version), actual breakout outline and speaker connector overhang.
- Screw terminal pitch/body/drill and wire-entry direction must match actual purchased parts. Leave adjustment-tool access. Use sockets matching IC lead and pad specifications.
- Radial/axial lead spacing must match selected through-hole parts. Include polarity, IC notch, module USB orientation and connector pin labels on silkscreen.

### 9.3 PCB layout and mechanical

- Begin with about 80 × 60 mm, two-layer FR-4, 1.6 mm, 1 oz copper. This provisional enlargement accounts for the plug-in amp, optional mic, screw-terminal bodies, RF clearance and service/wire corridor; reduce only after a 1:1 placement check. Do not compromise safe wiring or radio clearance.
- Place SuperMini at an isolated outer corner, antenna facing outward and preferably overhanging carrier edge with feed close to edge. If not possible, use edge cutout and all-layer antenna keepout (no carrier copper, traces, vias or other components). Reserve **at least 15 mm nominal clearance from actual antenna boundary to external wires, amplifier, terminal metal, power bank, speaker magnet/frame, metal screws, and enclosure metal/foil**, above/below and outside the board. This is a target derived from Espressif module placement guidance; verify actual SuperMini antenna geometry, do not remove the module's own antenna/ground circuitry. Maintain continuous ground and stitching elsewhere. Ensure required module socket pads fit using the real antenna/feed location; reposition/resize instead of violating antenna clearances.
- Position USB-C pointing toward the non-RF service bay. Keep a straight unobstructed plug path and BOOT/RESET access; no high components, harnesses or screws in that path. USB cable and all external wires exit away from antenna.
- Group 5 V terminal/fuse/protection/reservoir together at the cable/power end. Put two LED screw terminals together, paired load terminals away from data paths, J6/J10 JST connectors accessible from a safe non-antenna edge. Put socketed amp on far side with speaker output facing wiring edge. Leave screwdriver access and wire bend/strain relief.
- Place the HCT decoupler as close to pin 14/7 as practical. Keep data paths short and referenced to continuous ground. Keep LED data, I2S clocks/data and switch lines away from coil switching nets. Maintain I2S return path continuity, place audio supply bypass near J7, and keep speaker wiring away from antenna and logic.
- Route the four collectors in each group with short, comparable copper connections; keep COM and GND return paths robust.
- Use a continuous bottom ground plane with useful top pours outside RF keepout; high-current paths must not traverse skinny ground bridges near logic. Use adequate via count and appropriate copper/thermal pad connections.
- Starting trace/pour targets: 3–5 mm wide on main 2 A distribution paths where possible, 0.25–0.40 mm for signals. These are layout starting points only. Use IPC-2152-informed thermal/voltage-drop assessment and validate neck-downs, pads, fuse, via count, connectors and actual copper weight. Include shared return current.
- Provide insulated mounting (bare edge support areas or NPTH holes), nylon hardware and access for strain relief. No metal fastener/insert in the antenna zone; avoid exposed solder joints against skin or conductive prop material.
- Silkscreen: **5V ONLY**, GND, LED1/2 DATA, switched negative OUT1/2, switch input, GPIO/expansion labels, orientation. Do not label ULN channels as 2 A rated. Mark optional alternate connector footprints.
- Keep IC sockets, MCU and amplifier removable; allow realistic vertical stack including plug/socket bodies, bulk caps, terminals, wire bend radius and tool access.

### 9.4 Matched 3D-print enclosure and USB-C access plan

Replicate the small voice-changer enclosure concept, **not its exact STL geometry**. Initial body envelope around **92 × 84 × 35 mm** for the tentative 80 × 60 × 1.6 mm carrier. This is not a routed fit-checked case. Start with side walls ~1.8–2.0 mm, floor 2 mm, removable lid 2.2 mm, 3 mm solder-tail clearance; adjust after measuring socketed modules, fuse, capacitor and terminals. Above-PCB height at 35 mm body is ~26.2 mm before local lid features; reserve at least 2 mm service/fit margin and increase height as needed for connectors and wires.

- Two-piece plain unfilled PETG tray/lid, 0.4 mm nozzle, 0.2 mm layers, ~4 walls, 15–25% infill as initial print profile. Use insulated edge retention or nylon standoffs and printed amplifier support; avoid interference with THT protrusions. Removable lid for access to DIP sockets, MCU, BOOT/RESET, fuse, JP1 and terminal screws.
- Reserve an external USB-C service opening at the non-antenna end (use the small enclosure's ~20 mm wide opening and ~17 × 34 × 14 mm clear plug corridor as starting values only). Align with physical port, allow insertion, bend radius and cable strain relief; short data-capable extension to a replaceable nylon/plastic panel insert if receptacle is recessed. Do not select panel-hole spacing until the exact extension is purchased. Opening is mechanical access only: preserve safe programming procedure in 3.4. If default module removal is needed, provide unobstructed removal; only support external in-circuit USB after validated electrical isolation.
- Separate cable exits for LED1/2, OUT1/2, 5V input, SW, optional MIC, SPK and USB; size notches for actual plug/ferrule/wire bodies. Screwdriver clearance from open lid and connector unplug path mandatory. Route/anchor harnesses so none cross the antenna or USB corridor during movement; tie down with nylon cable ties, pair power with ground and twist speaker pair.
- Keep the antenna-facing region plain, thin nonmetallic plastic. No conductive filament, metallic foil/paint, nearby coil, speaker magnet, metal screws or power bank in RF clearance. Case in costume must maintain clearance outside shell as well. Avoid mounting against skin or metal-backed armour; verify actual installed Wi-Fi.
- Optional ventilation away from antenna over amplifier/ULN and power section; verify sustained combined load temperatures, enclosure touch temperature and supply sag. Keep splash/sweat out; the case is not waterproof. Allow nonconductive strap/pad/Velcro mounting outside RF zone.
- Create separate parametric STEP and STL tray/lid based on the *routed* PCB plus actual module/plug volumes. Use 1:1 assembly collision checks and test-fit prints before final release; do not reuse the 66 × 58 × 28 mm voice-changer case directly.

Conceptual plan (not scaled):

```text
     QUIET RF END: antenna overhang / clear nonmetallic region
     +---------------------------------------------------------+
     | [C3 antenna]   keepout              [HCT]    LED1/2     |
     | [C3 socket]     15 mm                [ULN]    OUT1/2     |
     |  USB faces v                 [MAX98357A]    SPK exit --> |
     |  clear USB corridor    J6 SW  J10 MIC   5V/F1/bulk      |
     +---USB access-----------cable exits away from antenna----+
```

Dimensions, module pinout, thermal performance, cable geometry and antenna spacing are verification gates, not guaranteed physical layout.

## 10. Firmware contract

- Use an explicit ESP32-C3 board definition and the assigned GPIO constants. Do not reuse the parent DOIT pin map.
- Configure GPIO0/1 load outputs LOW and GPIO3/10 data LOW early; verify real reset/boot behavior with an oscilloscope. External pull-downs are not a substitute for state validation.
- Configure GPIO4 as input with internal pull-up (`pinMode(4, INPUT_PULLUP)` or ESP-IDF equivalent) and 20–50 ms software debounce. Maintained toggle closed LOW = run, released/open HIGH = stop, disconnected = OFF. Default OFF until switch is read and configuration ready.
- The C3 provides two RMT TX channels; select a supported ESP-IDF LED-strip/RMT or Arduino-compatible backend and verify two independent strips under active Wi-Fi. Do not assume parallel timing or a library's classic-ESP32 implementation applies.
- Implement separate pixel counts and brightness, global measured supply-current budgeting and safe startup defaults.
- Clear LEDs and de-energize both ULN outputs on stop, fault and watchdog/reset where physically possible; validate physical outputs. Keep accessory outputs disabled until explicitly configured.
- Configure I2S standard transmit on GPIO5/6/7, no MCLK. Start with silence and ramp audio; mute/stop safely. If optional J10 mic profile selected, allocate standard full duplex, GPIO20 RX and matched BCLK/WS/slots; keep UART0 off that pin and J8/J9 disabled. Otherwise optional I2C uses GPIO20/21 OR direct servo reuses GPIO20, not simultaneous. Match firmware to exclusive hardware profile, and validate UART0 boot behavior before connecting expansion. Test concurrent Wi-Fi/RMT/I2S and avoid audio buffer underruns; keep output safety logic responsive regardless of network/audio activity.
- Provide simple bring-up firmware: sweep LED1/LED2 separately at low brightness, switch OUT1/OUT2 one at a time, report switch, play a short test tone over I2S, test optional I2C and test servo only after safe current/boot verification.

## 11. Validation and fabrication gates

### Before fabrication

- [ ] Physical SuperMini exact variant, row spacing, orientation, antenna keepout, USB behavior and 1:1 fit verified.
- [ ] Pin map reviewed against actual board and Espressif boot-strapping restrictions.
- [ ] One single 5 V rail; no legacy high-voltage net or rail selector.
- [ ] HCT pinout, OE wiring, decoupling and grounded spare inputs verified.
- [ ] ULN input and collector grouping (4+4), GND/COM, flyback paths verified.
- [ ] Actual source/harness limits, aggregate current and thermal calculations reviewed.
- [ ] Maintained switch semantics, GPIO4 internal pull-up, JST-PH keying/order and intended coil/module parameters confirmed.
- [ ] Exact plug-in MAX98357A outline/pin order and onboard GAIN/SD defaults verified. Confirm J10 mic pinout/3V3 and mutually exclusive AUX20 population if selected.
- [ ] RF-aware 1:1 placement: antenna overhang/edge cutout, all-layer keepout, 15 mm clearance target, cable-exit direction and USB plug corridor.
- [ ] Matched enclosure CAD, component and cable clearance, fuse/terminal/module removal, insulation and strain relief checked.
- [ ] Protection components rated and verified for normal operation, fault and inrush.
- [ ] Procurement confirmed (THT, exact dimensions, availability and lead time).
- [ ] KiCad ERC/DRC clean; intentional exceptions documented; review Gerbers, drills, 3D/mechanical model.

### Bench bring-up (not worn)

1. Inspect solder joints/polarity; check continuity and resistance +5V to GND without modules fitted.
2. Apply current-limited regulated 5 V bench supply, verify protection, correct rails and no shorts.
3. Fit MCU/HCT/ULN with supply OFF. Verify 5 V/3.3 V rails, Wi-Fi and reset behavior. Check no boot pulses on GPIO0/1 or unexpected actuation.
4. Scope both NeoPixel signals at GPIO, HCT and first pixel. Check pulse width, voltage, rise/fall, signal return and worst intended harness with Wi-Fi active.
5. Test one strip, then two; increase measured load to configured limit. Test voltage sag, power-bank startup/inrush, idle shutdown, brownout and restart.
6. Test ULN with small resistive loads, then intended 5 V coils or SSR input. Confirm loaded GPIO HIGH, current, Darlington drop, flyback transient, pull-in/hold and off state. Test both groups simultaneously from low current up to the proposed 200 mA/group initial target if thermally acceptable.
7. Run sustained worst-case permitted simultaneous load at expected enclosure ambient. Record temperatures, voltage drop, current, estimated junction margin and final permitted current. Do not extrapolate 2 A from four parallel stages.
8. Test the switch, unplugged switch, reset, loss of power and safe programming procedure. Check no USB or signal backfeed in any supported mode.
9. Test I2S at low volume first: check BCLK/WS/DOUT, correct speaker wiring, startup/stop transients, supply sag and amplifier current. Run playback alongside Wi-Fi, LEDs and ULN loads. Test optional I2C or servo separately; verify boot activity, bus contention and stall current/boot position. If using mic profile, test signed audio capture, feedback, voice processing latency, I2S clocks and CPU utilization with Wi-Fi/RMT/ULN active.
10. Check final enclosure, cable restraints, USB service, fuse/tool access, physical power disconnect, and touch temperatures before wearable operation. Compare bare-board versus final-case Wi-Fi RSSI, throughput, range and link stability under maximum permitted simultaneous LED/ULN/audio activity; verify antenna clearance even when costume moves.

Acceptance requires stable two-strip operation, two independent validated switched load outputs, documented safe maximum currents, no reset-induced load actuation, no unintended power feed, and acceptable wiring/thermal/mechanical behavior. Update this handoff and PCB rating after actual prototype measurements.

## 12. Deliverables for design agent

Create a separate KiCad project/repository or variant folder, keeping the parent DOIT board unchanged.

```text
cosplay-controller-c3/
  README.md
  docs/
    design-handoff.md
    decisions.md
    pin-map.md
    power-budget.md
    bringup-checklist.md
    enclosure-plan.md
  mechanical/
    tray.step
    lid.step
    tray.stl
    lid.stl
    enclosure-generator/
  hardware/
    cosplay-controller-c3.kicad_pro
    cosplay-controller-c3.kicad_sch
    cosplay-controller-c3.kicad_pcb
    symbols/
    footprints/
    sym-lib-table
    fp-lib-table
  firmware/
    bringup/
  manufacturing/
    schematic.pdf
    bom.csv
    gerbers.zip
    drill files
    assembly-view.pdf
    erc-report.txt
    drc-report.txt
```

Keep custom library paths project-relative. Review schematic, power/thermal estimates, source parts and actual module fit before layout and fabrication. Manufacture only after documented review. Provide editable source, not only Gerbers.

## 13. Questions to resolve before fabrication

1. Which physical SuperMini variant is available? Verify actual pinout/measurements and USB-VBUS isolation.
2. What is the rated 5 V bank current and cable rating? Are both LED strips ever expected to approach 2 A simultaneously? If yes, the single 2 A input design will need revision.
3. What are the actual 5 V relay-coil/SSR input currents, minimum operating voltage and expected duty cycle? Validate the group current target from section 6.
4. Confirm the maintained logic run/stop switch and whether an additional upstream physical disconnect is required. Do not treat the logic input as a power switch.
5. What are strip types, total pixel counts and longest wiring harness?
6. What maximum board footprint/height and enclosure ambient are expected?
7. Is live in-circuit USB programming essential, or is an accessible port plus removable module for safe service sufficient? Select actual data-capable extension if needed.
8. Which I2S amplifier/speaker impedance, output power and intended volume are required? Is hardware muting needed? Should the remaining GPIO20/21 be used for optional INMP441 voice capture, I2C or direct servo PWM? Select exactly one expansion profile.
9. What’s the actual module/socket height, connector body and cable bend? Confirm final carrier outline and matching enclosure after a populated 1:1 fit.

## 14. References

- Parent brief: Cosplay_Controller_PCB_Handoff.md (original DOIT version).
- Related smaller variant: ESP32_C3_Voice_Changer_Handoff.md (Rev 0.6), ESP32_C3_Voice_Changer_Enclosure_Plan.md (v0.2). Design decisions transferred, but not the pinout or physical enclosure size.
- Espressif antenna placement/PCB layout: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html
- INMP441 datasheet: https://invensense.tdk.com/wp-content/uploads/2015/02/INMP441.pdf
- Espressif ESP32-C3 datasheet: https://documentation.espressif.com/esp32-c3_datasheet_en.pdf
- Espressif C3 hardware schematic checklist: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/schematic-checklist.html
- Representative common SuperMini header mapping (not proof of exact hardware variant): https://nuttx.incubator.apache.org/docs/latest/platforms/risc-v/esp32c3/boards/esp32c3-supermini/index.html
- Arduino-ESP32 RMT channel capabilities: https://docs.espressif.com/projects/arduino-esp32/en/latest/libraries/rmt.html
- ESP-IDF C3 RMT driver: https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-reference/peripherals/rmt.html
- ESP-IDF C3 I2S driver: https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-reference/peripherals/i2s.html
- Analog Devices MAX98357A/MAX98357B datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/max98357a-max98357b.pdf
- TI SN74HCT125 datasheet: https://www.ti.com/lit/ds/symlink/sn74hct125.pdf
- ST ULN2803A datasheet: https://www.st.com/resource/en/datasheet/uln2803a.pdf
- Adafruit NeoPixel best practices: https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices
- Adafruit NeoPixel powering: https://learn.adafruit.com/adafruit-neopixel-uberguide/powering-neopixels

**End of handoff.**
