# Project Spec: Dark Larry (Leisure Suit Larry × Ren'Py)

**Version:** 5.2.0
**Engine:** Ren'Py (8.x, Python 3)  
**Target Platform:** Local Desktop (macOS / Windows)  
**Genre:** Point-and-click comedy (V1, night one) that turns into a psychological thriller (V2, night two)  
**Scope:** 8 main locations, 16 date locations, 3 acts, 6 optional puzzle boards, 2 curtain routes and 3 final passenger choices. No custom shaders, no audio dependencies, no external packages.

---

## 1. Core Objective
Build a point-and-click adventure around the original Short Game. The player explores the lounge, trades items, works two shifts and recovers from mistakes. The first Friday plays as comedy. The second repeats familiar beats until they stop being funny.

### Full campaign

The full campaign supersedes the original two-room flow in sections 4–6 and 10. Keep the two-room route intact under Short Game. The original inventory slots remain available in those rooms. In the additional rooms a separate list of finds automatically offers relevant objects at their destinations. Each act resets that list. The first birthday order and completed shifts carry over.

| Act | Location | Interactive scenery |
| --- | --- | --- |
| I | Marquee | Fuse box, glass doors, bus stop |
| I | Kitchen | First aid, shaker, drawers |
| I | Stage | Trunk, playbill, mirror |
| II | Coat check | Claim slips, coats, lamp |
| II | Dance hall | Left speaker, dance floor, clock |
| II | Projection | Archive, projector, applause controls |

Each full campaign shift has a second conversation target in every room. Ruby moves from the marquee to the dance hall, Gloria from the kitchen to the projection booth, and Kit from the stage to the coat check. Each guest has an independent opening and second encounter. Save these choices across Fridays and clear them on replay. Allow a second-Friday introduction if the first was missed. Chatting adds interactions without affecting Suave, inventory, job progress or ending availability. Keep the last act's empty rooms.

Allow free travel within each trio. Unlock all six in Act III after either curtain outcome. The player can skip every board by bringing the appropriate object from a different room. Combine the slide, film and recording at the projector to recover the address, collect fare and return to the bus stop. The signal unlocks the shared ride. Each passenger choice reflects the curtain decision. Preserve the scoreless coat ending and the spotlight replay card.


Start Game inserts The Neon Sign, The House Special and The Floor Show before the first scorecard. After the five VIP introductions, The Coat Check, Last Call and The Applause precede house duty. Short Game retains the original sequence below. Both routes offer the napkin for room actions and optional conversations, including a birthday order worth up to 15 extra Suave per Friday. The first order carries into night two. Play Again resets both nights and keeps the route.

Board progress, selections and handoffs belong to the save. Count completed board moves toward the evening's interactions. Hints and confirmed handoffs cost no Suave. Never require real-time reactions. Preserve the ending choice after any combination of solves and handoffs.

### Date Night

The title menu offers four first dates with four unlockable follow-ups. During either campaign shift, B opens the same book with Vesper available and other guests unlocked through conversation. Keep all story outcomes independent of the campaign score, inventory, movement, position and ending routes. Carry date progress across Fridays, clear it on a fresh game and allow replay.

Keep exploration walkable. When Larry reaches a landmark, play its close-up through the question and choices, then show the response animation during the exchange. Each of the 32 activities uses a four-second loop at 12 fps. Generate the prompt and reply sheets with `python3 tools/outing.py` and the preview with `python3 tools/outing_preview.py`. Each sheet holds eight columns and six rows of 256 × 108 pixel frames. All endings let the player replay the chosen clips in visit order without changing the score.

Every date has two illustrated scenes with two landmarks each. Visit each pair in either order. The four answers earn 0–2 points each. Totals 0–2, 3–5 and 6–8 lead to distinct comic, friendly and romantic conclusions. The second stop also responds to a specific first-stop choice. Use date-specific outfits in the book, portrait and scene, preserving the club artwork outside Date Night. Keep the club's movement controls. A romantic outcome plays a handclasp, dance and kiss with a replay action on the result card. The other outcomes omit all three. Generate the date costumes and twelve paired sequences offline with `tools/romance.py`. Each couple shares one 12-column sheet of 128 × 96 pixel cels at 12 fps. Render the comparison GIF with `tools/romance_preview.py`. Author the WebP backgrounds offline with `tools/date_art.py`.

