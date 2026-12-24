# Simple configurable mouse/keyboard macro (Windows)

This macro runs a sequence you define in **TestMacro.py** — the only file
you need to edit.

## Install

Open PowerShell in this folder and run:

```powershell
py -m pip install -r requirements.txt
```

## Configure

Everything is edited in `TestMacro.py`:

- `UNIVERSAL_INPUT` — delay in ms added after **every** command and onto
  every delay parameter. Waits never go below 0; negative values are clamped.
- `START_INPUT` — key that starts the macro (e.g. `"f8"`).
- `END_INPUT` — key that stops the macro (e.g. `"f9"`), or `"any"` to stop
  on any keyboard key or mouse click (mouse movement alone does not stop it).
- `START_DELAY_MS` — countdown after pressing the start key.

To repeat your sequence, wrap the commands in a `for` loop inside
`macro_sequence()`.

Available commands:

| Command | Effect |
| --- | --- |
| `macro.move_mouse_abs(x, y)` | Move to absolute screen position |
| `macro.move_mouse_rel(dx, dy)` | Move relative to current position |
| `macro.keystroke(key)` | Press + release (add `_down`/`_up` to hold) |
| `macro.wait(n)` | Wait `n` ms + universal delay |
| `macro.hold(key, delay)` | Press, hold universal + `delay` ms, release |

Keys can be mouse buttons (`"mouse_left"`, `"mouse_right"`, `"mouse_middle"`)
or keyboard keys (`"f8"`, `"space"`, `"enter"`, `"a"`, `"ctrl"`, ...).

## Run

```powershell
py TestMacro.py
```

Press the start key to begin, the stop key to stop. Ctrl+C also stops it.

## Notes

- Coordinates are absolute desktop pixels.
- `pynput` and Windows scheduling cannot guarantee exact millisecond timing.
- Use only where you are permitted to automate input.
