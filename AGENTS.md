# Dark Larry

Ren'Py 8 adventure: a three-act point-and-click comedy that turns into a psychological thriller, with optional **Date Night** first and second dates (plus opt-in local persona chat). **Short Game** keeps the original two-night adventure. A local, single-user personal project. `spec.md` is the source of truth; `README.md` has the run, lint and test commands; `roadmap.md` tracks completed milestones and open ideas.

## Where things go

- `game/script.rpy`: start, game loop, win card
- `game/state.rpy`: all state and helper functions
- `game/dialogue_lounge.rpy`: every lounge line and puzzle rule, for both nights
- `game/vip_room.rpy`: night two past the rope, its screens and both endings (script: `night-two.md`)
- `game/screens_lounge.rpy`: the room, HUD and inventory
- `game/screens.rpy`, `game/gui.rpy`: dialogue box, title, save/load and confirm screens, and their values
- `game/assets_stub.rpy`: every image definition; `game/images/` holds the art (art rules: spec section 7)
- `game/blocking.rpy`: walk paths, character marks, gait and arrival controls
- `game/shift.rpy`: campaign boards, interludes and handoffs
- `game/house.rpy`: Act I/II travel, scenery, conversations and alternative solutions
- `game/flirting.rpy`: two-Friday guest conversations and choices
- `game/last_bus.rpy`: Act III and passenger outcomes
- `game/dates.rpy`: Date Night invitations, travel, interaction screens and outcome cards
- `game/date_stories.rpy`: first-date scripts, decision weights and twelve conclusions
- `game/second_dates.rpy`: unlockable second dates, outfits, branching scenes and outcomes
- `game/personas.rpy`: optional persona chat UI, dictation prompt and `.env`-backed session handling
- `game/python-packages/weekend_chat.py`: offline-safe OpenRouter/macOS dictation adapter (no network on import)
- `game/testcases.rpy`: the automated Ren'Py playtest suite (26 cases)
- `tests/test_weekend_chat.py`: offline unit tests for the persona chat adapter
- `tools/`: offline Python asset and preview generators for rooms, cast, guests and dates

## Rules

- After any change under `game/`, run `python3 tests/test_weekend_chat.py`, lint **and** test, with the `--savedir` shown in the README. Ren'Py still writes test autosaves and `persistent` to `game/saves/`. Lint does not catch screen crashes.
- Never let the player lose an item they still need, or let Suave leave 0-100.
- New state needs both a `default` and a line in `reset_lounge_state()`, or Play Again will not reset it.
- Keep to the spec's scope: no unrequested rooms, audio, external packages or required network access. Keep `.env` untracked and out of builds. Nothing from night two may show in night one.
- Ryan stages, commits, pushes and publishes, unless he names that action.

## Ren'Py traps already hit here

- Square brackets in text are variable lookups. Write `[[H]` to show `[H]`.
- An unsized `Solid` fills everything below and to the right of it. Always give it `xysize`.
- Brighten with `matrixcolor=BrightnessMatrix(x)`; `brightness=` crashes.
- `call screen` hides the screen when it returns, so the loop re-shows the room with `interactive=False`.
- While a line is typing, its text takes the first click anywhere below it. So during dialogue the say screen draws the top bar (`hud_topbar`) itself; the room only draws it when interactive.

## Finding callers

GitNexus cannot parse `.rpy`; its index holds only file names and spec headings. Use `rg` to find callers. If you re-index, pass `--index-only` so it does not write its instructions back into this file.