Second dates use slots 4–7 and keys 5–8. Unlock each on a romantic first ending and preserve that history separately when a player replays the first date. Each has a new outfit, two illustrated locations, four activities, branching dialogue, a choice-dependent transition and three outcomes. Generate return outfits, backgrounds, activity sheets and paired animations with `python3 tools/seconds.py`. Render the preview with `python3 tools/seconds_preview.py`.

Optional persona chat uses Y. Never require a connection to play. The player must send each turn explicitly. Keep credentials in the project root’s ignored .env and out of saves. Limit conversation memory to four pairs per outing. See README for provider routing, dictation and privacy.

## 2. Architecture & File Structure

```text
game/
├── script.rpy          # Entry point, label start, game loop router
├── state.rpy           # Default variables, helper Python functions
├── screens_lounge.rpy  # Clickable room screen, HUD overlay, inventory bar
├── dialogue_lounge.rpy # All NPC dialogue trees, item inspection text, fail states
├── vip_room.rpy        # Night two past the rope: VIP room, curtain view, both endings
├── assets_stub.rpy     # Every image definition; layers the art in images/ into the room
├── images/             # 16-bit-style WebP art: characters, lounge, props, icons, title and win scenes
├── screens.rpy         # Dialogue box, title, save/load and confirm screens
├── gui.rpy             # The few GUI values screens.rpy reads
├── options.rpy         # Game name, version, window size, save folder
├── blocking.rpy        # Walk paths, character marks, gait and arrival controls
├── dates.rpy           # Invitations, travel, interaction screens and outcome cards
├── date_stories.rpy    # Date scripts, decision weights and twelve conclusions
├── flirting.rpy        # Two-Friday guest conversations and choices
├── house.rpy           # Travel, scenery, conversations and alternative solutions
├── last_bus.rpy        # Act III and passenger outcomes
├── personas.rpy        # Optional persona chat UI and .env-backed session flow
├── second_dates.rpy    # Unlockable second dates and outcomes
├── shift.rpy           # Campaign boards, interludes and help
├── python-packages/    # weekend_chat.py offline-safe OpenRouter/dictation adapter
└── testcases.rpy       # Automated playtest of sections 9.1 and 10.5

tests/
└── test_weekend_chat.py # Offline unit tests for weekend_chat.py

tools/                  # Offline generators for rooms, cast, guests, dates and preview GIFs
```

The title, save/load, confirm and win screens share one gold-edged plaque style. Preferences uses Ren'Py's plain built-in fallback.

---

## 3. State Schema (`state.rpy`)

All mutable game state uses Ren'Py `default` statements so save/load and rollback work automatically.

### 3.1 Core State
| Variable | Type | Default | Purpose |
| :--- | :--- | :--- | :--- |
| `current_room` | `str` | `"lounge"` | `"lounge"`, `"vip"` or `"curtain"`; picks the screen and the hint |
| `suave` | `int` | `10` | Player score; clamped to `0..100` |
| `inventory` | `list[str]` | `[]` | Ordered list of held item IDs (`"pocket_mint"`, `"brass_token"`, `"vip_wristband"`) |
| `selected_item` | `str \| None` | `None` | Currently armed item ID for `Use [Item] on [Target]` |
| `status_message` | `str` | opening prompt | Short transient HUD feedback line (pickups, score delta, invalid use) |
| `show_hint` | `bool` | `False` | Toggleable subtle objective hint in HUD |
| `flags` | `dict[str, bool]` | `{...}` | Idempotent progress flags (see below) |
| `fail_counts` | `dict[str, int]` | `{}` | Tracks repeated mistakes (wrong items are counted per hotspot + item) for escalating comedy lines |
| `turns_taken` | `int` | `0` | Counts meaningful room interactions (shown on win card) |

