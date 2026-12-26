## Night two, past the rope: the VIP room, the curtain and both endings.
## Rules in spec.md section 10, script in night-two.md.

## Every man in here is called Larry. Portraits, name colors and screen-reader names tell them apart.
define spotlight = Character("Larry", color="#ffb08a", image="spotlight", who_alt="Larry, in the spotlight")
define host = Character("Larry", color="#e8b8f0", image="host", who_alt="Larry, with the tray")
define first = Character("Larry", color="#b8bccc", image="first", who_alt="Larry, in the corner")
define newcomer = Character("Larry", color="#a8e6cf", who_alt="Larry, just arriving")

## --- Screens ---
screen vip_hotspot(target, picture, position, label, interactive):
    imagebutton:
        pos position
        idle picture
        hover Transform(picture, matrixcolor=BrightnessMatrix(0.14))
        action (Return(target) if interactive else None)
        alt label

## gap=False is the room after the curtain is closed for good (the coat ending).
screen vip_room(interactive=True, hud=True, gap=True):
    tag room

    add "bg vip" ypos -102

    if interactive:
        use room_shortcuts

    use vip_hotspot("spotlight", "hotspot vip_spotlight", (240, 276), "Larry, in the spotlight", interactive)
    use vip_hotspot("host", "hotspot vip_host", (519, 276), "Larry, with the tray", interactive)
    if gap:
        use vip_hotspot("curtain", "prop vip_curtain", (780, 214), "Gap in the curtain", interactive)
    use vip_hotspot("rope", "prop rope_inside", (912, 214), "Velvet rope, from the inside", interactive)
    use vip_hotspot("first", "hotspot vip_first", (1110, 276), "Larry, in the corner", interactive)

    if hud:
        use hero
        use room_hud(interactive)

## The lounge from behind the curtain. The last three settings are for the coat ending.
screen curtain_view(interactive=True, hud=True, newcomer_pos=None, vesper_here=True, coat_here=True):
    tag room

    add "bg lounge"
    if not coat_here:
        add "prop bare_rack" pos (39, 135)
    add "hotspot sal" pos (339, 165)
    if vesper_here:
        add "hotspot vesper" pos (105, 345)

    if interactive:
        use room_shortcuts

    use vip_hotspot("dish", ("prop bar_dish" if flags["placed_mint"] else "prop bar_dish empty"), (624, 240), "Bar dish", interactive)
    use vip_hotspot("cushion", ("prop booth_cushion" if flags["placed_token"] else "prop booth_cushion empty"), (396, 435), "Booth cushion", interactive)

    if newcomer_pos:
        add "newcomer" pos newcomer_pos

    if hud:
        use hero
    add "fg curtain"

    if interactive:
        textbutton ("Close it anyway" if flags["curtain_warned"] else "Close the curtain"):
            style_prefix "plaque"
            pos (966, 300)
            xsize 280
            action Return("close")

    if hud:
        use room_hud(interactive)

## --- Arrival ---
label vip_room:
    larry "I flash the VIP Wristband. The velvet rope parts with a dramatic swoon that only I seem to notice."
    vesper "Don't wave."
    if not (flags["picked_mint"] and flags["picked_token"]):
        larry "Behind me, Sal is already clearing away what I didn't take."

    $ current_room = "vip"
    $ shoes, facing = (108,540), 1
    $ status_message = "You're in."
    hide screen lounge
    scene bg vip with fade
    show screen vip_room(interactive=False)
    larry "Another flawless victory for charisma, mint-adjacent hygiene, and—"
    spotlight "—cushion archaeology."
    larry "Nice suit."
    spotlight "Thanks! Nice suit."
    larry "There's applause. It's a good crowd. They all clap at the same time."
    jump vip_loop

