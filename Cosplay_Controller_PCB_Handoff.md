# ESP32 Universal Cosplay Prop Controller — PCB Design Handoff

**Revision:** 0.1 (design brief, not fabrication release)  
**Date:** 25 December 2026  
**Target CAD:** KiCad, current installed stable version  
**Target assembly:** Hand soldered, through-hole carrier PCB with removable development board  
**Purpose:** Reusable low-voltage controller for wearable cosplay lighting, relays, accessories and future motion/audio.

## 1. Objective and scope

Build a compact, robust, serviceable carrier PCB around the classic **DOIT ESP32 DEVKIT V1 (ESP-WROOM-32, assumed 30-pin variant)**. It should accept a USB power bank's regulated 5 V output, optionally accept a separate high-power battery rail, and provide:

- Four independently controlled 5 V WS2812B/NeoPixel strip interfaces.
- One **SN74HCT125N** quad non-inverting buffer, converting the four ESP32 data signals from 3.3 V to approximately 5 V.
- One **ULN2803A DIP-18**, with adjacent channels paired to make four independent low-side load outputs.
- A common ground and electrically separate positive 5 V and nominal 11.1 V rails.
- An external maintained on/off toggle switch interface.
- Future servo, audio, I2C and spare GPIO expansion.
- Primarily screw terminals for external wiring, socketed ICs and female headers for the ESP32.
- Parts obtainable from Indian retail electronics suppliers, targeting delivery within seven calendar days.

This is a design handoff for the person/agent producing the KiCad project, not a completed schematic, routed PCB, verified shopping cart or safety certification. Do not order fabrication until the release checklist is met.

## 2. Requirements versus proposed defaults

| Item | Status | Requirement / design decision |
|---|---|---|
| MCU | Confirmed | DOIT ESP32 DEVKIT V1; retain onboard Wi-Fi/BLE and USB programming |
| Module variant | Verify | Assume 30-pin ESP-WROOM-32; physically measure exact board before footprint release |
| LED driver | Confirmed | SN74HCT125N, DIP-14, one IC for four strips |
| Buffer enables | Confirmed | All active-low OE pins permanently tied to GND; no separate NPN or GPIO enable |
| Load driver | Confirmed | One ULN2803A, four pairs of parallel channels |
| Supplies | Confirmed | Regulated 5 V, nominal 11.1 V, shared GND |
| Current | Confirmed ceiling | 2 A absolute operating ceiling per external power/load connector; not a ULN2803A rating |
| External connectors | Confirmed | Primarily screw terminals; optional JST-XH footprint/adapter for low-current remote switch only |
| Component style | Confirmed | Through-hole carrier parts, removable preassembled ESP32 development module |
| Procurement | Confirmed | India B2C sources; verify exact part, stock and destination-specific ETA before ordering |
| Switch operation | Proposed | GPIO-monitored maintained switch, default OFF; actual power isolation requires upstream rated switches |
| Output voltage | Proposed | All four ULN channels share one selected 5 V or high-power coil rail |
| Dimensions | Proposed | Aim for about 85 × 65 mm initially; adjust for parts, wire access and mounting enclosure |
| Power budget | Proposed | Single 5 V and single high-power input, each limited to 2 A total including attached loads |
| Firmware | Proposed | ESP32 Arduino or ESP-IDF; custom firmware handles outputs and current budget |

## 3. System architecture

```text
USB POWER BANK (5 V regulated)             3S BATTERY / EXTERNAL DC SOURCE
          |                                  (11.1 V nominal; up to 12.6 V)
       J1 5V IN                                        |
       F1 / protection                              J2 HV IN
          |                                         F2 / protection
       +5V_BUS -------------------+                   |
          |                       |                 VHIGH_BUS
          |                       |                   |
    ESP32 VIN (5V)          SN74HCT125N                |
    via service link         4 data buffers            |
          |                       |                    |
    3.3V GPIO x4 ----------> 330R x4                   |
          |                       |                    |
          |              LED1–4 screw terminals        |
          |                +5V / DATA / GND            |
          |                                            |
    3.3V GPIO x4 ----> ULN2803A paired outputs          |
                          |        COM <---- VLOAD ----+
                          |               selected from +5V_BUS
                          |               OR VHIGH_BUS (never both)
                          |
                OUT1–4 screw terminals
                  VLOAD / switched negative

    GPIO switch input; I2C; servo signal; audio; spare GPIO
    All circuits share GND. No direct connection between the positive rails.
```

Do not route LED load current through the ESP32 module's USB connector, VIN pin, regulator, or the HCT buffer. Do not use ULN outputs to switch the NeoPixel strips.

## 4. Power and protection

### 4.1 5 V domain

