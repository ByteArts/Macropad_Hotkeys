# MACROPAD Hotkeys example: MS FlightSim 2024 controls

from adafruit_hid.keycode import Keycode # REQUIRED if using Keycode.* values

from mouse import Mouse
from sleep import Sleep

app = {                      # REQUIRED dict, must be named 'app'
    'name' : 'FS Flight Controls', # Application name
    'order': 0,
    'timeout': 10,
    'macros' : [             # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row - AP controls ---------
        (0x0000ff, 'AP', [Keycode.CONTROL, Keycode.ONE]),         # toggle autopilot
        (0x0000ff, 'AP-ALT', [Keycode.CONTROL, Keycode.F4]),     # toggle alt mode
        (0x0000ff, 'AP-HEAD', [Keycode.CONTROL, Keycode.F5]),    # toggle head hold
        # 2nd row - TRIM ---------
        (0x06bf0c, 'torch', [Keycode.ALT, Keycode.F]),   # flashlite
        (0x06bf0c, 'TRIM UP', Keycode.K),                # elev trim up
        (0x06bf0c, 'TRIM DN', Keycode.I),                # elev trim down
        # 3rd row - ---------
        (0xffff00, 'P BRAKE', [Keycode.CONTROL, Keycode.SPACE]),    # park brake
        (0x00ff00, 'ZOOM+', [Keycode.SHIFT, Keycode.O]),            # zoom in
        (0x0000ff, 'ZOOM-', [Keycode.SHIFT, Keycode.U]),            # zoom out
        # 4th row - FLAPS ---------
        (0x00ff00, 'RETACT', [Keycode.CONTROL, Keycode.V]),    # retract flaps
        (0x00ff00, 'FL UP', [Keycode.V]),                      # flaps up
        (0xff0000, 'FL DN', [Keycode.B]),                      # flaps dn
        # Rotary Encoder ---
        (0x000000, None, Sleep()),
        (0x000000, None, Mouse(Mouse.WHEEL, -5)),
        (0x000000, None, Mouse(Mouse.WHEEL, 5)),
    ]
}