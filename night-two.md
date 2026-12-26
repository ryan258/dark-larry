# Night Two: full script

The script for V2, as built. The rules are in `spec.md` section 10; the code is `game/vip_room.rpy` and the `night == 2` lines in `game/dialogue_lounge.rpy`.

**How to read it**

- `↺` marks a line reused word for word from night one.
- Anything not listed (wrong items, repeat gags, ranks, scoring) works exactly as it does on night one.
- Every night-one solution still works. The room also hurries him: see Vesper's third line and Sal after the vouch. What he doesn't use, he keeps.
- Every man in the VIP room has the on-screen name **Larry**. This script calls them SPOTLIGHT, HOST and FIRST so we can tell them apart.
- `{suave}`, `{rank}`, `{moves}` and `{fails}` are the player's real numbers from night one.

**Rules the game never says out loud**

1. Every win leaves one Larry behind.
2. Nobody is locked in.
3. The lounge is stocked from the VIP room.
4. No one says "copy", "loop" or "trapped". Larry never recognizes himself.
5. No fake crashes, glitches or jump scares.

---

## 1. The hinge

Night one plays as it does now, up to the win card. Two changes to the card:

- "V1 Complete" is gone. It only says VIP LOUNGE UNLOCKED, the rank and the numbers.
- It has no buttons, only a small "Click to continue" after one second. Any click, Enter or Space fades it out.

*Black. Then the lounge, exactly as it was at the start. Suave is back to 10. Pockets are empty.*

> ↺ LARRY: Friday night. Freshly pressed polyester. A lounge so dimly lit my confidence counts as mood lighting.
>
> ↺ LARRY: Just one crimson velvet rope between me and the VIP Lounge. How hard can it be?

---

## 2. The lounge again

### Bar dish

*Night one had twelve toothpicks.*

> LARRY: Aha! One lone cellophane-wrapped mint, resting peacefully beside eleven questionable toothpicks.
>
> ↺ LARRY: A gentleman of taste always prepares for close-range conversation.

### Booth cushion

*Night one's token was cold.*

> LARRY: Whoa—something warm and metallic jammed right into the vinyl seam.
>
> LARRY: It's a heavy Brass Token stamped with a winking martini glass. Warm as a handshake.
>
> LARRY: There's half a pretzel down there too. I leave it. It looks like it's saving somebody's seat.

### Sal, first talk

> SAL: Evening, champ. Bold suit. Looks like—
>
> SAL: Looks good. You look good.
>
> ↺ LARRY: Thanks! Just point me to the VIP Lounge, Sal. Destiny awaits.

*If Vesper hasn't vouched yet:*

> SAL: Vouch from the booth, token for me. You know h—
>
> SAL: You'll figure it out.

*If she has, he goes straight on to "Sal, once she has vouched" below.*

### Sal, talking again

*No vouch yet:*

> SAL: She has to say it first. I don't make the rules, champ. I just work next to them.

*After the wristband:*

> SAL: Rope's right there. I'm going to wipe down this end for a while.

### Sal, once she has vouched

*Talking to him is enough. The band comes without the token, +20 Suave.*

> SAL: She said it. Here.
>
> LARRY: The band's on the bar before I've found my pocket. It's already fastened to my size.

*Holding the token:*

> SAL: Keep the token. Take your time. Everybody does.

*Not holding it:*

> SAL: Forget the token. Take your time. Everybody does.

*Offering the token after that (he keeps it):*

> SAL: Keep it, champ. You're set.

### Token to Sal, too early

*The token comes back, as on night one.*

> SAL: Not yet. She has to say it first.
>
> ↺ LARRY: I pocket the Brass Token, dignity only slightly dented.

### Vesper, without a mint

*First time:*

> ↺ LARRY: Evening, gorgeous. Mind if a connoisseur of fine polyester joins your—
>
> VESPER: —booth. Yes. I do mind.
>
> VESPER: Mint's in the dish.

*Second time:*

> VESPER: The dish. On the bar. By the toothpicks.

*Third time, she vouches anyway. +15 Suave, no mint needed:*

> VESPER: I'm going to finish this drink. I vouch for him, Sal.
>
> LARRY: ...I hadn't gotten to the good part.
>
> VESPER: I know the good part.

*Offering the mint after she has vouched (he keeps it):*

