"""
TestMacro.py
============
THE ONLY FILE YOU NEED TO EDIT.

Edit the SETTINGS and the macro_sequence() function below, then run:

    py TestMacro.py

Available commands inside macro_sequence(macro):
    macro.move_mouse_abs(x, y)      move to absolute screen position
    macro.move_mouse_rel(dx, dy)    move relative to current position
    macro.keystroke(key)            press+release (use "_down"/"_up" to hold)
    macro.wait(n)                   wait n ms (+ universal delay)
    macro.tap(key, delay)           press, hold universal+delay ms, release

Keys can be mouse or keyboard: "mouse_left", "mouse_right", "mouse_middle",
"f8", "space", "enter", "a", "ctrl", ... Any key name works.

A universal delay is automatically added between EVERY command, and is also
added onto any delay parameter. Negative delays are fine; waits never go
below 0 and nothing crashes.

To repeat your sequence, wrap the commands in a for-loop inside
macro_sequence() — see the example below.
"""

from macro_engine import run_macro_loop


# ============================================================
# SETTINGS
# ============================================================

# Universal delay in ms, added after EVERY command and onto every
# delay parameter. Must not be negative (engine clamps it to >= 0).
UNIVERSAL_INPUT = 25

# Key that starts the macro. Any key name works: "f8", "F8", "ctrl", ...
START_INPUT = "f8"

# Key that stops (not pauses) the macro. Use "any" to stop on ANY
# keyboard key or mouse CLICK (mouse movement alone does not stop it).
END_INPUT = "f9"

# Countdown in ms after pressing the start key before the macro runs.
# 0 starts immediately. (Universal delay is added on top.)
START_DELAY_MS = 0


# ============================================================
# MACRO SEQUENCE — EDIT THIS
# ============================================================

# buy ce X=1221, Y=981 then X=1037, Y=1062

amount_to_spent = 50000
total_number = amount_to_spent // 50

vault_space = 480
used = 314
# round down
number_to_buy = (vault_space - used)//4

num_iterations = total_number // number_to_buy

def macro_sequence(macro):
    # Example: right-click at (900, 500), move 100px left, left-click,
    # repeated 10 times via a for-loop.


    # """
    for n in range(num_iterations):
        # buying
        for i in range(number_to_buy):                     # <- change 10 to whatever you need
            macro.move_mouse_abs(1221, 981)      # move to absolute position
            macro.keystroke("mouse_right")            # right-click (mouse button)


            # macro.delay(300)

            macro.move_mouse_abs(1037, 1062)         # move 100 px left (relative)
            macro.keystroke("mouse_left")             # left-click

        # go to vault
        macro.keystroke("q")
        macro.delay(300)  # wait for the vault to open

        # """

        #set to cradle tab
        macro.move_mouse_abs(1333, 206)
        macro.keystroke("mouse_left")

        # start deleting
        macro.move_mouse_abs(2342, 399)
        macro.keystroke("c")
        macro.move_mouse_abs(1693, 613)
        macro.keystroke("c")
        macro.move_mouse_abs(1901, 613)
        macro.keystroke("c")
        macro.move_mouse_abs(2112, 621)
        macro.keystroke("c")
        macro.move_mouse_abs(2337, 612)
        macro.keystroke("c")
        macro.move_mouse_abs(1691, 827)
        macro.keystroke("c")
        macro.move_mouse_abs(1912, 827)
        macro.keystroke("c")
        macro.move_mouse_abs(2120, 827)
        macro.keystroke("c")
        macro.move_mouse_abs(2339, 824)
        macro.keystroke("c")
        macro.move_mouse_abs(1689, 1035)
        macro.keystroke("c")
        macro.move_mouse_abs(1903, 1037)
        macro.keystroke("c")
        macro.move_mouse_abs(2123, 1044)
        macro.keystroke("c")
        macro.move_mouse_abs(2336, 1044)
        macro.keystroke("c")

        # scroll window with bar
        macro.move_mouse_abs(2468, 509)
        macro.keystroke("mouse_left")
        # macro.delay(100)  # wait for 

        macro.move_mouse_abs(1678, 448)
        macro.keystroke("c")
        macro.move_mouse_abs(1923, 450)
        macro.keystroke("c")
        macro.move_mouse_abs(2122, 452)
        macro.keystroke("c")
        macro.move_mouse_abs(2340, 446)
        macro.keystroke("c")
        macro.move_mouse_abs(1687, 657)
        macro.keystroke("c")
        macro.move_mouse_abs(1913, 661)
        macro.keystroke("c")
        macro.move_mouse_abs(2124, 654)
        macro.keystroke("c")
        macro.move_mouse_abs(2343, 656)
        macro.keystroke("c")
        macro.move_mouse_abs(1690, 871)
        macro.keystroke("c")
        macro.move_mouse_abs(1907, 863)
        macro.keystroke("c")
        macro.move_mouse_abs(2127, 872)
        macro.keystroke("c")
        macro.move_mouse_abs(2340, 865)
        macro.keystroke("c")
        macro.move_mouse_abs(1692, 1081)
        macro.keystroke("c")
        macro.move_mouse_abs(1907, 1083)
        macro.keystroke("c")
        macro.move_mouse_abs(2115, 1078)
        macro.keystroke("c")
        macro.move_mouse_abs(2343, 1083)
        macro.keystroke("c")

        # scroll bar
        macro.move_mouse_abs(2471, 603)
        macro.keystroke("mouse_left")
        # macro.delay(100)  # wait for the scroll action to complete

        macro.move_mouse_abs(1695, 537)
        macro.keystroke("c")
        macro.move_mouse_abs(1909, 548)
        macro.keystroke("c")
        macro.move_mouse_abs(2126, 545)
        macro.keystroke("c")
        macro.move_mouse_abs(2346, 536)
        macro.keystroke("c")
        macro.move_mouse_abs(1689, 750)
        macro.keystroke("c")
        macro.move_mouse_abs(1913, 750)
        macro.keystroke("c")
        macro.move_mouse_abs(2124, 751)
        macro.keystroke("c")
        macro.move_mouse_abs(2330, 752)
        macro.keystroke("c")
        macro.move_mouse_abs(1680, 971)
        macro.keystroke("c")
        macro.move_mouse_abs(1902, 964)
        macro.keystroke("c")
        macro.move_mouse_abs(2122, 967)
        macro.keystroke("c")
        macro.move_mouse_abs(2339, 961)
        macro.keystroke("c")

        # cradle button
        macro.move_mouse_abs(409, 1155)
        macro.hold("c", 3000)

        # armory button
        macro.keystroke("e")
        macro.delay(500)



    

    # --- more command examples -----------------------------------------
    # macro.tap("mouse_left", delay=150)    # hold click 60+150 ms
    # macro.tap("mouse_left", delay=-30)    # negative ok, never below 0
    # macro.keystroke("a")                  # press the 'a' key
    # macro.keystroke("f8")                 # press F8
    # macro.keystroke("mouse_left_down")    # hold left button...
    # macro.wait(500)                       # ...wait 500 ms (+ universal)...
    # macro.keystroke("mouse_left_up")      # ...then release it


# ============================================================
# ENTRY POINT — NO NEED TO EDIT BELOW
# ============================================================

if __name__ == "__main__":
    run_macro_loop(
        universal_ms=UNIVERSAL_INPUT,
        start_key=START_INPUT,
        end_key=END_INPUT,
        start_delay_ms=START_DELAY_MS,
        sequence_fn=macro_sequence,
    )
