# BOM costs in INR

Prices checked on 28 December 2026, for one of each board. All totals include 18 % GST and exclude **shipping, PCB fabrication, 3D printing, DNP parts, LED strips, loads and batteries**.

| | Parts used | Checkout |
|---|--:|--:|
| [cosplay-controller](#cosplay-controller) | ₹1,128 | ₹1,367 |
| [superMiniCombo](#superminicombo) | ₹1,094 | ₹1,368 |
| [voiceChanger](#voicechanger) | ₹1,088 | ₹1,545 |
| **All three, ordered together** | **₹3,310** | **₹3,918** |

- **Parts used** is the value of what goes on the board. **Checkout** includes minimum order quantities and pack sizes, so it is what you pay.
- Rows with no stock remark were in stock on the live shop page. The voiceChanger power lead reuses a USB cable you already own, at ₹0. Robu and Amazon pages could not be opened by script, so their prices come from search results: check them before paying.
- Sharvi has a minimum order of ₹199.

Checkout by shop, for all three together:

| Shop | ₹ |
|---|--:|
| Sharvi | 1,878 |
| Robu | 544 |
| ElectronComponents | 418 |
| techiesms | 405 |
| Amazon.in | 189 |
| ElectronicsComp | 184 |
| ElectronicSpices | 108 |
| ESTIMATE | 100 |
| Evelta | 41 |
| DNA Technology | 38 |
| Spectra | 13 |

## cosplay-controller

**Parts used: ₹1,128. Checkout for one board: ₹1,367.**

| Ref | Item | Need | Buy | Shop | Used ₹ | Checkout ₹ | Notes |
|---|---|--:|--:|---|--:|--:|---|
| U1 | DOIT ESP32 DevKit V1 | 1 | 1 | [techiesms](https://techiesms.com/product/esp32-development-board-doit-devkit-v1/) | 405 | 405 | Measure row spacing before ordering boards |
| U1 sockets | 1x15 female header | 2 | 2 | [Sharvi](https://sharvielectronics.com/product/15x1-15pin-female-berg-strip-break-away-header-straight-2-54mm-pitch/) | 40 | 40 | 8 mm tall; BOM asks for 8.5 mm |
| U2 | SN74AHCT125N DIP-14 | 1 | 1 | [Robu](https://robu.in/product/sn74ahct125n-texas-instruments-8ma-1-4-5v5-5v-8ma-4-dip-14-buffers-drivers-receivers-transceivers-rohs/) | 81 | 81 | Search result, listed in stock; not opened. AHCT in place of HCT: same pinout and 5 V TTL input levels |
| U2 socket | DIP-14 socket | 1 | 1 | [ElectronicsComp](https://www.electronicscomp.com/14-pin-machined-ic-base) | 9 | 9 |  |
| U3 | ULN2803 DIP-18 | 1 | 1 | [ElectronicsComp](https://www.electronicscomp.com/uln2803-ic) | 18 | 18 |  |
| U3 socket | DIP-18 socket | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/18-pin-machined-ic-base-round-holes/) | 12 | 12 |  |
| Q1 | IRF5305 TO-220 | 1 | 1 | [ElectronicsComp](https://www.electronicscomp.com/irf5305-55v-31a-p-channel-power-mosfet-india) | 81 | 81 |  |
| D1 | 1N4744A 15 V 1 W zener | 1 | 5 | [Sharvi](https://sharvielectronics.com/product/1n4744a-15v-1watt-zener-diode-d0-7-package/) | 3 | 17 | Listed as DO-7, BOM says DO-41: check lead and body fit |
| D6 | 1.5KE6.8A one-way TVS diode, DO-201 | 1 | 1 | [Robu](https://robu.in/product/1-5ke6-8a-littelfuse-1-5ke6-8a-tvs-diode-1-5kw-6-8v-do-201/) | 86 | 86 | Search result, listed in stock; not opened. Bulkier than the P6KE6.8A in the BOM: stand it upright, body over the GND hole, band up, sleeve the long lead. Search also showed Rs 28. Never fit a two-way CA type here |
| D7 | 3 mm red LED | 1 | 10 | [Sharvi](https://sharvielectronics.com/product/3mm-red-led-diffused/) | 2 | 21 |  |
| F1 | 5x20 mm glass fuse 5 A slow | 1 | 3 | [Sharvi](https://sharvielectronics.com/product/protectron-5a-250v-glass-fuse-slow-blow-5x20mm/) | 12 | 35 | Minimum order gives 2 spares |
| F2 | 5x20 mm glass fuse 2 A slow | 1 | 3 | [Sharvi](https://sharvielectronics.com/product/protectron-2a-250v-glass-fuse-slow-blow-5x20mm/) | 12 | 35 | Minimum order gives 2 spares |
| F1 F2 clips | ST-G520 5x20 mm PCB fuse clip | 4 | 4 | [Sharvi](https://sharvielectronics.com/product/st-g520-pcb-mount-fuse-clip-for-5x20-mm/) | 32 | 32 | Check against 1:1 print |
| F3 F4 | RUEF110 1.1 A 30 V PTC | 2 | 2 | [ElectronicsComp](https://www.electronicscomp.com/ruef110-30v-1.1a-tyco-raychem-pptc-resettable-fuse) | 20 | 20 | In place of MF-R110: same 1.1 A hold, 5.1 mm pitch |
| J1 J7 J8 J9 J10 J12 | KF301-2P 5.08 mm terminal | 6 | 6 | [Sharvi](https://sharvielectronics.com/product/kf301-2-pin-5-08mm-pitch-plug-in-screw-terminal-block-connector/) | 65 | 65 | Listing title says plug-in: confirm it is the fixed type |
| J3 J4 J5 J6 | KF301-3P 5.08 mm terminal | 4 | 4 | [Sharvi](https://sharvielectronics.com/product/kf301-3-pin-screw-terminal-blue-5-08mm-pitch/) | 59 | 59 | Confirm it is the fixed type |
| J2 | Amass XT30PW-M | 1 | 1 | [Evelta](https://evelta.com/amass-xt30pw-f-xt30pw-m-connector-plug-male-female/) | 41 | 41 | Select the -M (male) option |
| W1 | XT30 female plug | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/xt30-female-connector-2/) | 29 | 29 | Skip if the battery already has one |
| JP1 J13 J15 J16 J17 | 1x40 male header, cut to size | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/1x40-40-pin-straight-breakaway-male-header-11mm-height-red-2-54mm-pitch/) | 14 | 14 | 23 pins cut from one strip |
| JP1 shunt | 2.54 mm jumper cap | 1 | 15 | [Sharvi](https://sharvielectronics.com/product/jumper-cap-2-54-mm-pitch-black/) | 1 | 16 | 2 A rating not stated by the shop |
| C1 | 470 uF 16 V 105C, 8x12 mm | 1 | 10 | [Sharvi](https://sharvielectronics.com/product/470uf-16v-electrolytic-capacitor-105c-8x12mm-jwco/) | 3 | 32 | Low-ESR not stated; 5 mm leads, bend to 3.5 mm |
| C3 | 220 uF 35 V 105C YMIN, 8x12.5 mm | 1 | 3 | [Sharvi](https://sharvielectronics.com/product/220uf-35v-electrolytic-capacitor-105c-8x12mm-ymin/) | 6 | 19 | Low-ESR not stated |
| C5 | 100 uF 16 V | 1 | 5 | [Sharvi](https://sharvielectronics.com/product/100uf-16v-electrolytic-capacitor/) | 6 | 29 | 2 mm leads, spread to 2.5 mm |
| C2 C4 C6-C11 C16 | 100 nF 50 V ceramic, 5.08 mm | 9 | 10 | [Sharvi](https://sharvielectronics.com/product/ct4-0805y104m500-0-1uf-50v-multilayer-ceramic-capacitor-with-%c2%b15-tolerance-5-08mm-pitch/) | 20 | 22 |  |
| R1-R4 R9-R13 R18 | 10k 1/4 W axial, 5 % | 10 | 10 | [Sharvi](https://sharvielectronics.com/product/10k-ohm-1-4-watt-resistor-5-tolerance/) | 5 | 5 |  |
| R14 | 1k 1/4 W axial, 5 % | 1 | 10 | [Sharvi](https://sharvielectronics.com/product/1k-ohm-1-4-watt-resistor-5-tolerance/) | 1 | 5 | 5 %, BOM says 1 % |
| R5-R8 | 330 ohm 1/4 W axial, 5 % | 4 | 10 | [Sharvi](https://sharvielectronics.com/product/330-ohm-1-4-watt-resistor-5-tolerance/) | 2 | 5 | 5 %, BOM says 1 % |
| R17 | 220 ohm 1/4 W axial, 5 % | 1 | 10 | [Sharvi](https://sharvielectronics.com/product/220-ohm-1-4-watt-resistor-5-tolerance/) | 1 | 5 |  |
| R19 | 4.7k 1/4 W axial, 5 % | 1 | 10 | [Sharvi](https://sharvielectronics.com/product/4-7k-ohm-1-4-watt-resistor-5-tolerance/) | 1 | 5 |  |
| S1 | SPDT toggle switch | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/spdt-on-off-toggle-switch/) | 21 | 21 |  |
| H1-H4 | M3x6 nylon machine screw | 4 | 20 | [Sharvi](https://sharvielectronics.com/product/m3x6mm-nylon-bolt-with-ch-head/) | 11 | 57 | Board to case |
| Case lid | M3x8 machine screw, stainless | 2 | 2 | [Sharvi](https://sharvielectronics.com/product/m3x8-ss-mounting-screw/) | 7 | 7 | Was missing from the BOM |
| Inserts | M3x4 brass heat-set insert | 6 | 10 | [Sharvi](https://sharvielectronics.com/product/m3x4-mm-brass-heat-set-threaded-round-insert-nut/) | 21 | 35 | 4.3 mm outside, for 4.0 mm printed holes |

## superMiniCombo

**Parts used: ₹1,094. Checkout for one board: ₹1,368.**

| Ref | Item | Need | Buy | Shop | Used ₹ | Checkout ₹ | Notes |
|---|---|--:|--:|---|--:|--:|---|
| U1 | ESP32-C3 SuperMini HW-466AB, unsoldered | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/esp32-c3-super-mini-development-board-hw-466ab-unsoldered-header/) | 299 | 299 | Measure before ordering boards |
| U1 J7 sockets | 1x16 female header, cut to size | 2 | 5 | [Sharvi](https://sharvielectronics.com/product/16x1-16pin-female-berg-strip-break-away-header-straight-2-54mm-pitch/) | 24 | 61 | Each strip gives one 1x8 and one 1x7. 8 mm tall; BOM asks for 8.5 mm |
| U2 | SN74AHCT125N DIP-14 | 1 | 1 | [Robu](https://robu.in/product/sn74ahct125n-texas-instruments-8ma-1-4-5v5-5v-8ma-4-dip-14-buffers-drivers-receivers-transceivers-rohs/) | 81 | 81 | Search result, listed in stock; not opened. AHCT in place of HCT: same pinout and 5 V TTL input levels |
| U2 socket | DIP-14 socket | 1 | 1 | [ElectronicsComp](https://www.electronicscomp.com/14-pin-machined-ic-base) | 9 | 9 |  |
| U3 | ULN2803 DIP-18 | 1 | 1 | [ElectronicsComp](https://www.electronicscomp.com/uln2803-ic) | 18 | 18 |  |
| U3 socket | DIP-18 socket | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/18-pin-machined-ic-base-round-holes/) | 12 | 12 |  |
| Q1 | IRLZ44N TO-220 | 1 | 1 | [Robu](https://robu.in/product/irlz44n/) | 38 | 38 | Search result, listed in stock; not opened. Not IRFZ44N |
| D1 | P6KE6.8CA two-way TVS diode, DO-15 | 1 | 5 | [Sharvi](https://sharvielectronics.com/product/p6ke6-8ca-5-8v-600w-bidirectional-tvs-diode-do-204ac-2-package/) | 8 | 40 | Two-way type is fine here only because Q1 blocks reversed supply. Not for cosplay-controller D6 |
| F1 | 5x20 mm glass fuse 2.5 A fast, pack of 2 | 1 | 1 pack | [ElectronicsComp](https://www.electronicscomp.com/2.5-amp-250v-glass-fuse-5x20mm-2-pieces-pack) | 5 | 9 | Right rating, but fast-blow; BOM asks for slow |
| F1 clips | ST-G520 5x20 mm PCB fuse clip | 2 | 2 | [Sharvi](https://sharvielectronics.com/product/st-g520-pcb-mount-fuse-clip-for-5x20-mm/) | 16 | 16 | Check against 1:1 print |
| J1 J4 J5 | KF301-2P 5.08 mm terminal | 3 | 3 | [Sharvi](https://sharvielectronics.com/product/kf301-2-pin-5-08mm-pitch-plug-in-screw-terminal-block-connector/) | 33 | 33 | Listing title says plug-in: confirm it is the fixed type |
| J2 J3 | KF301-3P 5.08 mm terminal | 2 | 3 | [Sharvi](https://sharvielectronics.com/product/kf301-3-pin-screw-terminal-blue-5-08mm-pitch/) | 30 | 45 | Confirm it is the fixed type |
| J6 | JST B2B-PH-K-S | 1 | 1 | [Spectra](https://spectra.in/jst-b2b-ph-k-s-ph-series-2-pin-2mm-pitch-relimate-male-straight-connector) | 2 | 2 |  |
| J6 pigtail | 2-pin PH 2.0 male/female wired pairs, pack of 5 | 1 | 1 pack | [ElectronicSpices](https://electronicspices.com/product/2-pin-ph-jst-wire-connector-2-0-pitch-male-and-female-pair-jack-socket-cable-connector-pack-of-5) | 8 | 39 |  |
| J6 switch | SPDT toggle switch | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/spdt-on-off-toggle-switch/) | 21 | 21 |  |
| J7 module | MAX98357 I2S 3 W amplifier module | 1 | 1 | [ElectronComponents](https://www.electroncomponents.com/max98357-i2s-3w-class-d-audio-amplifier-module) | 137 | 137 | Listing does not say A version: confirm, with pin order |
| J7 speaker | Speaker 8 ohm 3 W, 2 inch full range | 1 | 1 | [ElectronComponents](https://www.electroncomponents.com/loud-speaker-bass-boost-mini-2-inch-3w-8ohm) | 129 | 129 | 3 W; 8 ohm as the project docs advise |
| J10 | JST B6B-PH-K-S | 1 | 1 | [Spectra](https://spectra.in/jst-b6b-ph-k-s-ph-series-6-pin-2mm-pitch-relimate-male-straight-connector) | 4 | 4 |  |
| J10 pigtail | 6-pin PH 2.0 female, pre-wired 28 cm | 1 | 1 | [DNA Technology](https://www.dnatechindia.com/6-pin-jst-ph-2-mm-female-relimate-connector.html) | 19 | 19 | Check pin order |
| J10 module | INMP441 I2S microphone module | 1 | 1 | [Robu](https://robu.in/product/inmp441-mems-high-precision-omnidirectional-microphone-module-i2s/) | 129 | 129 | Search result, listed in stock; not opened. Search showed both Rs 117 and Rs 129; higher used |
| JP1 | 1x40 male header, cut to size | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/1x40-40-pin-straight-breakaway-male-header-11mm-height-red-2-54mm-pitch/) | 14 | 14 |  |
| JP1 shunt | 2.54 mm jumper cap | 1 | 15 | [Sharvi](https://sharvielectronics.com/product/jumper-cap-2-54-mm-pitch-black/) | 1 | 16 | 2 A rating not stated by the shop |
| C1 | 470 uF 16 V 105C, 8x12 mm | 1 | 10 | [Sharvi](https://sharvielectronics.com/product/470uf-16v-electrolytic-capacitor-105c-8x12mm-jwco/) | 3 | 32 | Low-ESR not stated; 5 mm leads, bend to 3.5 mm |
| C3 | 100 uF 16 V | 1 | 5 | [Sharvi](https://sharvielectronics.com/product/100uf-16v-electrolytic-capacitor/) | 6 | 29 | 2 mm leads, spread to 2.5 mm |
| C2 C4-C7 C10 C12 C14 | 100 nF 50 V ceramic, 5.08 mm | 8 | 10 | [Sharvi](https://sharvielectronics.com/product/ct4-0805y104m500-0-1uf-50v-multilayer-ceramic-capacitor-with-%c2%b15-tolerance-5-08mm-pitch/) | 17 | 22 |  |
| R1 | 1k 1/4 W axial, 5 % | 1 | 10 | [Sharvi](https://sharvielectronics.com/product/1k-ohm-1-4-watt-resistor-5-tolerance/) | 1 | 5 |  |
| R2 R12 | 100k 1/4 W axial, 5 % | 2 | 10 | [Sharvi](https://sharvielectronics.com/product/100k-ohm-1-4-watt-resistor-5-tolerance/) | 1 | 5 |  |
| R3 R4 R7 R8 | 10k 1/4 W axial, 5 % | 4 | 10 | [Sharvi](https://sharvielectronics.com/product/10k-ohm-1-4-watt-resistor-5-tolerance/) | 2 | 5 |  |
| R5 R6 | 330 ohm 1/4 W axial, 5 % | 2 | 10 | [Sharvi](https://sharvielectronics.com/product/330-ohm-1-4-watt-resistor-5-tolerance/) | 1 | 5 |  |
| Mounting | M3x6 nylon machine screw | 4 | 20 | [Sharvi](https://sharvielectronics.com/product/m3x6mm-nylon-bolt-with-ch-head/) | 11 | 57 | Board to case |
| Inserts | M3x4 brass heat-set insert | 4 | 10 | [Sharvi](https://sharvielectronics.com/product/m3x4-mm-brass-heat-set-threaded-round-insert-nut/) | 14 | 35 | 4.3 mm outside, for 4.0 mm printed holes |

## voiceChanger

**Parts used: ₹1,088. Checkout for one board: ₹1,545.**
Of the parts used, **₹770 is the board, modules and case hardware** and ₹319 is accessories the other two BOMs do not list: power lead, mic cable and foam. Those rows come last.


| Ref | Item | Need | Buy | Shop | Used ₹ | Checkout ₹ | Notes |
|---|---|--:|--:|---|--:|--:|---|
| U1 | ESP32-C3 SuperMini HW-466AB, unsoldered | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/esp32-c3-super-mini-development-board-hw-466ab-unsoldered-header/) | 299 | 299 | Measure before ordering boards |
| U1 J3 sockets | 1x16 female header, cut to size | 2 | 5 | [Sharvi](https://sharvielectronics.com/product/16x1-16pin-female-berg-strip-break-away-header-straight-2-54mm-pitch/) | 24 | 61 | Each strip gives one 1x8 and one 1x7. 8 mm tall; BOM asks for 8.5 mm |
| AMP | MAX98357 I2S 3 W amplifier module | 1 | 1 | [ElectronComponents](https://www.electroncomponents.com/max98357-i2s-3w-class-d-audio-amplifier-module) | 137 | 137 | Listing does not say A version: confirm, with pin order |
| MIC | INMP441 I2S microphone module | 1 | 1 | [Robu](https://robu.in/product/inmp441-mems-high-precision-omnidirectional-microphone-module-i2s/) | 129 | 129 | Search result, listed in stock; not opened. Search showed both Rs 117 and Rs 129; higher used |
| SPK | Speaker 4 ohm 3 W, 2 inch (53 mm) | 1 | 1 | [ElectronicSpices](https://electronicspices.com/product/2-inch-4%CF%89-ohm-3w-power-audio-woofer-speaker) | 69 | 69 | 3 W as requested. 4 ohm: no 3 ohm 3 W found |
| J2 | JST B6B-PH-K-S | 1 | 1 | [Spectra](https://spectra.in/jst-b6b-ph-k-s-ph-series-6-pin-2mm-pitch-relimate-male-straight-connector) | 4 | 4 |  |
| J4 | JST B2B-PH-K-S | 1 | 1 | [Spectra](https://spectra.in/jst-b2b-ph-k-s-ph-series-2-pin-2mm-pitch-relimate-male-straight-connector) | 2 | 2 |  |
| W2 | 2-pin PH 2.0 male/female wired pairs, pack of 5 | 1 | 1 pack | [ElectronicSpices](https://electronicspices.com/product/2-pin-ph-jst-wire-connector-2-0-pitch-male-and-female-pair-jack-socket-cable-connector-pack-of-5) | 8 | 39 |  |
| S1 | 12 mm momentary push button | 1 | 1 | [ElectronicsComp](https://www.electronicscomp.com/black-pbs-11b-12mm-2pin-momentary-self-reset-round-plastic-push-button-switch) | 19 | 19 |  |
| JP1 | 1x40 male header, cut to size | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/1x40-40-pin-straight-breakaway-male-header-11mm-height-red-2-54mm-pitch/) | 14 | 14 |  |
| JP1 shunt | 2.54 mm jumper cap, tall | 1 | 10 | [Sharvi](https://sharvielectronics.com/product/jumper-cap-with-lengthened-2-54mm-pitch-black/) | 5 | 46 |  |
| C1 | 220 uF 16 V 105C, 6x11 mm | 1 | 5 | [Sharvi](https://sharvielectronics.com/product/220uf-16v-electrolytic-capacitor-105c-6x11-mm-samwha/) | 4 | 22 | Low-ESR not stated; 2 mm leads, spread to 2.5 mm |
| C2 C3 | 100 nF 50 V ceramic, 5.08 mm | 2 | 10 | [Sharvi](https://sharvielectronics.com/product/ct4-0805y104m500-0-1uf-50v-multilayer-ceramic-capacitor-with-%c2%b15-tolerance-5-08mm-pitch/) | 4 | 22 |  |
| C4 | 10 uF 50 V ceramic, 1206 SMD, pack of 10 | 1 | 1 pack | [ElectronComponents](https://www.electroncomponents.com/10uf-50v-1206-10mf-ceramic-capacitor-smd) | 1 | 9 | Surface-mount: solder a short lead offcut in each hole, then the chip flat between them. Leaded ones were only at DigiKey, Rs 100 |
| R3 R4 | 33 ohm 1/4 W axial, 5 % | 2 | 10 | [Sharvi](https://sharvielectronics.com/product/33-ohm-1-4-watt-resistor-5-tolerance/) | 2 | 9 | 5 %, BOM says 1 % |
| R2 | 100k 1/4 W axial, 5 % | 1 | 10 | [Sharvi](https://sharvielectronics.com/product/100k-ohm-1-4-watt-resistor-5-tolerance/) | 1 | 5 |  |
| H1 H2 | M2x6 pan head machine screw, stainless | 2 | 15 | [Sharvi](https://sharvielectronics.com/product/m2x6mm-phillips-head-mounting-bolt-stainless-steel/) | 9 | 68 |  |
| Lid and mic holder | M2x8 pan head machine screw, stainless | 4 | 15 | [Sharvi](https://sharvielectronics.com/product/m2x8mm-phillips-head-mounting-bolt-stainless-steel/) | 18 | 68 |  |
| Inserts | M2x3 brass heat-set insert | 6 | 10 | [Sharvi](https://sharvielectronics.com/product/m2x3-mm-brass-heat-set-threaded-round-insert-nut/) | 20 | 34 | Shop does not state the outside diameter: measure before printing (3.2 mm holes assume about 3.5 mm) |
| W1 pigtail | 6-pin PH 2.0 female, pre-wired 28 cm | 1 | 1 | [DNA Technology](https://www.dnatechindia.com/6-pin-jst-ph-2-mm-female-relimate-connector.html) | 19 | 19 | Check pin order |
| W1 cable | Slim Cat6 cable, 1 m, plus inline plug | 1 | 1 | Estimate | 100 | 100 | No listing: estimate.  |
| W3 cable | USB cable rated 3 A or more | 1 | 1 | Your own | <1 | 0 | Reuse one; its far end gets cut off. Confirm the 3 A rating |
| W3 fuse holder | Inline 5x20 mm fuse holder with wires | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/inline-fuse-holder-with-wires-5x20mm-fuse-5a-230v/) | 21 | 21 | Confirm DC rating |
| W3 fuse | 5x20 mm glass fuse 2 A slow | 1 | 3 | [Sharvi](https://sharvielectronics.com/product/protectron-2a-250v-glass-fuse-slow-blow-5x20mm/) | 12 | 35 |  |
| W3 polarity | 1N5822 3 A Schottky diode | 1 | 5 | [Sharvi](https://sharvielectronics.com/product/mic-1n5822-schottky-rectifier-diode-do-27-package/) | 12 | 60 | Drops about 0.4 V |
| W3 keyed plug | XT30 female plug | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/xt30-female-connector-2/) | 29 | 29 |  |
| W3 keyed socket | XT30 male plug | 1 | 1 | [Sharvi](https://sharvielectronics.com/product/xt30-male-connector/) | 29 | 29 |  |
| Mic cable ties | 100 mm cable ties, pack of 10 | 2 | 1 pack | [ElectronComponents](https://www.electroncomponents.com/Cable-Tie-100mm-White) | 1 | 6 |  |
| Mic foam | Lavalier mic foam, pack of 2 | 1 | 1 pack | [Amazon.in](https://www.amazon.in/Careflection-Microphone-Windscreens-Lavalier-Type/dp/B0BRVN1CCL) | 94 | 189 | Search result; stock not confirmed. Cut a 14 mm disc from the foam |
