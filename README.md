# Dark Larry

A late-80s-style point-and-click comedy made in Ren'Py that doesn't stay one. Larry has a polyester suit, bad breath, and one goal: get past the velvet rope. [spec.md](spec.md) is the design and the source of truth; [night-two.md](night-two.md) covers the original second night (spoilers); [roadmap.md](roadmap.md) tracks completed milestones and next steps. The final act is in [last_bus.rpy](game/last_bus.rpy).

[Preview the six shift locations](docs/rooms.png) · [Preview the first-date locations](docs/dates.png)

## Date Night

Select **Date Night** on the title screen for immediate access to all four first dates. In **Start Game**, open the date book with **B** during either shift. Vesper is available from the first shift. Chat with Ruby, Gloria or Kit using **C** to add her to the book. Campaign dates are glimpses of possible weekends. Return to Friday to continue the mystery.

| Key | Date | First stop | Second stop |
| --- | --- | --- | --- |
| 1 | Ruby | Star-Lite Drive-In | Ruby’s Garage |
| 2 | Gloria | Linden Diner | WINK Radio |
| 3 | Kit | Sunset Pier | Valentine Theatre |
| 4 | Vesper | Night Market | The Roof on Sixth |

At each stop, click the two landmarks in either order or use **1** and **2**. Click your date or press **T** to talk. Choose a response with **1–3**. Esc steps back from a choice. Each woman has three possible endings based on all four decisions. Your lounge Suave stays separate.

Each woman changes outfits for her date. On a romantic ending, Larry and his date take hands, dance and kiss. Each moment plays automatically. Click or press Space to skip the current moment. Press **R** on the romantic ending card to watch the full sequence again without repeating the date. The walking toggle leaves these scenes enabled.

Each landmark switches from walking to an animated close-up. Take as long as you like to read or choose a reply. On any ending card, **P** replays the four scenes in the order you visited them with your chosen responses. Press **Space** to advance or **Esc** to end the replay. Your choices and ending stay intact.

[Preview the date activities](docs/dates-in-motion.gif) • [Preview the romantic endings](docs/date-night.gif)

Use **B** between decisions to pause a date and switch to another. The book remembers choices within the current game. Save from the book or the scene before leaving the game. Selecting Replay in the book starts a fresh version of that date.

### Second dates

Earn **6–8 points** on a first date. Return to the book and click the portrait on the right or use **5–8**. Each invitation stays unlocked in this game. A saved first-date romantic ending works too. A second date remembers the qualifying answers it began with, even if you go back and replay your first date. Save at the book to keep your progress before quitting. A fresh game clears the book.

| Key | Second date | Stops |
| --- | --- | --- |
| 5 | Ruby | Drive the coast road and run a lighthouse screening for Dad |
| 6 | Gloria | Write the Sunday crossword and row out on Swan Lake |
| 7 | Kit | Spend opening night at the laundry and go roller skating |
| 8 | Vesper | Throw a pot, paint it and light lanterns at Palm House |

[Watch the second dates](docs/second-dates.gif)

### Optional persona chat

**T** always gives an offline story hint. **Y** opens optional AI conversation while exploring any date. No key is needed for any of the scripted stories, animations or endings.

Set `OPENROUTER_API_KEY` in the project root’s private `.env`. A clean checkout can copy `.env.example` to `.env`. Settings are read on demand and environment variables override the file. Never paste a key into chat. `OPENROUTER_MODEL` selects the main model, initially `nvidia/nemotron-3-super-120b-a12b:free`. Leave `OPENROUTER_CHAT_MODEL` empty for one request per message. Setting a different OpenRouter text chat ID adds a separate dialogue rewrite request. Check model availability, provider privacy terms and charges before use.

On macOS choose **Mac Dictation**, use your configured Dictation shortcut in the native text field, review the transcript and select **Send**. Mac Dictation handles audio according to your Mac settings. The game submits text only. **Type a message** works without Dictation. Replies display in the game and are spoken using local Mac voices selected in `.env`. Advance to stop speech. Non-Mac systems use text. Choose **Back to date** to stay offline.

