# Vibe coding some firmware because python is boring 🤑
# This is NCGAMEMAKING, I have changed just changed the pinout to fit according to my project.
import keypad
import touchio
from adafruit_midi.control_change import ControlChange
from microcontroller import pin

from kmk.extensions.media_keys import MediaKeys
from kmk.extensions.rgb import RGB, AnimationModes
from kmk.keys import KC
from kmk.kmk_keyboard import KMKKeyboard
from kmk.modules.encoder import EncoderHandler
from kmk.modules.midi import MidiKeys
from kmk.modules.potentiometer import PotentiometerHandler
from kmk.scanners import Scanner
from kmk.scanners.keypad import KeysScanner
from kmk.keys import make_key


# KMK doesn't have a scanner for touch pads, so here's a tiny one.
# Don't touch the pads while the board boots - they calibrate on startup!
class TouchScanner(Scanner):
    def __init__(self, pins):
        self.pads = [touchio.TouchIn(p) for p in pins]
        self.pressed = [False] * len(pins)

    @property
    def key_count(self):
        return len(self.pads)

    def scan_for_changes(self):
        for i, pad in enumerate(self.pads):
            touched = pad.value
            if touched != self.pressed[i]:
                self.pressed[i] = touched
                return keypad.Event(i + self.offset, touched)


keyboard = KMKKeyboard()
# These have to be created before we use KC.MIDI_NOTE / KC.VOLU below
midi = MidiKeys()
media_keys = MediaKeys()

keyboard.matrix = [
    # Touch pads 1-7 (keys 0-6)
    TouchScanner([pin.GPIO5, pin.GPIO10, pin.GPIO4, pin.GPIO9, pin.GPIO8, pin.GPIO2, pin.GPIO3]),
    # Switches SW1-SW3 (keys 7-9)
    KeysScanner([pin.GPIO13, pin.GPIO44, pin.GPIO12], value_when_pressed=False, pull=True),
]

#This here is the new function i added like a sustain button for the piano
def sustain_on(key, keyboard, *args):
    midi.send(ControlChange(64, 127))#turns it on

def sustain_off(key, keyboard, *args):#and off
    midi.send(ControlChange(64, 0))

SUSTAIN = make_key(on_press=sustain_on, on_release=sustain_off)

keyboard.keymap = [[
    KC.MIDI_NOTE(60), KC.MIDI_NOTE(62), KC.MIDI_NOTE(64), KC.MIDI_NOTE(65),
    KC.MIDI_NOTE(67), KC.MIDI_NOTE(69), KC.MIDI_NOTE(71),
    KC.MIDI_NOTE(36), KC.MIDI_NOTE(38), SUSTAIN,  # kick, snare, hi-hat
]]

# Rotary encoder controls your computer's volume
encoder = EncoderHandler()
encoder.pins = ((pin.GPIO7, pin.GPIO1, None),)  # A = TX, B = RX, no button
encoder.map = [((KC.VOLD, KC.VOLU, KC.NO),)]

# Sliders send MIDI CC 1 (mod wheel) and CC 7 (volume)
sliders = PotentiometerHandler()
sliders.pins = (
    (pin.GPIO6, lambda state: midi.send(ControlChange(1, state.position))),
    (pin.GPIO11, lambda state: midi.send(ControlChange(7, state.position))),
)

keyboard.modules = [midi, encoder, sliders]
keyboard.extensions = [
    media_keys,
    RGB(pixel_pin=pin.GPIO43, num_pixels=3, val_default=80, animation_mode=AnimationModes.RAINBOW),
]

if __name__ == '__main__':
    keyboard.go()
