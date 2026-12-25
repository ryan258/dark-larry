# Dark Larry

Ren'Py 8 adventure: a comedy (night one) that turns into a psychological thriller (night two). A local, single-user personal project. `spec.md` is the source of truth; `README.md` has the run, lint and test commands.

## Where things go

- `game/script.rpy`: start, game loop, win card
- `game/state.rpy`: all state and helper functions
- `game/dialogue_lounge.rpy`: every lounge line and puzzle rule, for both nights
- `game/vip_room.rpy`: night two past the rope, its screens and both endings (script: `night-two.md`)
- `game/screens_lounge.rpy`: the room, HUD and inventory
- `game/screens.rpy`, `game/gui.rpy`: dialogue box, title, save/load and confirm screens, and their values
- `game/assets_stub.rpy`: every image definition; `game/images/` holds the art (art rules: spec section 7)
- `game/testcases.rpy`: the automated playtest

## Rules

- After any change under `game/`, run lint **and** test, with the `--savedir` shown in the README so tests stay out of real saves. Lint does not catch screen crashes.
- Never let the player lose an item they still need, or let Suave leave 0-100.
- New state needs both a `default` and a line in `reset_lounge_state()`, or Play Again will not reset it.
- Keep to the spec's scope: no new rooms, audio or packages unless Ryan asks. Nothing from night two may show in night one.
- Ryan stages, commits, pushes and publishes, unless he names that action.

## Ren'Py traps already hit here

- Square brackets in text are variable lookups. Write `[[H]` to show `[H]`.
- An unsized `Solid` fills everything below and to the right of it. Always give it `xysize`.
- Brighten with `matrixcolor=BrightnessMatrix(x)`; `brightness=` crashes.
- `call screen` hides the screen when it returns, so the loop re-shows the room with `interactive=False`.
- While a line is typing, its text takes the first click anywhere below it. So during dialogue the say screen draws the top bar (`hud_topbar`) itself; the room only draws it when interactive.

## Finding callers

GitNexus cannot parse `.rpy`; its index holds only file names and spec headings. Use `rg` to find callers. If you re-index, pass `--index-only` so it does not write its instructions back into this file.