> LARRY: I hold up the mint, to show I had one. She nods at it like a receipt.

### Mint on Vesper

> ↺ LARRY: I discreetly pop the Pocket Mint, crunch with devastating confidence, and lean in.
>
> LARRY: Excuse me, miss. Is it hot in this—
>
> VESPER: I vouch for him, Sal.
>
> LARRY: ...I had more of that one.
>
> VESPER: I know you did.

*Talking to her again:*

> VESPER: You've got what you need, tiger. I'd like to finish this one.

### Token to Sal

> ↺ LARRY: I slide the Brass Token across the bar with a suave flick. It only spins off the edge once.
>
> LARRY: Sal catches it without looking and drops it down a slot behind the bar. Long drop. Polite clink.
>
> SAL: One band per customer.
>
> LARRY: It's already fastened to my size. Classy joint. Many customers back there?
>
> SAL: Slow night.

### Wristband on the rope

> ↺ LARRY: I flash the VIP Wristband. The velvet rope parts with a dramatic swoon that only I seem to notice.
>
> VESPER: Don't wave.

*If the mint or the token is still where it started:*

> LARRY: Behind me, Sal is already clearing away what I didn't take.

*Cut to the VIP room.*

---

## 3. The VIP room

*The same curtains, mirror ball and champagne as the night-one win. The spotlight is on. Someone is standing in it, smiling, exactly where Larry stood.*

> LARRY: Another flawless victory for charisma, mint-adjacent hygiene, and—
>
> SPOTLIGHT: —cushion archaeology.
>
> LARRY: Nice suit.
>
> SPOTLIGHT: Thanks! Nice suit.
>
> LARRY: There's applause. It's a good crowd. They all clap at the same time.

*The room opens up. Five things to click, like the lounge: three men, the curtain, the rope. The three men are all labeled LARRY. Any order. When all five have been clicked once, section 4 starts.*

### SPOTLIGHT: your Larry, from night one

*First:*

> SPOTLIGHT: {suave} Suave. {moves} moves.

*Then one of these, depending on the player's night one:*

> *(no fails)* SPOTLIGHT: Not one fail gag. Not one.
>
> *(one fail)* SPOTLIGHT: One fail gag. It got a laugh.
>
> *(more)* SPOTLIGHT: {fails} fail gags. All on purpose.

> SPOTLIGHT: {rank}. They put it on a card.
>
> SPOTLIGHT: Did she ask about me?
>
> LARRY: Who?
>
> SPOTLIGHT: Right. Right! Who.
>
> LARRY: Good-looking guy. Reminds me of somebody.

*Second:*

> SPOTLIGHT: If she does ask, I'm right here. You can see this spot from the booth when the curtain's open.

*After that:*

> SPOTLIGHT: You're in my light a little. No, a little's fine.

### HOST: tray in hand, toothpick in his teeth

*First:*

> HOST: There he is! Tonight's the night, am I right?
>
> LARRY: How long's tonight been going?
>
> HOST: That's the beauty of it.
>
> LARRY: He moves his toothpick to the other side of his smile. The smile stays where it is.

*Second:*

> HOST: Everybody's having a great time. Say it with me.
>
> LARRY: I say it with him. So does everybody else.

*After that:*

> HOST: Champagne? It's empty. We toast anyway.

### FIRST: in the corner, suit faded nearly gray

*First:*

> FIRST: I only came in for the one drink.
>
> LARRY: What are you having?
>
> FIRST: I don't think I ordered.
>
> LARRY: He's holding half a pretzel. He isn't eating it.
>
> FIRST: That's my coat out there on the rack. The tan one.

*Second:*

> FIRST: Everybody in here says it's theirs.

*After that:*

> FIRST: Is it still raining?

### Using the wristband on any of them

> LARRY: He's already wearing one. We match.

*Using a mint or token he carried in:*

> LARRY: He pats his own pocket and smiles. He's got one.

### The curtain

*First:*

> LARRY: There's a gap in the curtain. The whole lounge fits in it. The bar. The booth. Her.
>
> LARRY: The velvet's worn thin right here, at about the height you'd wave.

*After that:*

> LARRY: She's looking at her drink the way you look at a clock.

### The rope

*First:*

> LARRY: The hook's on this side. I check it twice. Then I fix my hair.

*After that:*

> LARRY: It lifts right off. I put it back so nobody trips.

