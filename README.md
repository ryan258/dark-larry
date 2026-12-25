# Dark Larry: Lounge Prototype

A short, late-80s-style point-and-click comedy made in Ren'Py that doesn't stay one. Larry has a polyester suit, bad breath, and one goal: get past the velvet rope. [spec.md](spec.md) is the design and the source of truth; [night-two.md](night-two.md) is the second half's script (spoilers).

## Play

Needs the Ren'Py 8.6.2 SDK in `~/Applications/renpy-8.6.2-sdk` ([download](https://www.renpy.org/latest.html)). From this folder:

```bash
~/Applications/renpy-8.6.2-sdk/renpy.app/Contents/MacOS/renpy .
```

On Windows, run `renpy.exe` from the SDK folder with the same arguments.

Click things. Click an item, then a target, to use it.

| Key | Does |
| --- | --- |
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

The test command plays the game by itself in under a minute, using its own save folder so yours is untouched. Run both: lint misses crashes that the playtest catches.