Required `flags` keys (all `False` at start):
- `picked_mint`
- `picked_token`
- `talked_sal_intro`
- `talked_vesper_intro`
- `vesper_approved`
- `got_wristband`
- `door_unlocked`

### 3.2 Night Two State
- `night = 1` — `1` is the comedy, `2` is night two. Night two changes the lines and adds two shortcuts (section 10.3); every night-one solution still works.
- `night_one = None` — The night-one win (`suave`, `rank`, `moves`, `fails`), kept so the Larry in the spotlight can recite it.
- `vip_clicks = {}` — Times each VIP room target was clicked. Five different targets start house duty.
- Extra `flags`: `house_duty`, `placed_mint`, `placed_token`, `curtain_warned`.
- `persistent.larry_left = False` — `True` after the coat ending, until the next Start Game. Hides Larry on the title screen.

### 3.3 Helper Functions
- `add_item(item_id)`: Appends to `inventory` if absent; updates `status_message`.
- `remove_item(item_id)`: Removes from `inventory` if present; clears `selected_item` if it matched.
- `has_item(item_id) -> bool`: Membership check.
- `adjust_suave(delta, reason="")`: Adds `delta`, clamps `suave` to `[0, 100]`, updates `status_message` with formatted delta (e.g., `"+10 Suave"`).
- `select_item(item_id)`: Toggles `selected_item` (clicking the already-selected item cancels selection).
- `clear_selection()`: Sets `selected_item = None`.
- `record_fail(key) -> int`: Increments `fail_counts[key]` and returns the new count for escalating fail-forward dialogue.
- `get_hint() -> str`: Derives one short, non-spoiler nudge from `flags` and `inventory`.

---

## 4. Room Layout, Hotspots & Interaction Model (`screens_lounge.rpy`)

### 4.1 Virtual Canvas & Spatial Layout (`1280 × 720`)
Every hotspot carries a text label as well as its art, so targets are always clear:

```text
+-------------------------------------------------------------------+ (0,0)
| HUD: SUAVE 10/100·Rank | Hint [H] | Status Toast      [Save][Load][Q] | y=0..64
+-------------------------------------------------------------------+
| [Coat Rack]       [Bar Counter / Dish]           [VIP Velvet Rope]|
|                   (Sal - Bartender)               (Exit Gate)     |
|                                                                   |
|                        [Open Lounge Floor]                        |
|                                                                   |
|    [Velvet Booth]                                                 |
|    (Vesper - Patron)                                              |
|    (Booth Cushion / Token)                                        |
+-------------------------------------------------------------------+ y=580
| INVENTORY: [ 1: Pocket Mint ] [ 2: Brass Token ] [ 3: Empty ]     | y=580..720
+-------------------------------------------------------------------+ (1280,720)
```

### 4.2 Interactive Hotspots (Strictly Scoped)
| Hotspot ID | Type | Default Action (No Item) | Accepted Item(s) |
| :--- | :--- | :--- | :--- |
| `sal` | NPC 1 | Talk to Sal (bartender) | `brass_token` (trade for wristband once approved) |
| `vesper` | NPC 2 | Talk to Vesper (patron) | `pocket_mint` (fresh breath beat → approval) |
| `bar_dish` | Pickup | Inspect / take `pocket_mint` | Any → comedic rejection |
| `booth_cushion` | Pickup | Inspect / take `brass_token` | Any → comedic rejection |
| `vip_rope` | Puzzle Gate | Inspect locked VIP Lounge rope | `vip_wristband` (win trigger when `vesper_approved`) |

*(Optional non-blocking background click cancels `selected_item` if active.)*

### 4.3 Controls & Accessibility

In both modes, direct room actions route through the approach step in `blocking.rpy`. Render Larry at his saved foot position, take a clear route along the front of the set, then face the selected target. A click on open floor repositions Larry without charging a turn. While walking, Space or a click finishes the approach. Esc or right-click cancels it before any puzzle changes. M toggles instant travel. Navigation between sets uses direct scene changes.

