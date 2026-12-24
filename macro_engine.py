"""
macro_engine.py
===============
The engine that powers the macro. You do NOT need to edit this file.
All configuration and macro logic lives in TestMacro.py.

Rules the engine enforces:
- Every command waits UNIVERSAL_DELAY_MS after it runs, so there is always
  a delay between two commands (including between move_mouse_abs and
  move_mouse_rel).
- Commands that take a delay parameter (wait, hold) wait
  (universal + parameter) in total.
- Negative delay values are allowed but the combined wait never goes below
  0; nothing crashes.
- keystroke() and hold() accept mouse and keyboard inputs, e.g.
  "mouse_left", "mouse_right_down", "f8", "a", "space", "enter".
"""

import time
import threading

from pynput.mouse import Controller as MouseController
from pynput.mouse import Button as MouseButton
from pynput.mouse import Listener as MouseListener
from pynput.keyboard import Controller as KeyboardController
from pynput.keyboard import Key
from pynput.keyboard import Listener as KeyboardListener


class MacroStopped(Exception):
    """Raised internally when the user requests a stop."""


class Macro:
    """Macro engine. Create it with a universal delay in milliseconds."""

    _MOUSE_BUTTONS = {
        "mouse_left": MouseButton.left,
        "mouse_right": MouseButton.right,
        "mouse_middle": MouseButton.middle,
    }

    def __init__(self, universal_delay_ms=60):
        self.mouse = MouseController()
        self.keyboard = KeyboardController()
        self.stop_event = threading.Event()
        self._held = set()
        try:
            self._universal_ms = max(0, int(universal_delay_ms))
        except (TypeError, ValueError):
            self._universal_ms = 60

    # ---------------------------------------------------------- stop control

    def request_stop(self):
        self.stop_event.set()

    def check_stop(self):
        if self.stop_event.is_set():
            raise MacroStopped()

    def _check_stop(self):
        self.check_stop()

    # ---------------------------------------------------------- delay handling

    def _wait_ms(self, ms):
        """Wait ms milliseconds while remaining responsive to the stop key."""
        try:
            ms = int(ms)
        except (TypeError, ValueError):
            ms = 0
        if ms < 0:
            ms = 0
        deadline = time.perf_counter_ns() + ms * 1_000_000
        while True:
            self._check_stop()
            remaining = deadline - time.perf_counter_ns()
            if remaining <= 0:
                return
            time.sleep(min(remaining / 1_000_000_000, 0.01))

    def wait(self, n):
        """Wait n milliseconds PLUS the universal delay (never below 0)."""
        self._wait_ms(self._universal_ms + n)

    def _command_delay(self):
        """Universal delay inserted after every command."""
        self._wait_ms(self._universal_ms)

    # ---------------------------------------------------------- key parsing

    def _resolve(self, key):
        """Return (kind, object, action) for a key name.

        kind:   "mouse" or "keyboard"
        action: "press", "down" or "up" (from a _down / _up suffix)

        Accepts: "mouse_left", "mouse_right_down", "mouse_left_up",
        "f8", "space", "enter", "a", ...
        """
        if not isinstance(key, str):
            raise ValueError(f"Key must be a string, got {key!r}")

        name = key.strip().lower().replace(" ", "_").replace("-", "_")

        action = "press"
        if name.endswith("_down"):
            name = name[:-5]
            action = "down"
        elif name.endswith("_up"):
            name = name[:-3]
            action = "up"

        if name in self._MOUSE_BUTTONS:
            return ("mouse", self._MOUSE_BUTTONS[name], action)

        if name.startswith("keyboard_"):
            name = name[len("keyboard_"):]

        special = getattr(Key, name, None)
        if special is not None:
            return ("keyboard", special, action)

        if len(name) == 1:
            return ("keyboard", name, action)

        raise ValueError(
            f"Unknown key {key!r}. Use mouse_left / mouse_right / mouse_middle, "
            f"a key name like f8 / space / enter, or a single character."
        )

    def _controller_for(self, kind):
        return self.mouse if kind == "mouse" else self.keyboard

    def _press(self, kind, obj):
        controller = self._controller_for(kind)
        controller.press(obj)
        self._held.add((controller, obj))

    def _release(self, kind, obj):
        controller = self._controller_for(kind)
        try:
            controller.release(obj)
        finally:
            self._held.discard((controller, obj))

    # ---------------------------------------------------------- commands

    def delay(self, ms):
        self._wait_ms(ms)

    def move_mouse_abs(self, x, y):
        """Move the mouse to absolute screen position (x, y) in pixels."""
        self._check_stop()
        self.mouse.position = (int(x), int(y))
        self._command_delay()

    def move_mouse_rel(self, dx, dy):
        """Move the mouse by (dx, dy) pixels relative to its current position."""
        self._check_stop()
        self.mouse.move(int(dx), int(dy))
        self._command_delay()

    def hold(self, key, delay=0):
        """Press and release `key`, holding it for universal + delay ms.

        `key` can be a mouse button ("mouse_left") or keyboard key ("f8").
        `delay` may be negative, but the total hold is never below 0 ms.
        """
        kind, obj, _ = self._resolve(key)
        self._check_stop()
        self._press(kind, obj)
        try:
            self._wait_ms(self._universal_ms + delay)
        finally:
            self._release(kind, obj)
        self._command_delay()

    def keystroke(self, key):
        """Press/release `key`, or hold/release it using a _down / _up suffix.

        Examples: keystroke("mouse_left"), keystroke("f8"),
                  keystroke("mouse_left_down") ... wait ... keystroke("mouse_left_up")
        """
        kind, obj, action = self._resolve(key)
        self._check_stop()
        if action != "up":
            self._press(kind, obj)
        if action != "down":
            self._release(kind, obj)
        self._command_delay()

    def release_all(self):
        """Release anything still held (safety cleanup)."""
        for controller, obj in list(self._held):
            try:
                controller.release(obj)
            except Exception:
                pass
        self._held.clear()


