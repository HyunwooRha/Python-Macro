
"""
TestMousePosition.py
====================
Press COMMA (,) to print the current mouse coordinates.
Press ESC to exit.
"""

from pynput import mouse, keyboard

# Change this to any supported keyboard key.
TRIGGER_KEY = ","

mouse_controller = mouse.Controller()


def on_press(key):
    try:
        if key.char == TRIGGER_KEY:
            x, y = mouse_controller.position
            print(f"macro.move_mouse_abs({x}, {y})")
            print(f"macro.keystroke(\"c\")")

    except AttributeError:
        if key == keyboard.Key.esc:
            print("Exiting position tracker.")
            return False


print(f"Mouse position tracker ready. Press '{TRIGGER_KEY}' to log coordinates.")
print("Press ESC to exit.")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
