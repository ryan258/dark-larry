## All lounge dialogue, puzzle rules and fail-forward comedy.
## Night two swaps the lines, and the room starts hurrying him: Vesper vouches on the third ask
## without a mint, and Sal hands over the band without the token (script: night-two.md).

define larry = Character("Larry", color="#ffe08a", image="larry")
define sal = Character("Sal", color="#d8a27c")
define vesper = Character("Vesper", color="#f29cb8")

## --- Hotspot Router ---
label handle_lounge_interaction(target, used_item):
    $ turns_taken += 1

    if used_item is not None:
        $ clear_selection()

    if target == "bar_dish":
        call interact_bar_dish(used_item)
    elif target == "booth_cushion":
        call interact_booth_cushion(used_item)
    elif target == "vesper":
        call interact_vesper(used_item)
    elif target == "sal":
        call interact_sal(used_item)
    elif target == "vip_rope":
        call interact_vip_rope(used_item)
    return

## --- Escalation: same wrong item on the same target, second time onward ---
label repeat_wrong_item(fails, used_item):
    if fails == 2:
        larry "I confidently brandish the [item_name(used_item)]. Nothing useful happens, though my wrist looks terrific."
    else:
        larry "Nope. Still not a thing. Maybe my charm is just operating on a frequency nobody can hear."
    return

## --- Pickup 1: Bar Dish ---
label interact_bar_dish(used_item):
    if used_item is not None:
        $ fails = record_fail("bar_dish_wrong_" + used_item)
        $ adjust_suave(-2, "Wrong spot.")
        if fails > 1:
            call repeat_wrong_item(fails, used_item)
            return
        larry "Putting the [item_name(used_item)] in the bar dish feels like a health code violation even for this place."
        return

    if not flags["picked_mint"]:
        $ flags["picked_mint"] = True
        $ add_item("pocket_mint")
        $ adjust_suave(5, "Picked up Pocket Mint.")
        if night == 2:
            larry "Aha! One lone cellophane-wrapped mint, resting peacefully beside eleven questionable toothpicks."
        else:
            larry "Aha! One lone cellophane-wrapped mint, resting peacefully beside twelve questionable toothpicks."
        larry "A gentleman of taste always prepares for close-range conversation."
    else:
        $ status_message = "Nothing left in the dish but lint and regret."
        larry "Just a lonely toothpick and the lingering ghost of lime garnish. Nothing left to swipe."
    return

## --- Pickup 2: Booth Cushion ---
label interact_booth_cushion(used_item):
    if used_item is not None:
        $ fails = record_fail("booth_cushion_wrong_" + used_item)
        $ adjust_suave(-2, "Why?")
        if fails > 1:
            call repeat_wrong_item(fails, used_item)
            return
        larry "I briefly consider hiding the [item_name(used_item)] in the upholstery, then remember I'm not a squirrel."
        return

    if not flags["picked_token"]:
        $ flags["picked_token"] = True
        $ add_item("brass_token")
        $ adjust_suave(5, "Picked up Brass Token.")
        if night == 2:
            larry "Whoa—something warm and metallic jammed right into the vinyl seam."
            larry "It's a heavy Brass Token stamped with a winking martini glass. Warm as a handshake."
            larry "There's half a pretzel down there too. I leave it. It looks like it's saving somebody's seat."
            return
        larry "Whoa—something cold and metallic jammed right into the vinyl seam."
        larry "It's a heavy Brass Token stamped with a winking martini glass. Vintage! Or at least heavily tarnished."
    else:
        $ status_message = "Only upholstery foam and shattered dreams."
        larry "Nothing left down there but loose pennies I'm too proud to touch and half a pretzel from 1998."
    return