# ======================================================================
#  Runner — start/end key handling. Called from TestMacro.py.
# ======================================================================

def _normalize(name):
    return str(name).strip().lower().replace(" ", "_").replace("-", "_")


def _key_matches(key_event, wanted):
    """Does a pynput keyboard event match the wanted key name (e.g. 'f8')?"""
    if wanted == "any":
        return True
    event_name = getattr(key_event, "name", None)
    if event_name is None:
        char = getattr(key_event, "char", None)
        event_name = char if char else ""
    return _normalize(event_name) == wanted


def run_macro_loop(universal_ms, start_key, end_key, start_delay_ms, sequence_fn):
    """Wait for the start key, run sequence_fn(macro) once, and stop when
    the end key is pressed (or any key/click if end_key='any').

    To repeat your sequence, put a for-loop inside sequence_fn() in
    TestMacro.py.
    """
    macro = Macro(universal_ms)
    start_key = _normalize(start_key)
    end_key = _normalize(end_key)

    print("Mouse macro ready.")
    print(f"Universal delay: {macro._universal_ms} ms")
    if end_key == "any":
        print("Stop key: ANY keyboard key or mouse click")
    else:
        print(f"Stop key: {end_key.upper()}")
    print(f"Press {start_key.upper()} to start...")

    # ---- phase 1: wait for the start key
    started = threading.Event()

    def on_start_press(key):
        if _key_matches(key, start_key):
            started.set()
            return False
        return True

    start_listener = KeyboardListener(on_press=on_start_press)
    start_listener.start()
    try:
        while not started.is_set():
            time.sleep(0.05)
    except KeyboardInterrupt:
        print("Exiting before start.")
        start_listener.stop()
        return
    finally:
        start_listener.stop()

    # ---- phase 2: arm the stop key(s)
    def on_end_press(key):
        if _key_matches(key, end_key):
            macro.request_stop()
            return False
        return True

    end_listener = KeyboardListener(on_press=on_end_press)

    if end_key == "any":
        def on_end_click(x, y, button, pressed):
            if pressed:
                macro.request_stop()
                return False
            return True
        mouse_listener = MouseListener(on_click=on_end_click)
        mouse_listener.start()
    else:
        mouse_listener = None

    end_listener.start()

    # ---- phase 3: countdown, then run the sequence
    try:
        if start_delay_ms > 0:
            print(f"Starting in {start_delay_ms / 1000:g} seconds...")
            macro.wait(start_delay_ms)

        macro.check_stop()
        sequence_fn(macro)

        print("Macro completed.")

    except MacroStopped:
        print("Stopped by stop key.")

    except KeyboardInterrupt:
        print("Stopped with Ctrl+C.")

    finally:
        macro.release_all()
        end_listener.stop()
        if mouse_listener is not None:
            mouse_listener.stop()
        print("All held inputs released. Exiting.")