---

## 4. House duty

*All five clicked.*

> LARRY: The applause stops. All at the same time.
>
> HOST: House duty, handsome. New fella's due.
>
> LARRY: He holds out the tray. One mint. One token.
>
> *(carried one in)* LARRY: He holds out the tray. One token. He nods at my pocket for the rest. *(or "One mint.")*
>
> *(carried both in)* LARRY: He holds out the tray. It's empty. He's looking at my pockets.
>
> HOST: You know where they go.
>
> LARRY: I do, actually.

*The mint and token go into the inventory bar. The rope gives its repeat line. Clicking any of the men:*

> LARRY: He only smiles.

*Clicking the curtain opens it onto the lounge.*

> VESPER: Already?

*She says it to her glass. Three things to click: the empty dish, the empty cushion, and CLOSE THE CURTAIN.*

### Mint in the dish

> LARRY: One lone mint. I turn it so the wrapper catches the light.

*+5 Suave. "Setting the mood." Clicking the empty dish with nothing selected: "Just toothpicks. It looks wrong empty." With the wrong item: "That isn't what goes in the dish." Once the mint is in: "One lone mint. It looks like it's always been there."*

### Token in the cushion

> LARRY: I push it down into the seam, past the pretzel. Somebody's going to be so happy.

*+5 Suave. "Setting the mood." Clicking the empty cushion with nothing selected: "Just the pretzel. It looks wrong down there by itself." With the wrong item: "That isn't what goes in the cushion." Once the token is in: "The seam's already closed up around it."*

*Both placed: go to Ending A.*

### Close the curtain

*First click is a warning, so nobody ends the game by accident:*

> LARRY: Someone's at the door. If I close this now, he won't find a thing.

*Second click closes it. Anything already placed is taken back first:*

> LARRY: I take it back. I don't know why I take it back.

*Go to Ending B.*

---

## 5. Ending A: the spotlight

*Back in the VIP room.*

> HOST: Beautiful. Beautiful! Take the spot.
>
> SPOTLIGHT: Oh. Already? No, no. Go ahead. It's warm.

> LARRY: The applause starts. They all clap at the same time.

*The win card, with tonight's numbers. This time it has buttons: **Play Again** and **Quit**. Under them, small and gray, as if from the next room:*

> Friday night. Freshly pressed polyester.

*Nothing follows it. Play Again starts night one.*

---

## 6. Ending B: the coat

*We watch the lounge through the curtain. A Larry walks in.*

> NEW LARRY: Friday night. Freshly pressed polyester. A lounge so dimly lit my—
>
> NEW LARRY: Huh. Just toothpicks.

*He crosses to the booth.*

> NEW LARRY: Evening, gorgeous. Mind if I join you?
>
> VESPER: Yes. I mind.
>
> NEW LARRY: Oh. Fair enough. Have a good night.
>
> VESPER: ...You too.

*He's gone, and the coat rack is bare.*

> LARRY: He takes the tan coat off the rack. It fits him.
>
> LARRY: She finishes her drink. I've never seen the bottom of that glass before.

*The booth is empty.*

> LARRY: Then she gets up and goes home.

*Back in the VIP room. The gap in the curtain is gone.*

> LARRY: I close the last inch. Nobody claps.
>
> HOST: New fella's late.
>
> LARRY: Yeah.
>
> HOST: He'll be along.
>
> FIRST: That was my coat.

*Black. No card, no score. The title screen comes back: the lamp, the cat, the door. No Larry under the lamp. He returns the next time someone presses Start Game.*

---

## 7. Hints

`H` still works all night. In the lounge, the hints are the same as night one.

| When | Hint |
| :--- | :--- |
| VIP room, something not yet clicked | Mingle. You haven't tried [the man in the spotlight / the man with the tray / the man in the corner / the curtain / the rope]. |
| Holding the mint and token | Open the curtain. |
| Looking through the curtain | The dish and the cushion are empty. You could also leave them that way. |

## 8. Access

- Nothing to react to is timed. Every line waits for a click or key; the only timed beats are the night-one card's one-second hold and a short black pause after ending B.
- Applause and silence are always written in the text, never sound only.
- Screen-reader labels tell the men apart: "Larry, in the spotlight", "Larry, with the tray", "Larry, in the corner".
- No flashing.