- J1: two-position 5.08 mm screw terminal, labelled **5V IN / GND**. Power bank supplies regulated 5 V via a suitably rated USB-to-bare-wire lead; no QC/PD voltage negotiation or raw USB-C receptacle is required in Rev A.
- F1: serviceable through-hole fuse/holder or suitably rated resettable protection, selected for the supply, harness, connector and ambient temperature. Target no more than 2 A permitted system load at J1; account for fuse time-current behavior (a fuse is not a precision current limiter).
- Provide reverse-polarity protection on the wiring input, preferably a properly rated through-hole low-loss MOSFET solution or a keyed/verified harness with upstream protection if low-loss protection cannot be sourced. Review body diode orientation, gate limits, thermal loss and reverse/backfeed behavior. Do not blindly use a series diode that reduces a weak 5 V rail below the HCT's 4.5 V operating minimum.
- Keep the main 5 V bus within the HCT operating range (4.5–5.5 V) and the LED strip's specific rated supply range, including startup, cable loss, ripple and load steps. Target a stable 5 V at the strips and buffer.
- Feed the ESP32 VIN/5V header from this 5 V bus through a removable service link rated for controller current. Verify the module accepts regulated 5 V at VIN. Reserve at least 0.5 A for the ESP32 and control circuitry as an initial budget, then measure Wi-Fi current peaks.
- Bulk capacitor at protected 5 V entry: initial 470 µF, 10 V or 16 V, low-ESR electrolytic, plus 100 nF ceramic.
- ESP32 VIN local: 100 µF / 10 V or higher plus 100 nF ceramic.
- Place per-LED branch bulk capacitor footprints (initial 470 µF / 10 V or 16 V). Fit as needed; also provide 100 nF local supply bypass at each connector. For long leads, put bulk capacitance at the strip input itself, typically 500–1000 µF per strip as appropriate. Do not automatically populate every bulk capacitor at once: power bank startup/inrush and protection must be tested.
- Optional independent branch fuse footprints F3–F6; size to the actual strip/harness. They supplement, not replace, input protection.
- All capacitors must have correct voltage rating, polarity and ripple-current rating. Fit selected real part dimensions.

### 4.2 High-power domain

- J2: two-position 5.08 mm screw terminal, label **HV IN / GND — 3S MAX 12.6V**.
- Assumption: nominal 11.1 V is from a standard 3S lithium pack (12.6 V fully charged); if a different supply chemistry is used, update the operating range and protection.
- F2: DC-rated fuse with interrupt rating appropriate to the actual source's possible short-circuit current; locate a suitable fuse close to the battery as well. Do not rely on a PCB fuse alone to protect upstream wiring.
- Use a protected battery pack or an appropriate BMS, correct charger and low-voltage cutoff. No battery charging is performed on this PCB.
- Reverse-polarity protection provision; select appropriately rated through-hole components. The parts must be suitable for 12.6 V plus credible transients; verify the MOSFET gate limit if used.
- Input reservoir: 220–470 µF / 25 V minimum, plus 100 nF ceramic (25 V or higher). Fit a TVS footprint only after choosing working standoff/clamp voltage compatible with the supply, fuse and attached loads; do not specify an arbitrary TVS.
- **Never feed VHIGH into ESP32 VIN, 3V3, HCT VCC or 5 V NeoPixels.** Do not parallel the positive rails.
- 5 V source and high-power source must be compatible with common-ground operation. An output powered by VHIGH is not voltage-regulated at 11.1 V.

### 4.3 Current budget and distribution

2 A per connector is a wiring/interface ceiling, **not** an assurance that all outputs can simultaneously deliver 2 A.