Sending shares the message, character description, current location, relevant choices and up to four prior conversation turns with OpenRouter and its model providers. The optional rewrite gets the draft and scene prompt. Cancel stops waiting, but cannot recall a sent request. **Clear chat** forgets this date’s conversation in the current game. Prior save files can still contain it. Chat never changes your score. Test the adapter offline with `python3 tests/test_weekend_chat.py`.


## Play

On Ryan’s Mac, double-click **Play Dark Larry.command** in Finder.

Needs the Ren'Py 8.6.2 SDK in `~/Applications/renpy-8.6.2-sdk` ([download](https://www.renpy.org/latest.html)). From this folder:

```bash
~/Applications/renpy-8.6.2-sdk/renpy.app/Contents/MacOS/renpy .
```

On Windows, run `renpy.exe` from the SDK folder with the same arguments.

**Start Game** plays all three acts across eight locations. **Short Game** keeps the original two-night adventure and its two endings. Play Again keeps your chosen length.

Click a person, object or numbered label. Larry walks over, turns toward it and interacts. Click open floor to reposition him. For item use, click an inventory item and then its target. The item stays selected if you cancel the walk.

**During a walk** press Space or click to arrive immediately. Esc or right-click cancels the pending action and returns Larry to his starting point. Press M while exploring to toggle instant movement. That choice lasts through the second Friday and resets with Play Again.

[Preview Larry’s walk cycle](docs/walk-cycle.gif)

For larger targets, open the napkin. Its optional birthday order can earn the last 15 Suave on the first Friday. Look for echoes of your decision later.

Explore the marquee, kitchen and stage after you pass the rope. On your second visit the coat check, dance hall and projection booth open after introductions. Travel in any order. Click objects in the scene or their numbered labels. Each job has a shortcut hidden in another room. Larry offers to use it when you visit the job. You can finish both shifts without touching a puzzle board. Select **Finish shift** when all three jobs are done.

**Meet the regulars.** In Start Game, click Ruby at the marquee, Gloria in the kitchen or Kit on stage. Press C to walk over without aiming. Pick a line with 1–3. Each remembers your introduction when you meet again on the second Friday. These scenes are optional and you can meet all three before finishing a shift.

Both curtain decisions lead to **Act III • The Last Bus**. All six new locations open together. Investigate the house, follow the clues and decide who gets home. Use H for the next lead. Save before you board if you'd like to see other outcomes.

Each optional board has its own rules. There is no real-time deadline, even during Last Call. Save mid-puzzle from the top bar. Undo move backs up one input. Reset board only restarts that puzzle. Ask the house for help lets you hand off a job after confirmation, without losing items or Suave.

| Key | Does |
| --- | --- |
| `1`–`3` in new rooms | Inspect a landmark or start a job |
| `A S D F G J` | Travel to an available room in the order shown |
| `T` | Talk or call out |
| `C` | Chat with the visiting guest during a shift |
| `1`–`3` during a chat | Choose a line. Esc takes the third option |
| `E` | Finish a completed shift |
| `N` | Open or close the napkin in the lounge, VIP room or curtain view |
| `A S D F G` | Choose a room target on the napkin |
| `1`–`3` on the napkin | Explore a side story |
| `1`–`9` on a job | Operate the numbered control |
| `1`-`3` | Pick an inventory item |
| `Esc` or right-click | Put it back |
| `H` | Show or hide a hint |
| Mouse wheel up or `Page Up` | Rewind |
| `V` | Self-voicing (reads the screen aloud) |

Save, Load and Quit are buttons at the top right.

## Check it

```bash
~/Applications/renpy-8.6.2-sdk/renpy.app/Contents/MacOS/renpy . lint
```

```bash
~/Applications/renpy-8.6.2-sdk/renpy.app/Contents/MacOS/renpy . test --savedir /tmp/dark-larry-test
```

The test command plays the game by itself through Short Game, the full three-act campaign, Date Night outcomes and offline persona chat (26 test cases). `--savedir` keeps it out of your main save folder, but Ren'Py also writes to `game/saves/`, so expect test autosaves on the Autosaves page and Larry back on the title screen. Run both: lint misses crashes that the playtest catches. For the persona adapter, run:

```bash
python3 tests/test_weekend_chat.py
```