## --- NPC 2: Vesper (Corner Booth) ---
label interact_vesper(used_item):
    # Using Pocket Mint on Vesper solves her beat
    if used_item == "pocket_mint":
        if flags["vesper_approved"]:
            # Night two only: she vouched before he found a use for it. He keeps the mint.
            larry "I hold up the mint, to show I had one. She nods at it like a receipt."
            return
        $ remove_item("pocket_mint")
        $ flags["vesper_approved"] = True
        $ adjust_suave(15, "Vesper vouched for you!")
        larry "I discreetly pop the Pocket Mint, crunch with devastating confidence, and lean in."
        if night == 2:
            larry "Excuse me, miss. Is it hot in this—"
            vesper "I vouch for him, Sal."
            larry "...I had more of that one."
            vesper "I know you did."
            return
        larry "Excuse me, miss. Is it hot in this booth, or is it just my dazzling peppermint aura?"
        vesper "...You know what? Points for effort. And thank heavens you found a mint."
        vesper "The velvet lounge is dull tonight anyway. Tell Sal I vouched for you. He'll know what to do."
        vesper "Oh—and don't expect him to hand over a band for free. He loves the old house tokens."
        return

    # Wrong item on Vesper
    if used_item is not None:
        $ fails = record_fail("vesper_wrong_" + used_item)
        $ adjust_suave(-2, "Awkward.")
        if fails > 1:
            call repeat_wrong_item(fails, used_item)
        elif used_item == "brass_token":
            vesper "Cute coin, honey. Try the bartender. Unless you're trying to buy me a quarter-machine ring."
        elif used_item == "vip_wristband":
            vesper "You already got the band? Then stop flirting with my cocktail and go enjoy the VIP Lounge."
        return

    # Normal talk to Vesper
    if night == 2 and flags["vesper_approved"]:
        vesper "You've got what you need, tiger. I'd like to finish this one."
        return

    if flags["got_wristband"]:
        vesper "You got the band? Then the rope's that way, tiger. Try not to wink at it."
        return

    if flags["vesper_approved"]:
        larry "Already minty fresh. No need to tempt fate twice."
        vesper "Go on, tiger. Tell Sal I vouched for you and flash him something brassy."
        return

    $ fails = record_fail("vesper_breath")
    if not flags["talked_vesper_intro"]:
        $ flags["talked_vesper_intro"] = True
        $ adjust_suave(-5, "Breath recoil.")
        larry "Evening, gorgeous. Mind if a connoisseur of fine polyester joins your—"
        if night == 2:
            vesper "—booth. Yes. I do mind."
            vesper "Mint's in the dish."
            return
        vesper "Whoa. Back up two zip codes, cowboy. Did you gargle with burnt lounge coffee and optimism?"
        vesper "Find a breath mint before you try the rest of that sentence."
    elif night == 2 and fails == 2:
        vesper "The dish. On the bar. By the toothpicks."
    elif night == 2:
        # Third ask without a mint: she vouches anyway, to be done with it.
        $ flags["vesper_approved"] = True
        $ adjust_suave(15, "Vesper vouched for you!")
        vesper "I'm going to finish this drink. I vouch for him, Sal."
        larry "...I hadn't gotten to the good part."
        vesper "I know the good part."
    elif fails == 2:
        vesper "Still waving that cloud of courage around? Check the bar dish. Please."
    else:
        vesper "No mint, no VIP nod. My eyebrows are literally begging you."
    return

## --- NPC 1: Sal (Bartender) ---
label interact_sal(used_item):
    # Using Brass Token on Sal
    if used_item == "brass_token":
        if flags["got_wristband"]:
            # Night two only: the band came without it. He keeps the token.
            sal "Keep it, champ. You're set."
            return
        if not flags["vesper_approved"]:
            # Zero soft-lock: Sal returns the token!
            $ record_fail("sal_token_early")
            $ adjust_suave(-2, "Need a vouch first.")
            if night == 2:
                sal "Not yet. She has to say it first."
            else:
                sal "Nice vintage token. Real heavy. Tells me you've been digging in the booths."
                sal "I'm sliding it right back to you, slick. No VIP wristband until someone inside vouches for you."
            larry "I pocket the Brass Token, dignity only slightly dented."
        else:
            $ remove_item("brass_token")
            $ add_item("vip_wristband")
            $ flags["got_wristband"] = True
            $ adjust_suave(20, "Got VIP Wristband!")
            larry "I slide the Brass Token across the bar with a suave flick. It only spins off the edge once."
            if night == 2:
                larry "Sal catches it without looking and drops it down a slot behind the bar. Long drop. Polite clink."
                sal "One band per customer."
                larry "It's already fastened to my size. Classy joint. Many customers back there?"
                sal "Slow night."
                return
            larry "Vesper says I'm cool. One VIP Wristband, my good man."
            sal "Vesper vouched for *you*? Slow night in the booth, huh?"
            sal "Fair's fair. A house token and a vouch gets you the band. Don't trip over the velvet rope."
        return

    # Wrong item on Sal
    if used_item is not None:
        $ fails = record_fail("sal_wrong_" + used_item)
        $ adjust_suave(-2, "Not impressed.")
        if fails > 1:
            call repeat_wrong_item(fails, used_item)
        elif used_item == "pocket_mint":
            sal "Thanks, but I'm not the one trying to talk to Vesper."
        elif used_item == "vip_wristband":
            sal "One band per customer, Casanova. Don't show it to me—use it on the velvet rope."
        return

    # Normal talk to Sal
    if night == 2:
        jump sal_talk_night_two

    if flags["got_wristband"]:
        sal "What are you still leaning on my bar for? Use that VIP Wristband on the velvet rope."
        return

    if not flags["talked_sal_intro"]:
        $ flags["talked_sal_intro"] = True
        sal "Evening, champ. Bold suit. Looks like a sofa lost a bet."
        larry "Thanks! Just point me to the VIP Lounge, Sal. Destiny awaits."
        if flags["vesper_approved"]:
            sal "Destiny called ahead. Vesper already vouched for you, so all I need is an old brass house token for the band."
        else:
            sal "VIP takes two things: a vouch from Vesper over in the booth, and an old brass house token for the band."
    elif flags["vesper_approved"]:
        sal "Heard Vesper gave you the nod. Got a Brass Token for me, or just a winning smile?"
    else:
        $ record_fail("sal_repeat_early")
        sal "Still no vouch, still no band. Try talking to Vesper without clearing the room first."
    return