The three guest sprites and dialogue portraits use `guests.webp`, authored with `tools/guests.py`. The 8-frame left/right gait, standing and reach frames and supporting cast live in `cast.webp`. Generate the atlas with `tools/cast.py`. The VIP guests use full-body poses. Sal and Vesper keep their behind-the-counter and seated art in the lounge. Room-specific approach marks keep the player next to the cast. Act III retains intentionally vacant rooms.

- **Left-click hotspot** (no item selected): Inspect / Talk / Pick up.
- **Left-click inventory slot**: Arms/selects that item; visual border highlights it and cursor/HUD prompt shows `Using: [Item Name]`.
- **Left-click hotspot** (item selected): Attempts `Use [Item] on [Target]`, then clears `selected_item` automatically.
- **Right-click / `Esc` / click active slot**: Cancels `selected_item`.
- **Keyboard shortcuts**: `1`–`3` select inventory slots, `H` toggles hint bar, mouse wheel/PageUp rollback stays active. Save and load use the HUD buttons (Ren'Py has no default save/load keys; `S` takes a screenshot).
- Every hotspot and inventory slot has `alt` text for Ren'Py self-voicing (`V`).
- No text parser or typing required.

---

## 5. Content, Puzzle Chain & Fail-Forward Loop (`dialogue_lounge.rpy`)

### 5.1 Tone & Voice
Classic late-80s Sierra *Leisure Suit Larry* lounge comedy: earnest, painfully overconfident protagonist trying to look effortlessly cool in a velvet booth. Sharp punchlines, escalating reactions to repeated mistakes, PG-13 safe.

### 5.2 Collectible Items (3 Total)
| Item ID | Display Name | Source | Consumed? |
| :--- | :--- | :--- | :--- |
| `pocket_mint` | Pocket Mint | `bar_dish` (free pickup) | Yes (on `vesper`) |
| `brass_token` | Brass Token | `booth_cushion` (free pickup) | Yes (on `sal`, only after `vesper_approved`) |
| `vip_wristband` | VIP Wristband | Granted by `sal` | No (used on `vip_rope` to win) |

### 5.3 Critical Path (Zero Soft-Locks)
1. **Pick up `pocket_mint`** from `bar_dish` → `picked_mint = True`, `+5 Suave`.
2. **Pick up `brass_token`** from `booth_cushion` → `picked_token = True`, `+5 Suave`.
3. **Use `pocket_mint` on `vesper`** → Consumes `pocket_mint`, `vesper_approved = True`, `+15 Suave`. Vesper gives the VIP password/nod and tells you to mention her to Sal.
4. **Use `brass_token` on `sal`** (requires `vesper_approved == True`) → Consumes `brass_token`, grants `vip_wristband`, `got_wristband = True`, `+20 Suave`.
5. **Use `vip_wristband` on `vip_rope`** → Sets `door_unlocked = True`, `+30 Suave`, routes to `label lounge_win`.

*(Starting at `10`, optimal path finishes around `85 Suave`; optional flavor/fail beats can drop or raise it inside `[0, 100]`.)*

### 5.4 Fail-Forward Rules & Invariants
- **Talk to `vesper` before `vesper_approved`**: She politely recoils from your lounge-coffee breath (`-5 Suave`, first fail only or capped at floor `0`), hinting you need a mint.
- **Talk to `sal` before `vesper_approved`**: He roasts your suit and explains the VIP Lounge only takes wristbands for patrons *someone inside vouches for* — and a "vintage house token" for the band.
- **Use `brass_token` on `sal` before `vesper_approved`**: Sal slides the token **back** to you (item NOT consumed), cracks a joke, `-2 Suave`. Zero soft-lock.
- **Inspect `vip_rope` without `vip_wristband`**: Bouncer-style velvet rope narration explaining what's missing (`0` penalty).
- **Use wrong item on any hotspot**: Bespoke short gag the first time, then two escalating repeat lines, `-2 Suave` (clamped at `0`), item is **never** lost.
- **Repeat clicks after pickup**: Short dry reminder ("Nothing left but lint and regret.") with no penalty.

### 5.5 Dialogue Tree Requirements
- Every NPC has:
  - First-time intro dialogue (`talked_*_intro`)
  - Repeat dialogue that escalates or reflects current progress (`fail_counts`)
  - Post-approval / post-wristband reaction lines
- Dialogue returns cleanly to `label lounge_loop` (which shows `screen lounge`) without breaking inventory state.

---

## 6. Night-One Win & Scoring

### 6.1 `suave` Rank Table
Shown live in the HUD and on the win card. A win always scores at least 30, so `Carpet Stain` is only ever seen in the HUD.

| Score Range | Rank Title |
| :--- | :--- |
| `0–19` | Carpet Stain |
| `20–49` | Polyester Optimist |
| `50–69` | Lounge Regular |
| `70–100` | Velvet Legend |

### 6.2 Ending Sequence (`label lounge_win`)
- Fades to the VIP room (curtains, mirror ball, empty spotlight) as the velvet rope parts. Larry steps into the spotlight when the summary card opens.
- Shows summary card with:
  - Final `suave` score (`/ 100`) and Rank Title
  - `turns_taken`
  - Total fail gags triggered (`sum(fail_counts.values())`)
- Has no buttons. After a one-second hold (so a fast clicker still sees the score), any click, `Enter` or `Space` leads straight into night two.

---

## 7. Art (`assets_stub.rpy`, `images/`)

The six new backgrounds and the film, street and prop variants come from `tools/rooms.py`. Pillow is only needed to regenerate this source art. The game uses the local WebP assets directly.

All art is 16-bit-style pixel art, layered with Ren'Py `Composite()` on the `1280 × 720` canvas. Art can be swapped by changing only `images/` and `assets_stub.rpy`:
- `image bg lounge` — Lounge backdrop, with the bar and booth as transparent layers on top.
- `image hotspot sal` / `image hotspot vesper` — Character sprites, cropped at the counter and table so they sit behind the furniture.
- `image side larry` — Larry's portrait beside the dialogue box, shown only on his lines.
- `image prop bar_dish` / `image prop booth_cushion` — Each has an `empty` version shown after pickup.
- `image prop vip_rope` — VIP doorway, rope and carpet.
- `image bg title` / `image bg vip` — Title alley and win-screen VIP room, with `image larry big` as a transparent layer over each.
- `image hotspot vip_spotlight` / `image hotspot vip_host` / `image hotspot vip_first` — The three Larrys in the VIP room, each with a `side` portrait. The one in the spotlight is `larry big` itself.
- `image newcomer` — The Larry who walks in during the coat ending.
- `image prop vip_curtain` / `image prop rope_inside` — The curtain gap and the rope, seen from inside.
- `image fg curtain` / `image prop bare_rack` — The curtain framing the lounge, and the coat rack after the coat is gone.
- `image ui panel` — Stretchable plaque with a `hover` version, for all menu buttons and cards.
- `image icon pocket_mint` / `image icon brass_token` / `image icon vip_wristband` — Transparent `96 × 96` icons for the inventory bar, shown at full size. The token carries the winking martini glass from its pickup line.

Art rules: lossless WebP, 3 screen pixels per art pixel, positions on multiples of 3, colors on the 5-bits-per-channel grid. Characters and props use at most 16 colors plus transparency; full-screen scenes, the bar, and the two VIP props that show the lounge through them (`vip_curtain`, `rope_inside`) may use up to 32. One exception to the grid: the VIP room's hotspots stand on the inventory bar's top edge (`y = 580`), so their `y` is not a multiple of 3.

Naming invariant: `screens_lounge.rpy` references only these logical image names, never raw hex colors for sprites/props or hard-coded image paths.

---

## 8. Non-Goals
- Scrolling cameras.
- Fake crashes, glitches, jump scares, or touching files outside normal Ren'Py saves.
- Audio, music, voice acting, or custom GLSL shaders.
- External Python packages, network requests, telemetry, or cloud saves.
- A custom preferences screen.

---

## 9. Acceptance Criteria & Verification Plan

### 9.1 Playable Smoke Checklist
- [x] Game launches cleanly in Ren'Py 8.x to the Lounge room with `suave == 10` and empty inventory.
- [x] All 5 hotspots are clickable and show clear hover/selection feedback.
- [x] Clicking `bar_dish` and `booth_cushion` adds `pocket_mint` and `brass_token` once each; repeating clicks does not duplicate items or double-award `suave`.
- [x] Using `brass_token` on `sal` *before* `vesper_approved` keeps the token in inventory (no soft-lock).
- [x] Using `pocket_mint` on `vesper` sets `vesper_approved = True` and removes `pocket_mint`.
- [x] Using `brass_token` on `sal` *after* `vesper_approved` consumes `brass_token` and grants `vip_wristband`.
- [x] Using `vip_wristband` on `vip_rope` triggers `label lounge_win` with accurate score, rank, and turn summary, then night two.
- [x] Clicking wrong items repeatedly clamps `suave` at `0` (never negative) and never destroys required items.
- [x] Save, reload, rollback, and **Play Again** all restore/reset state cleanly.
- [x] Hint toggle (`H`), inventory slot hotkeys (`1`–`3`), and cancel (`Esc`/right-click) all work.

### 9.2 Automated Validation
- Run the lint and test commands in `README.md`. Lint alone is not enough: it passed while the game crashed on launch.
- Verify nothing from night two shows during night one.

---

## 10. V2: Night Two ("Spare Larrys")

The full script is `night-two.md`. This section holds the rules it has to obey.

### 10.1 Premise
The VIP room holds every man who ever got in, and nobody else. They are all Larry, and they are all having a great night.

### 10.2 Rules the Game Never States
1. Every win leaves one Larry behind.
2. Nobody is locked in.
3. The lounge is stocked from the VIP room.
4. No one says "copy", "loop" or "trapped". Larry never recognizes himself.

### 10.3 Flow
1. **Hinge:** the night-one card fades into the same opening lines, with `night = 2` and everything else reset.
2. **Lounge:** the same five steps, scoring and wrong-item gags still work, but the room hurries him. Asked a third time without a mint, Vesper vouches anyway. Once she has, talking to Sal gets the band without the token. Unused items stay in his pockets.
3. **VIP room** (`label vip_room`): three Larrys, the curtain and the rope. Clicking all five once, in any order, starts house duty.
4. **House duty:** the Host hands over a mint and a token, less whatever Larry carried in. Clicking the curtain opens the view of the lounge.
5. **Ending A, the spotlight:** use the mint on the dish and the token on the cushion. The win card returns with **Play Again** (back to night one) and **Quit**.
6. **Ending B, the coat:** close the curtain. The first click warns and the second commits, and anything already placed is taken back. No card, no score; the title screen returns without Larry.

### 10.4 Invariants
- No soft-locks: every state in the VIP room and at the curtain can reach an ending.
- Neither ending can be reached by one accidental click.
- Nothing the player must react to runs on a timer. The only timed beats are the night-one card's one-second hold and a short black pause after ending B. Applause and silence are always written in the text.
- The three men share the name "Larry" on screen, but screen-reader text, portraits and name colors tell them apart.

### 10.5 Smoke Checklist
- [x] Night one leads into night two, and the man in the spotlight recites the real night-one numbers.
- [x] Night two can be won without using the mint or the token, and both then go in by Larry's own hand.
- [x] All five VIP targets work in any order; house duty starts only after the fifth.
- [x] Ending A scores correctly, and **Play Again** starts a clean night one.
- [x] Ending B works with neither, one or the other item placed, and only after the warning.
- [x] After ending B the title has no Larry; Start Game brings him back.
- [x] Saving and loading inside the VIP room works.
