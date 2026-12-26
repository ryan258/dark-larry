# Dark Larry Roadmap

Current version: **5.2.0** (Ren'Py 8.6.2). See [spec.md](spec.md) for design rules and [README.md](README.md) for play and verification commands.

## Completed

- **v1–v2 • Two-Night Lounge Adventure (`Short Game`)**
  - Lounge comedy (Night One), VIP room and curtain thriller (Night Two) with both endings (Spotlight and Coat).
  - Night Two hurries Larry along: Vesper vouches on the third ask without a mint, Sal hands over the wristband without the token, and unused items carry into the VIP room.
  - Persistent title-screen change after Ending B, HUD top bar clickable during dialogue, and napkin side stories including the birthday cake order.
- **v3 • Full Three-Act Campaign (`Start Game`)**
  - Six additional club locations across Acts I and II (`marquee`, `kitchen`, `stage`, `coat check`, `dance hall`, `projection`) with free travel and alternative item shortcuts to bypass every optional puzzle board.
  - Act III (`The Last Bus`) opening all six locations together with three passenger choices reflecting the curtain decision.
  - Full-body walking, approach/cancel controls (`Space`, `Esc`, right-click, `M` instant toggle) and visiting guests (`Ruby`, `Gloria`, `Kit`) across both Fridays.
- **v4 • Date Night (First Dates)**
  - Standalone **Date Night** mode and campaign date book (`B`) for Ruby, Gloria, Kit and Vesper across eight new locations.
  - Animated close-ups for all 32 date activities, three endings per date, visit-order replay (`P`) and animated romantic endings (`R`).
- **v5.2.0 • Second Dates & Optional Persona Chat**
  - Four unlockable second dates (`5`–`8`) with return outfits, branching dialogue, animated activities and paired endings, remembering the qualifying first-date answers.
  - Optional OpenRouter-backed persona chat (`Y`) with macOS dictation/speech support, private `.env` config (`.env.example` template, excluded from git and builds) and offline unit tests (`tests/test_weekend_chat.py`).
  - macOS launcher (`Play Dark Larry.command`), offline art generators in `tools/`, preview media in `docs/`, and 26 automated Ren'Py playtest cases.

## Verification Baseline

- `python3 tests/test_weekend_chat.py`: 3/3 passed.
- Ren'Py `lint`: 0 errors (594 dialogue blocks, 50 images, 35 screens).
- Ren'Py `test --savedir /tmp/dark-larry-test`: 26/26 test cases, 384/384 assertions passed.

## Next / Candidate Work (Not Yet Committed to Scope)

- Playtest polish pass on Act III pacing and second-date choice feedback.
- Cross-platform verification of `Play Dark Larry.command` alternative / Windows launch instructions.
- Optional: set `config.check_conflicting_properties = True` (advised by Ren'Py lint) and clean up any flagged screen properties.
- Optional: update `.gitnexus` index if code-search metadata is refreshed (`--index-only`).