label sal_talk_night_two:
    if flags["got_wristband"]:
        sal "Rope's right there. I'm going to wipe down this end for a while."
        return

    if not flags["talked_sal_intro"]:
        $ flags["talked_sal_intro"] = True
        sal "Evening, champ. Bold suit. Looks like—"
        sal "Looks good. You look good."
        larry "Thanks! Just point me to the VIP Lounge, Sal. Destiny awaits."
        if not flags["vesper_approved"]:
            sal "Vouch from the booth, token for me. You know h—"
            sal "You'll figure it out."
            return
    elif not flags["vesper_approved"]:
        $ record_fail("sal_repeat_early")
        sal "She has to say it first. I don't make the rules, champ. I just work next to them."
        return

    # She has said it, so the band comes without the token.
    $ add_item("vip_wristband")
    $ flags["got_wristband"] = True
    $ adjust_suave(20, "Got VIP Wristband!")
    sal "She said it. Here."
    larry "The band's on the bar before I've found my pocket. It's already fastened to my size."
    if has_item("brass_token"):
        sal "Keep the token. Take your time. Everybody does."
    else:
        sal "Forget the token. Take your time. Everybody does."
    return

## --- Puzzle Gate: VIP Velvet Rope ---
label interact_vip_rope(used_item):
    if used_item == "vip_wristband":
        # Sal only hands out the wristband after Vesper's nod, so holding it is enough.
        $ flags["door_unlocked"] = True
        $ adjust_suave(30, "Entered the VIP Lounge!")
        return

    if used_item is not None:
        $ fails = record_fail("vip_rope_wrong_" + used_item)
        $ adjust_suave(-2, "Rope unimpressed.")
        if fails > 1:
            call repeat_wrong_item(fails, used_item)
            return
        larry "The velvet rope refuses to acknowledge the [item_name(used_item)]. It has standards."
        return

    # Inspect rope with no item
    if flags["got_wristband"]:
        larry "The velvet rope hangs tantalizingly in front of the VIP Lounge. Just select the VIP Wristband and click it."
    else:
        larry "A thick crimson velvet rope blocks the VIP Lounge. It looks expensive, judgmental, and totally immune to winking."
        larry "Sal's the gatekeeper for the wristband."
    return

label napkin_story(topic):
    $ turns_taken += 1
    $ napkin[topic] = napkin.get(topic, 0) + 1
    if topic == "bill":
        larry "One slice of birthday cake. V.S. No forks. Sal's trying to erase it with the business end of a pencil."
        if night == 2 and first_order:
            sal "You already told me where to put it."
            larry "Usually takes a couple of drinks before people say that to me."
        else:
            sal "The kid who took the order went on break. You're wearing his jacket. Help me out."
    elif topic == "sal":
        sal "I bring a candle to work every Friday. One day a year I get to light it."
        larry "What's the rest of the year for?"
        sal "Finding the matches."
    elif topic == "vesper":
        vesper "Violet Salvatore. My mother. I visit on my way home."
        larry "You two close?"
        vesper "I've got two plates at home. She lives upstairs. You do the math."
        if night == 2:
            vesper "She used to come down if I was late."
    elif topic in ("box", "booth", "bar"):
        $ napkin["order"] = topic
        if topic == "box":
            $ adjust_suave(15, "Remembered the birthday girl.")
            sal "Wax paper between the icing and the lid. You have no idea how few people think of that."
            vesper "Thanks, Larry."
            larry "She said my name. I had a whole thing prepared for that and I just said you're welcome."
        elif topic == "bar":
            sal "Champ, if I was going to eat it myself I'd have written down a much bigger piece."
            larry "He cuts a sliver off the back where it won't show."
        else:
            vesper "You want to try getting buttercream off a bus seat with a library card?"
            larry "Not until you mentioned it."
            vesper "Sal? A box, please."
    elif topic == "after":
        vesper "She'll save the sugar rose for Monday. Monday's a lousy day. That's her system."
    elif topic == "toast":
        host "To the man of the hour."
        larry "Which one?"
        host "Eleven."
    elif topic == "dance":
        spotlight "Last time I sat down they took my chair away."
        larry "While you were sitting in it?"
        spotlight "Very smoothly."
    elif topic == "rain":
        first "My porch light's on a timer. Looks like somebody's home."
        first "Sometimes I drive by just to see it."
    elif topic == "watch":
        if first_order == "box":
            larry "The icing's bleeding through the cardboard. She holds the box level on her knees."
        else:
            larry "She has her bus fare laid out in a row. Every time the door opens she starts counting again."
    elif topic == "listen":
        larry "Somebody's practicing saying good night. He keeps putting the emphasis on good."
    return