Rev A conservative assumption: J1 and J2 are each limited to 2 A aggregate (or the supply's lower nameplate limit). In particular:

```text
I_LED1 + I_LED2 + I_LED3 + I_LED4 + I_ESP32
+ I_5V_accessories + I_5V_coils <= min(I_bank_rated, 2 A)
I_HV_accessories + I_HV_coils <= min(I_HV_source_rated, 2 A)
```

A 2 A power-bank input and a 0.5 A controller allowance leave about 1.5 A for LEDs and other 5 V loads. At a conservative 60 mA per RGB pixel on full white, that is about 25 pixels at unrestricted full white in total (actual strip current varies; verify vendor spec and measurements). Larger populations require brightness/current limiting or additional correctly isolated feeds. Set firmware caps below the supply limit; measure real consumption. Firmware limits are not substitutes for hardware wiring protection.

Four 2 A LED branches would require up to 8 A, plus controller overhead. This is **not** supported by the baseline single 2 A input. A future high-current revision must either use separate fused input zones with positive rails isolated from one another, or receive explicit approval for a higher-current input connector, supply and upgraded copper/protection. Do not connect multiple independent power banks in parallel.

Power banks may auto-off at low idle current or trip on capacitor inrush. Test the actual bank in idle, animation and startup conditions. Do not add a permanently wasting keep-alive load until a measured need exists.

### 4.4 USB service and sequencing

The target DOIT board has clone-dependent USB/VIN protection. Inspect its schematic/actual board; do not assume diode isolation or safe simultaneous USB and VIN power.

Rev A fallback service workflow: disconnect both external supplies, remove the ESP32 module from its sockets and program it over USB, then refit with power off. The service link allows VIN isolation for troubleshooting, but opening it alone does **not** make USB-powered in-circuit operation safe.

If in-circuit programming is required, design and verify a positive-power isolation/selection arrangement. Preserve a common signal ground, prevent PC USB backfeed, and ensure the HCT is powered when ESP32 data outputs are active. Do not allow an externally powered ESP32 to drive an unpowered HCT, or the HCT to drive unpowered strips. HCT inputs have clamps and do not guarantee powered-off isolation. Keep LED connector power and signals in the same power domain; disable data before disconnecting a strip's power, and fix any branch-power fault before re-enabling. Test any data-only USB programming cable arrangement for enumeration and correct interface power.

## 5. Proposed GPIO map

This allocation is a proposal for a **classic ESP-WROOM-32** board, not ESP32-S3/C3/WROVER. Use GPIO numbers in firmware, not header position numbers. The classic ESP32 has flexible peripheral routing.

| Function | ESP32 GPIO | Net name | Comments |
|---|---:|---|---|
| LED strip 1 | 16 | LED1_3V3 | HCT input 1 |
| LED strip 2 | 17 | LED2_3V3 | HCT input 2 |
| LED strip 3 | 18 | LED3_3V3 | HCT input 3 |
| LED strip 4 | 19 | LED4_3V3 | HCT input 4 |
| Low-side output 1 | 25 | OUT1_CTL | ULN inputs 1 + 2 |
| Low-side output 2 | 26 | OUT2_CTL | ULN inputs 3 + 4 |
| Low-side output 3 | 27 | OUT3_CTL | ULN inputs 5 + 6 |
| Low-side output 4 | 33 | OUT4_CTL | ULN inputs 7 + 8 |
| External switch | 34 | SWITCH_N | Input-only; external pull-up mandatory |
| Servo PWM | 32 | SERVO_PWM | 3.3 V signal |
| I2C SDA | 21 | I2C_SDA | 3.3 V logic |
| I2C SCL | 22 | I2C_SCL | 3.3 V logic |
| Audio I2S BCLK | 14 | AUDIO_BCLK | Proposed assignment |
| Audio I2S LRCLK/WS | 13 | AUDIO_WS | Proposed assignment |
| Audio I2S data out | 23 | AUDIO_DOUT | Proposed assignment |
| Spare GPIO | 4 | GPIO4_AUX | Available output/input |
| Spare input/ADC1 | 35 | GPIO35_AUX | Input-only |
| Spare input/ADC1 | 36 | GPIO36_AUX | VP, input-only |
| Spare input/ADC1 | 39 | GPIO39_AUX | VN, input-only |
| USB programming/debug | 1, 3 | UART0_TX/RX | Reserve; do not attach permanent loads |
| Boot straps | 0, 2, 5, 12, 15 | RESERVED | Avoid external loads; not all exposed on module |

Do not use GPIO6–11 (flash interface). GPIO34/35/36/39 do not provide internal pull-ups/pull-downs. Keep EN and BOOT accessible. GPIO16/17 are appropriate for the assumed WROOM module; verify if the actual board uses PSRAM. Use ADC1 for analog measurements while Wi-Fi is active. Route unused pads only if useful, not by default.

Before PCB layout, cross-check each module pin against the actual silkscreen, continuity, header order, row spacing, pitch, board outline and USB connector. A 30-pin clone and a 38-pin DevKitC are not interchangeable.

## 6. NeoPixel interface schematic

### 6.1 U2: SN74HCT125N

- Exact procurement choice: **Texas Instruments SN74HCT125N**, PDIP-14, 7.62 mm row spacing. Alternative SN74AHCT125N (if available) is pin-compatible. Do not substitute plain 74HC125 merely because it is pin-compatible: its CMOS input HIGH threshold at a 5 V supply is not guaranteed compatible with 3.3 V ESP32 logic.
- HCT accepts TTL-compatible inputs: guaranteed HIGH from 2.0 V, LOW up to 0.8 V over recommended VCC 4.5–5.5 V. Non-inverting outputs are driven from the 5 V rail. Its switching speed is adequate for typical 800 kHz addressable LED signals, subject to harness/strip verification.

| Function | U2 pin(s) | Wiring |
|---|---|---|
| VCC | 14 | +5V_BUS |
| GND | 7 | GND |
| 1OE, 2OE, 3OE, 4OE (active LOW) | 1, 4, 10, 13 | Directly to GND (all enabled permanently) |
| 1A / 1Y | 2 / 3 | LED1_3V3 / LED1_BUF |
| 2A / 2Y | 5 / 6 | LED2_3V3 / LED2_BUF |
| 3A / 3Y | 9 / 8 | LED3_3V3 / LED3_BUF |
| 4A / 4Y | 12 / 11 | LED4_3V3 / LED4_BUF |

For each of the four channels:

```text
ESP32 GPIO ----+---- HCT A   HCT Y ---- 330R ---- LEDx_DATA ---- strip DIN
               |
              10k
               |
              GND

+5V_BUS ---- optional branch fuse ---- LEDx terminal +5V
GND ---------------------------------- LEDx terminal GND
```

- R1–R4: 10 kΩ input pull-down resistors, keep each buffer input LOW during boot/reset.
- R5–R8: 330 Ω series output resistors, 1/4 W axial. Provide a footprint near each data connector. For a longer harness, evaluate at the receiving end/first pixel; use the effective series resistance arrangement established by scope testing, not arbitrary duplicate values. Avoid routing data without a close ground return.
- C_HCT: 100 nF ceramic directly between pins 14 and 7, shortest practical loop. Optional local 1–10 µF reservoir if useful.
- Do not add arbitrary shunt capacitors on NeoPixel data lines; they can degrade the timing edges. Use supply decoupling and series damping instead.
- No extra NPN or active OE gating in this revision.

### 6.2 LED connectors

J3–J6: three-position screw terminals, labelled **5V | DATA | GND**, identical order on every output. These are four independently controlled outputs, not one split/duplicated signal.

- Verify first pixel DIN direction before connecting.
- Do not hot-plug under normal use; ground first when controlled connection is unavoidable.
- Use appropriately sized stranded wire/ferrules for power; run data and ground together, keep first-pixel cable short, and test longest intended harness.
- Never route connector load power through HCT pins.
- HCT low-current signal output is not a power driver.

## 7. Four low-side load outputs

### 7.1 U3: ULN2803A

Use a DIP-18 ULN2803A (e.g. STMicroelectronics), with paired adjacent Darlingtons. This is an open-collector **current sink**, not a source, not an H-bridge and not a dry relay contact. A HIGH control signal energizes the load; LOW turns it off.

| Output | ESP32 GPIO | U3 inputs tied together | U3 collectors tied together | Net |
|---|---:|---|---|---|
| 1 | 25 | 1, 2 | 18, 17 | SW1_N |
| 2 | 26 | 3, 4 | 16, 15 | SW2_N |
| 3 | 27 | 5, 6 | 14, 13 | SW3_N |
| 4 | 33 | 7, 8 | 12, 11 | SW4_N |

- U3 pin 9: GND, connect directly to low-impedance power ground.
- U3 pin 10 (COM): common cathode of internal suppression diodes, connects to VLOAD, not directly to GND and not to the logic supply unless VLOAD is 5 V.
- 10 kΩ pull-down per paired control net to prevent accidental turn-on when ESP32 pins float. No external base resistors required for typical ULN2803A usage; each internal input already has its own resistor.
- Check actual ULN input current and ESP32 output voltage under the paired load; validate 3.3 V drive at chosen current. ST's datasheet quotes 2.4 V input at 200 mA per transistor with VCE = 2 V, but higher currents require more input voltage. Do not infer saturation from that test alone.
- Keep paired collector paths short and similar in resistance; actual current sharing is not perfect.

### 7.2 VLOAD selection and inductive suppression

Proposed baseline: J7–J10 are two-position load connectors, consistently labelled **VLOAD | SWx−**. Provide J11 (5V / VLOAD / HV) for wiring a single DC-rated break-before-make SPDT selector, preferably center-OFF. Alternatively use a mechanically exclusive, power-rated keyed link that physically cannot bridge both rails. Do not use two independent links or switches. Require all supplies OFF before selection. A small logic jumper is not an acceptable high-current connection.

```text
         selected VLOAD (5V OR HV)
                  |
               relay coil
                  |
          SWx_N --+-- ULN collector pair
                       |
                      GND

         U3 COM ---- selected VLOAD
         flyback diode: anode SWx_N, cathode VLOAD (internal)
```

- All four outputs share this coil supply by default. Leave VLOAD disconnected for shipping/testing until the selector is installed and checked; select the correct rail for the attached coils.
- For a mixed 5 V/11.1 V load revision, redesign the output supply routing and provide an individual flyback diode from each switched negative node to its own coil positive rail. Leave the shared COM unconnected if external diodes provide all required suppression. Never connect shared COM to the lower-voltage rail while switching a higher-voltage load.
- Optional through-hole external diode footprints across each load connector, cathode to VLOAD, anode to SWx_N. Choose ratings for actual coil current, reverse voltage and switching energy; place external diode physically near remote inductive coils where appropriate.
- A nominal 12 V relay may not pull in reliably when the 3S battery is discharged and the Darlington has a voltage drop. Verify pull-in/hold voltage across actual battery range.
- SSRs have an input, usually not an inductive coil. Verify input voltage/current/polarity and whether the SSR is DC- or AC-output rated for the intended external circuit. No mains wiring on this board.

### 7.3 Important current and thermal limits

**Do not design or label these outputs as 2 A drivers.** The ULN2803A datasheet permits paralleling but specifies up to 500 mA continuous per individual Darlington subject to device and thermal limits. Two tied channels do not guarantee 1 A continuous. Four pairs conducting simultaneously are limited by total package dissipation, current sharing, voltage drop, enclosure temperature and available ESP32 drive.

For Rev A, start validation at a conservative **100 mA continuous per pair, all four pairs active**, with typical relay/SSR inputs. This is a proposed bring-up target, not a certified rating. Only publish a higher permitted current after thermal, switching and worst-case supply/ambient testing.

Estimate dissipation using P ≈ sum(I_load × VCE(on)) plus input dissipation. Example: all four pairs at 100 mA each and 1.2 V measured drop gives about 0.48 W output dissipation. Use measured worst-case drop and the selected manufacturer's thermal model; ST lists nominal junction-to-ambient thermal resistance of 55 °C/W under its test conditions, not necessarily the wearable enclosure's conditions. Estimate Tj, derate and maintain margin. Avoid heat near skin, foam and battery packs.

If a future load actually requires 1–2 A, use a properly sized 3.3 V-compatible logic-level N-channel MOSFET power stage (or gate driver) with rated current/thermal design and flyback protection. Do not place that load on the paired ULN outputs.

## 8. External switch and expansion

### 8.1 External maintained switch

J12: two-position screw terminal **SW / GND**. Optional JST-XH 2-pin footprint wired in parallel, marked as an alternate connector.

Proposed function: maintained toggle acts as a firmware run/stop command. It does not directly carry 5 V/high-power load current.

```text
3V3 --- 10k ---+--- 1k --- GPIO34
               |
               +--- 100nF --- GND
               |
               +--- J12 SW --- external toggle --- J12 GND
```

The 100 nF capacitor is from the switch node to GND; the switch shorts that node to GND when closed. The pull-up is external because GPIO34 is input-only and has no internal pull-up. Use software debounce (initial 20–50 ms). Open/unplugged = OFF, closed = ON. On boot and reset, set LED data LOW and ULN outputs LOW before reading the switch. When OFF, send pixels black and de-energize loads.

A real master power-off is a separate requirement: implement DC-rated upstream disconnect switches for BOTH positive feeds (or a suitable dual-pole isolation device), not a small signal switch connector or firmware command. Confirm desired behavior and whether sleep is enough. Hardware cutoff must not leave another source feeding the board via signal or USB connections.

### 8.2 Servo expansion

- J13: three-position header/screw terminal **GND / SERVO_5V / PWM** (label actual order).
- PWM from GPIO32, 3.3 V signal; verify selected servo recognizes 3.3 V HIGH. Optional series resistor 100–220 Ω for output damping. If a servo requires 5 V control, add a separate verified level shifter externally.
- Default servo power **external regulated 5–6 V as required by servo**, through a separate rated connector J14 with common ground. Do not tie this positive rail to the main 5 V bus by default, do not feed raw VHIGH to hobby servos, and validate stall current against connector/wiring limit. Optional 470–1000 µF reservoir near the servo supply/connector with actual voltage rating.
- Do not route servo surge/stall current through ESP32 or its small regulator. If only signal breakout is fitted initially, mark servo power as external/DNP.

### 8.3 Audio expansion

- J15: header labelled **3V3_LOGIC / GND / BCLK / WS / DATA** (3V3_LOGIC is optional low-current reference power only; assess regulator budget).
- Reserve GPIO14/13/23 for an external I2S amplifier/module, e.g. a 3.3 V-compatible digital input module. Provide a separate correctly rated external amplifier power input as needed; never power a speaker from ESP32 GPIO.
- No amplifier, speaker driver or audio codec on Rev A. UART-based audio module could reuse reserved expansion GPIO with firmware remapping; do not drive the same pins with two interfaces at once.

### 8.4 I2C and spare

- J16: 4-pin header **3V3 / GND / SDA / SCL**. GPIO21/22; two optional 4.7 kΩ pull-ups to 3V3, DNP if external modules already provide appropriate pull-ups. Verify aggregate bus pull-up resistance.
- Do not attach 5 V I2C pull-ups or apply 5 V to ESP32 GPIO.
- J17: spare breakout for GPIO4, GPIO35, GPIO36, GPIO39, GND and optional low-current 3V3; clearly label input-only pins. Add external pull resistors when used. Do not consider spare analog pins battery monitors without a properly designed divider/protection network.
- Optional reset/EN breakout only if useful; do not disturb existing module boot circuitry.

## 9. Preliminary BOM (per PCB)

Quantities and values are initial schematic targets, not a purchase-ready BOM. Choose specific dimensions and manufacturer part numbers before assigning footprints. DNP = do not populate until required. All carrier components must be through-hole.

| Group / reference | Qty | Part / requirement |
|---|---:|---|
| U1 | 1 | DOIT ESP32 DEVKIT V1 30-pin module (verify actual sample) |
| U2 | 1 | TI SN74HCT125N PDIP-14 |
| U3 | 1 | ULN2803A PDIP-18, e.g. ST |
| Sockets | 2 | DIP-14 and DIP-18, 7.62 mm rows; machine-pin or good leaf socket |
| U1 headers | 2 | 1×15 female, 2.54 mm pitch, row spacing per actual module |
| J1, J2 | 2 | 2-pole 5.08 mm screw terminals, rated above 2 A / 12.6 V plus margin |
| J3–J6 | 4 | 3-pole 5.08 mm screw terminals, rated above 2 A |
| J7–J10 | 4 | 2-pole 5.08 mm screw terminals, load output pairs |
| J11 | 1 | 3-pole power terminal for DC-rated break-before-make SPDT selector (separate part), or mechanically exclusive equivalent |
| J12 | 1 | 2-pole screw terminal; optional alternative 2-pin JST-XH switch connector |
| J13–J17 | 5 | Servo, servo power, audio, I2C, spare headers/terminals per section 8 |
| R_LED_PULL / R_ULN_PULL / R_SW_PULL | 9 | 10 kΩ, 1%, 1/4 W axial |
| R_LED_SER | 4 | 330 Ω, 1/4 W axial |
| R_SWITCH_SER | 1 | 1 kΩ, 1/4 W axial |
| R_I2C_PULL | 2 | 4.7 kΩ, optional |
| R_SERVO_SER | 1 | 100–220 Ω, optional |
| C_HCT, C_5V, C_HV, C_ESP, C_LED1–4, C_SW | 9 | 100 nF radial ceramic, voltage appropriate to circuit (25–50 V useful) |
| C_5V_BULK | 1 | 470 µF, 10/16 V electrolytic |
| C_ESP_BULK | 1 | 100 µF, 10/16 V electrolytic |
| C_LED_BULK | 4 | 470 µF, 10/16 V electrolytic; population based on inrush testing |
| C_HV_BULK | 1 | 220–470 µF, 25 V electrolytic |
| C_SERVO_BULK | 1 | 470–1000 µF, suitable voltage rating, optional |
| F1/F2 | 2 | Through-hole input fuse protection, exact rating/holder per source design |
| F3–F6 | 4 | Optional branch fuse positions; actual values to match strips/wires |
| Reverse protection | 2 sets | Select rated through-hole reverse-polarity design for each input; verify |
| Optional flyback | 4 | Through-hole diode footprints; select exact part by coil |
| Service link | 1 | Controller supply isolation, rated for measured controller peak |
| Test points | as needed | 5V, VHIGH, 3V3, GND, VLOAD, four LED inputs/outputs, four switched outputs |
| Hardware | 4 sets | M3 mounting holes, standoffs, insulating enclosure; no exposed conductors |

### Procurement policy

The confirmed component link is:
- SN74HCT125N: [Robu.in product page](https://robu.in/product/sn74hct125n-texas-instruments-buffer-74hct125-4-5-v-to-5-5-v-dip-14/).

Check Robu, Robocraze, ElectronicsComp, Probots, Thingbits, Robodium and other reputable Indian retailers as appropriate. No live inventory, prices or delivery promises are asserted in this handoff. Before release, create a procurement CSV with manufacturer part number, package, quantity, unit cost, product URL, current stock evidence, ETA to the delivery PIN code and check date. Exact delivery <=7 calendar days is a procurement gate; flag unavailable parts and propose same-footprint equivalents with datasheet comparison. Prefer locally sourced exact DIP parts over SMD adapters or uncertain imported ETAs. Buy spare HCT and ULN ICs for assembly/debugging.

## 10. KiCad implementation plan

### 10.1 Schematic hierarchy

Use a top-level page plus functional hierarchical sheets (or clearly grouped sections if a single sheet is easier):

1. Power entry, protection, 5 V/HV buses, ESP service isolation
2. ESP32 module and switch
3. HCT buffer and four LED connectors
4. ULN2803A, rail selection and four load connectors
5. Expansion interfaces (servo/audio/I2C/spare)

Use net labels consistently: `+5V_BUS`, `VHIGH_BUS`, `VLOAD`, `+3V3`, `GND`, `SERVO_5V`, plus per-channel signal names above. Never label different positive rails with identical global power symbols. Use PWR_FLAG only where an external supply actually drives the net. Mark true NC pins. Check multi-unit HCT power pins and all four OE connections.

### 10.2 Footprints

- HCT: standard Package_DIP:DIP-14_W7.62mm or socket-compatible equivalent.
- ULN: Package_DIP:DIP-18_W7.62mm or socket-compatible equivalent.
- ESP32: create a custom module symbol/footprint if no verified exact match. Verify left/right header mapping, pin 1 orientation, 2.54 mm pin pitch, physical row spacing and header clearance. Include silkscreen for pin names, antenna, USB and board orientation. Confirm with a 1:1 print and physical board.
- Screw terminals: real manufacturer pitch, body and pin dimensions, pad drill and wire-entry direction. 5.08 mm is the baseline, not permission to guess the footprint.
- Radial electrolytics/ceramics and axial resistors must match bought parts, with enough leads and solder access. Add polarity markings and IC notch.
- Use board-mounted sockets if replacing failed parts is important; account for increased installed height.

### 10.3 Layout and mechanical design

- Start with 2-layer FR-4, 1.6 mm, 1 oz copper; consider 2 oz only if measured/derived current and fabrication constraints justify it.
- Position power input terminals and fuses together; place high-current branches close to power entry. Put LED terminals on one edge; low-side load terminals on another. Leave adequate screwdriver/wire-entry clearance.
- Put ESP32 antenna at carrier edge, preferably overhanging the edge, with no copper/traces/components/battery/wires or metal enclosure immediately around the antenna. Follow actual module manufacturer's clearance guidance.
- Keep USB connector and EN/BOOT accessible; avoid obstructing extraction of the module and ICs.
- Ground plane on bottom (and useful top fills) with continuous low-impedance ground returns. Keep high-current LED/relay/servo return paths away from the ESP32 and HCT ground loops. Do not split ground into floating islands or route return current through a signal ground neck.
- Bulk capacitors close to their power entry/connector; HCT ceramic close to IC pins, ULN flyback return close to COM/VLOAD.
- Keep NeoPixel data traces away from switched coils and high-current paths. Keep the data ground reference continuous.
- Select copper widths using IPC-2152-informed calculation/thermal analysis for actual copper weight, path length, allowable voltage drop and rise. Starting layout target: 3–5 mm wide pours for 2 A power feeds where practical, wider ground pours, 0.25–0.40 mm signal traces. These are starting dimensions, not a guaranteed ampacity. Check every neck-down, pad, fuse, terminal, via and return path. Avoid relying on a single tiny via in a 2 A path.
- For shared ground sections, calculate worst-case combined currents from both domains and any servo feed, not just 2 A in one branch. Use stitching vias sized/count-rated as needed. Use robust thermals or direct connection appropriately for high-current pads while retaining hand-solderability.
- Keep connector orientation/polarity obvious; silkscreen labels visible after assembly, include **5V ONLY**, **3S MAX 12.6V**, slot/channel numbers and **VLOAD: ONE SOURCE ONLY**. Label ULN load voltage and switched negative; do not claim 2 A ULN capacity.
- Leave margin for strain relief, removable wiring, four M3 mounting holes (initial 3.2 mm NPTH), enclosure clearance and insulation on the underside. No exposed live solder joints against conductive costume parts or skin.
- Use mechanical retention for battery wiring; do not rely solely on solder joints to carry pull forces. Keep power electronics clear of heat-sensitive foam and battery packs.

## 11. Firmware contract

- Publish the GPIO map as a board definition/header, named channels not hardcoded scattered numbers.
- Initialize ULN outputs LOW and NeoPixel data LOW immediately on startup. Avoid boot flashes or relay pulses; verify reset behavior physically as well as in code.
- Configure switch GPIO34 as external-pull-up input (not internal pull-up). Debounce maintained toggle; fail OFF when disconnected.
- Use RMT-capable NeoPixel library / ESP-IDF LED strip driver or supported FastLED/Adafruit NeoPixel backend. Validate four independent outputs while Wi-Fi is active, not assume any particular simultaneous-transmission mode.
- Implement individual LED strip length, brightness caps and global measured current budget. Clamp full-white animations and power-up defaults; do not treat nominal per-pixel current as exact.
- Run/stop state, clear LEDs and de-energize load outputs on stop, watchdog/error and reset where physically possible.
- Keep actual relay/SSR outputs software-disabled until explicit configuration; support only intended switching rates and load types. No high-frequency motor PWM assumption for ULN with unknown inductive loads.
- Servo and audio modules remain optional/unpopulated; no conflicting assignments.
- Provide a minimal hardware test sketch: sequential LED chase on each connector at low brightness; one ULN channel at a time; switch state read; I2C scan; optional limited servo pulse test.

## 12. Verification and acceptance

### 12.1 Before fabrication

- [ ] Confirm actual module variant, 1:1 fit, USB power behavior, pin map and antenna keepout.
- [ ] Confirm switch semantics, actual power source limits and load currents.
- [ ] Confirm 5 V/HV rail selection is mutually exclusive and coil supply matches use.
- [ ] Verify HCT input threshold, power domain, DIP pinout and permanently grounded OE pins.
- [ ] Verify all ULN pair pin mappings, COM and per-load flyback paths.
- [ ] Verify 5 V/12.6 V protection parts and fuse time-current / DC interrupt ratings against real sources and wiring.
- [ ] Reverse-polarity and backfeed review; no unintended direct connection between positive rails.
- [ ] Validate aggregate current, power dissipation, copper loss, connector/harness ratings and thermal limits.
- [ ] Confirm component availability, exact THT footprints and realistic lead times before ordering.
- [ ] KiCad ERC and DRC clean; document every justified intentional exception.
- [ ] Review 2-layer Gerbers, drills, silkscreen orientation and 3D view.

### 12.2 Prototype bring-up (bench, not worn)

1. Inspect assembly, polarity, socket orientation, continuity, protection and resistance between positive rails and GND with power off.
2. Power the board from a current-limited 5 V bench supply, initially with MCU/ICs/strips/loads removed; verify protected rails. Test high-power input separately up to its intended maximum with current limit and correct protection.
3. Insert ESP32 and HCT with all supplies off. Verify 5 V, 3.3 V, standby current, Wi-Fi stability, reset and no unintended output activation.
4. Scope each LED data channel at HCT input, buffer output and first-pixel DIN. Check levels, pulse widths, edges and ground bounce under Wi-Fi and worst intended harness length.
5. Connect one short strip, then four; run low brightness initially. Test full-white/maximum configured budget, brownouts, capacitor inrush and power-bank idle auto-shutdown. Verify supply stays in rated range and no unintended resets.
6. Select one VLOAD source with power off. Use test loads first, verify low-side switch behavior, then each actual coil/SSR. Scope collector transient and VLOAD at turn-off. Measure saturation drop and verify relay pull-in/hold over source range.
7. Test all four ULN pairs at the agreed conservative current (initially 100 mA/pair), including prolonged simultaneous on time at worst expected enclosure ambient. Record current, voltage drop, package/board temperature and calculated junction margin. Do not approve higher loads without retest.
8. Test maintained ON/OFF, unplugged switch, supply disconnect, reboot, watchdog behavior and programming workflow. No backfeed into USB or inactive rails; no unintended coil pulses.
9. Verify connector/copper temperature rise, voltage drop, wire retention, enclosure airflow and strain relief. If needed, revise current limits before use.
10. Only after bench validation, perform an enclosure/installed test with protected supply, accessible physical disconnect and no initial on-body operation.

Acceptance: four independent LED outputs function reliably, four load channels switch intended rated loads, no accidental actuation on reset, no rail backfeed, power/current/temperature limits are documented. Do not use as a costume-worn device until enclosure and wiring checks pass.

## 13. Deliverables expected from PCB design agent

Produce a source-controlled KiCad project, ideally following this layout:

```text
cosplay-controller/
  README.md
  AGENTS.md                   # project-specific constraints, optional
  docs/
    design-handoff.md
    decisions.md
    power-budget.md
    pin-map.md
    bringup-checklist.md
  hardware/
    cosplay-controller.kicad_pro
    cosplay-controller.kicad_sch
    cosplay-controller.kicad_pcb
    symbols/                  # custom DOIT module symbol, if needed
    footprints/               # custom verified footprint, if needed
    sym-lib-table
    fp-lib-table
  firmware/
    bringup/                  # minimal hardware validation sketch
  manufacturing/
    schematic.pdf
    bom.csv                   # exact MPNs, THT footprints, India procurement
    gerbers.zip
    drill files
    assembly-view.pdf
    erc-report.txt
    drc-report.txt
```

Use project-relative library paths; avoid absolute references to a designer's workstation. Keep schematic editable and include design decisions/calculations. Output fabrication files only after schematic, sourcing, mechanical fit and DRC approval; mark preliminary files clearly.

Recommended agent checkpoints:
1. Confirm assumptions and source exact parts.
2. Create and review schematic and power/thermal calculations.
3. Assign and physically verify footprints.
4. Route PCB and inspect 3D/mechanical fit.
5. Export and validate manufacturing package.
6. Prototype, document measurements and revise.

## 14. Open questions requiring owner confirmation

Non-blocking for first schematic draft; resolve before fabrication release.

1. Which exact DOIT ESP32 board is physically available (30 or 38 pins, row spacing, USB connector)? Provide photos/dimensions if different from the assumption.
2. What is the power bank's rated **5 V output current**, and will the 2 A ceiling apply to the input connector as well? Should all four LED strips ever approach 2 A simultaneously?
3. Is the 11.1 V rail a standard protected 3S lithium battery, a regulated converter or another source? What battery capacity/current and protection are available?
4. Do actual loads require 5 V coils, 12 V coils, or mixed simultaneous coil voltages? What are their maximum coil current, switching duty cycle and pull-in voltage? Do any loads need more than the ULN's validated capability?
5. Should the external toggle perform software run/stop or physically isolate all power? Are two upstream battery disconnects acceptable?
6. What are the maximum strip lengths, pixel types/count and first-pixel harness lengths?
7. What is the target enclosure footprint/height, mounting arrangement and worst expected ambient? Any cable exit or antenna constraints?
8. Is in-circuit USB programming mandatory, and is the exact board's USB isolation verified? Rev A default is removable-module programming.
9. For future servo/audio expansion, is dedicated external power acceptable? Any known servo stall current, amplifier or speaker requirements?

## 15. Reference datasheets and design guidance

Use these as primary technical references. Verify the revision and exact selected manufacturer variant during implementation; component website listing titles alone are insufficient.

- TI SN74HCT125: https://www.ti.com/product/SN74HCT125
- TI SN74HCT125 datasheet (DIP pins, logic thresholds, timing, input clamp): https://www.ti.com/lit/ds/symlink/sn74hct125.pdf
- TI SN74AHCT125 alternative: https://www.ti.com/product/SN74AHCT125
- ST ULN2803A datasheet (DIP pinout, parallel outputs, input drive and thermal data): https://www.st.com/resource/en/datasheet/uln2803a.pdf
- Espressif ESP32 datasheet: https://documentation.espressif.com/ESP32_datasheet_en.pdf
- Espressif GPIO FAQ: https://documentation.espressif.com/projects/esp-faq/en/latest/software-framework/peripherals/gpio.html
- Representative DOIT 30-pin pinout (not a substitute for actual sample verification): https://www.circuitstate.com/wp-content/uploads/2022/12/ESP32-DevKit-V1-Pinout-r0.1-CIRCUITSTATE-Electronics.pdf
- Adafruit NeoPixel best practices: https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices
- Adafruit NeoPixel power guidance: https://learn.adafruit.com/adafruit-neopixel-uberguide/powering-neopixels

**End of handoff.**
