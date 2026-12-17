# MidiKeyboard

<img width="472" height="452" alt="image" src="https://github.com/user-attachments/assets/bc7686b2-5aee-446b-96b5-4e2e5436aa5d" />

This MidiKeyboard is a 6+ part keypad that will turn voltage into sound. 

## Features:
Contains a...
- 1 Rotary Encoder
- 2 Bourns slides potentiometers
- 3 Kailh Choc Low-profile keys
- 3 Neopixels that go under the Keys that will light up
- 7 Capacitive-Touch Keys
- Powered by the Waveshare ESP32-S3-ZERO

## 3D MODEL:

<img width="472" height="452" alt="image" src="https://github.com/user-attachments/assets/bc7686b2-5aee-446b-96b5-4e2e5436aa5d" />

## PCB Layout:

<img width="437" height="403" alt="image" src="https://github.com/user-attachments/assets/d9cb6ba2-d33e-4b92-b62e-b5a7a48870bb" />

## Schematic Layout:

<img width="592" height="537" alt="image" src="https://github.com/user-attachments/assets/feba2a49-6ec8-474d-ab9d-b27b256eb30f" />

## Firmware:

## Firmware
Built with **CircuitPython** and **KMK** (`code.py`), this firmware turns the board into a custom USB MIDI controller with media controls and RGB lighting:

* **7 Capacitive Touch Pads:** Handled by using `touchio` that auto-calibrates on boot to play a C major scale (MIDI notes 60–71, C4–B4).
* **3 Push Switches:** Mapped to a kick drum (MIDI note 36), snare (MIDI note 38), and a custom **Sustain** pedal toggle (MIDI CC 64).
* **Rotary Encoder:** Controls system volume (`VOLD` / `VOLU`)
* **2 Sliders / Potentiometers:** Mapped to MIDI modulation wheel (**CC 1**) and channel volume (**CC 7**).
* **RGB LEDs:** Drives 3 NeoPixel-style LEDs in a continuous **Rainbow** animation.

## BOM:

| Item | Qty | Supplier | Cost/item | Total Cost | Link |
| :--- | :---: | :--- | :---: | :---: | :--- |
| Neopixels | 1 | AliExpress | $3.38 | $3.38 | [Link](https://www.aliexpress.us/item/3256807677321116.html) |
| Bourns Potentiometers | 1 | AliExpress | $0.90 | $0.90 | [Link](https://www.aliexpress.com/item/1005006872406375.html) |
| Kailh Choc Low-Profile Switches | 1 | AliExpress | $4.27 | $4.27 | [Link](https://www.aliexpress.com/item/1005006099736129.html) |
| Waveshare ESP32-S3-Zero | 1 | AliExpress | $7.01 | $7.01 | [Link](https://www.aliexpress.com/item/1005007004089798.html) |
| Rotary Encoder | 1 | AliExpress | $1.06 | $1.06 | [Link](https://www.aliexpress.com/item/1005007644083514.html) |
| PCB | 1 | JLCPCB | $4.00 | $4.00 | [Link](https://cart.jlcpcb.com/quote) |
| **Estimated total shipping** | 1 | | | **$11.18** | |
| **Grand Total** | | | | **$31.80** | |