label vip_loop:
    if current_room == "curtain":
        call screen curtain_view
    else:
        call screen vip_room
    if _return == "notes":
        if current_room == "vip":
            show screen vip_room(interactive=False)
        else:
            show screen curtain_view(interactive=False)
        call screen bar_notes
        if _return is None:
            jump vip_loop
        if _return[0] == "story":
            call napkin_story(_return[1])
            jump vip_loop
        $ target = _return[1]
    else:
        $ target = _return
    if current_room == "curtain":
        show screen curtain_view(interactive=False)
    else:
        show screen vip_room(interactive=False)
    if isinstance(target, tuple):
        call approach(target[1])
        jump vip_loop
    call approach(MARKS[target], selected_item is not None or target in ("dish","cushion","close"))
    if not _return:
        jump vip_loop
    $ used_item = selected_item
    $ turns_taken += 1
    if used_item is not None:
        $ clear_selection()

    if current_room == "curtain":
        call curtain_action(target, used_item)
        if _return == "closed":
            jump ending_coat
        if flags["placed_mint"] and flags["placed_token"]:
            jump ending_spotlight
    else:
        call vip_action(target, used_item)
        if len(vip_clicks) == len(VIP_TARGETS) and not flags["house_duty"]:
            if full_game:
                call work_shift(3, 6)
                $ shoes, facing = (465,540), 1
                show screen vip_room(interactive=False)
            call house_duty

    jump vip_loop

## --- The room: three men, the curtain, the rope ---
label vip_action(target, used_item):
    if target in ("spotlight", "host", "first"):
        if flags["house_duty"]:
            larry "He only smiles."
            return
        if used_item == "vip_wristband":
            larry "He's already wearing one. We match."
            return
        if used_item is not None:
            larry "He pats his own pocket and smiles. He's got one."
            return

    if target == "curtain" and flags["house_duty"]:
        $ current_room = "curtain"
        $ status_message = "Setting the mood."
        show screen curtain_view(interactive=False)
        vesper "Already?"
        return

    $ clicks = count_vip_click(target)

    if target == "spotlight":
        if clicks == 1:
            spotlight "[night_one['suave']] Suave. [night_one['moves']] moves."
            if night_one["fails"] == 0:
                spotlight "Not one fail gag. Not one."
            elif night_one["fails"] == 1:
                spotlight "One fail gag. It got a laugh."
            else:
                spotlight "[night_one['fails']] fail gags. All on purpose."
            spotlight "[night_one['rank']]. They put it on a card."
            spotlight "Did she ask about me?"
            larry "Who?"
            spotlight "Right. Right! Who."
            larry "Good-looking guy. Reminds me of somebody."
        elif clicks == 2:
            spotlight "If she does ask, I'm right here. You can see this spot from the booth when the curtain's open."
        else:
            spotlight "You're in my light a little. No, a little's fine."

    elif target == "host":
        if clicks == 1:
            host "There he is! Tonight's the night, am I right?"
            larry "How long's tonight been going?"
            host "That's the beauty of it."
            larry "He moves his toothpick to the other side of his smile. The smile stays where it is."
        elif clicks == 2:
            host "Everybody's having a great time. Say it with me."
            larry "I say it with him. So does everybody else."
        else:
            host "Champagne? It's empty. We toast anyway."

    elif target == "first":
        if clicks == 1:
            first "I only came in for the one drink."
            larry "What are you having?"
            first "I don't think I ordered."
            larry "He's holding half a pretzel. He isn't eating it."
            first "That's my coat out there on the rack. The tan one."
        elif clicks == 2:
            first "Everybody in here says it's theirs."
        else:
            first "Is it still raining?"

    elif target == "curtain":
        if clicks == 1:
            larry "There's a gap in the curtain. The whole lounge fits in it. The bar. The booth. Her."
            larry "The velvet's worn thin right here, at about the height you'd wave."
        else:
            larry "She's looking at her drink the way you look at a clock."

    elif target == "rope":
        if clicks == 1:
            larry "The hook's on this side. I check it twice. Then I fix my hair."
        else:
            larry "It lifts right off. I put it back so nobody trips."
    return

label house_duty:
    larry "The applause stops. All at the same time."
    host "House duty, handsome. New fella's due."
    # He hands over only what Larry didn't carry in.
    if has_item("pocket_mint") and has_item("brass_token"):
        larry "He holds out the tray. It's empty. He's looking at my pockets."
    elif has_item("pocket_mint"):
        larry "He holds out the tray. One token. He nods at my pocket for the rest."
    elif has_item("brass_token"):
        larry "He holds out the tray. One mint. He nods at my pocket for the rest."
    else:
        larry "He holds out the tray. One mint. One token."
    host "You know where they go."
    larry "I do, actually."
    $ flags["house_duty"] = True
    $ add_item("pocket_mint")
    $ add_item("brass_token")
    $ status_message = "House duty."
    return

## --- Behind the curtain: set the table, or don't ---
label curtain_action(target, used_item):
    if target == "close":
        if not flags["curtain_warned"]:
            $ flags["curtain_warned"] = True
            larry "Someone's at the door. If I close this now, he won't find a thing."
            return
        if flags["placed_mint"] or flags["placed_token"]:
            $ flags["placed_mint"] = False
            $ flags["placed_token"] = False
            larry "I take it back. I don't know why I take it back."
        return "closed"

    if target == "dish":
        if flags["placed_mint"]:
            larry "One lone mint. It looks like it's always been there."
        elif used_item == "pocket_mint":
            $ remove_item("pocket_mint")
            $ flags["placed_mint"] = True
            $ flags["curtain_warned"] = False
            $ adjust_suave(5, "Setting the mood.")
            larry "One lone mint. I turn it so the wrapper catches the light."
        elif used_item is not None:
            larry "That isn't what goes in the dish."
        else:
            larry "Just toothpicks. It looks wrong empty."
        return

    if flags["placed_token"]:
        larry "The seam's already closed up around it."
    elif used_item == "brass_token":
        $ remove_item("brass_token")
        $ flags["placed_token"] = True
        $ flags["curtain_warned"] = False
        $ adjust_suave(5, "Setting the mood.")
        larry "I push it down into the seam, past the pretzel. Somebody's going to be so happy."
    elif used_item is not None:
        larry "That isn't what goes in the cushion."
    else:
        larry "Just the pretzel. It looks wrong down there by itself."
    return

## --- Ending A: the spotlight ---
label ending_spotlight:
    $ current_room = "vip"
    hide screen curtain_view
    scene bg vip with fade
    show screen vip_room(interactive=False, hud=False)
    host "Beautiful. Beautiful! Take the spot."
    spotlight "Oh. Already? No, no. Go ahead. It's warm."
    larry "The applause starts. They all clap at the same time."
    if full_game:
        $ curtain_choice = "spot"
        jump last_bus
    hide screen vip_room
    call screen lounge_win_card(suave, get_suave_rank(), turns_taken, total_fails(), final=True)
    return

## --- Ending B: the coat ---
label ending_coat:
    show screen curtain_view(interactive=False, hud=False, newcomer_pos=(720, 237))
    newcomer "Friday night. Freshly pressed polyester. A lounge so dimly lit my—"
    newcomer "Huh. Just toothpicks."
    show screen curtain_view(interactive=False, hud=False, newcomer_pos=(267, 330))
    newcomer "Evening, gorgeous. Mind if I join you?"
    vesper "Yes. I mind."
    newcomer "Oh. Fair enough. Have a good night."
    vesper "...You too."
    show screen curtain_view(interactive=False, hud=False, coat_here=False)
    larry "He takes the tan coat off the rack. It fits him."
    larry "She finishes her drink. I've never seen the bottom of that glass before."
    show screen curtain_view(interactive=False, hud=False, coat_here=False, vesper_here=False)
    larry "Then she gets up and goes home."

    $ current_room = "vip"
    hide screen curtain_view
    scene bg vip with fade
    show screen vip_room(interactive=False, hud=False, gap=False)
    larry "I close the last inch. Nobody claps."
    host "New fella's late."
    larry "Yeah."
    host "He'll be along."
    first "That was my coat."

    if full_game:
        $ curtain_choice = "coat"
        jump last_bus
    $ persistent.larry_left = True
    hide screen vip_room
    scene black
    $ renpy.pause(1.5)
    return  # to the title screen, which now has nobody under the lamp
