## Act III. Both versions of the curtain leave a man behind.
label last_bus:
    hide screen vip_room
    hide screen curtain_view
    $ act = 3
    $ location = 3
    $ current_room = "tour"
    $ discoveries = {}
    $ passenger = ""
    $ selected_item = None
    scene bg coats with fade
    centered "{size=42}ACT III{/size}\n{size=30}The Last Bus{/size}"
    if curtain_choice == "spot":
        larry "They clap me all the way to the coat check. Then somebody kills the lights."
        first "You left him a mint."
        larry "And a token."
        first "I know. I can hear him looking for it."
        larry "He hands me a tan coat. The sleeves are still warm."
    else:
        larry "The hook that held the tan coat is swinging. Something's hanging from it by a single thread."
        first "He got the coat. I got the lining."
        larry "There are worse ways to split a suit."
    first "Would you do me a favor? I can't remember where I live."
    larry "What's the street?"
    first "There's a porch. I know what time the light comes on."
    larry "The last bus leaves at twelve oh six. That's plenty of time if I can find a picture of the place."
    call explore_house
    hide screen house
    if passenger == "both":
        scene bg plymouth with fade
    else:
        scene bg night_bus with fade
    jump bus_departure

label after_hours(spot):
    if location == 0:
        if spot == 0:
            if discoveries.get("signal"):
                larry "Two flashes. Across the street, two headlights answer."
            else:
                $ discoveries["signal"] = True
                larry "The master switch. Sal said two flashes meant a ride home."
                larry "I give it two. Across the street a green Plymouth blinks back."
                first "I didn't think anybody still knew that one."
        elif spot == 1:
            if curtain_choice == "spot":
                larry "Through the glass I see a guy digging in the booth. Go on, buddy. A little to your left."
                larry "I move my hand out of his line of sight."
            else:
                larry "There's a folded piece of paper tucked into the door. CLOSED. The ink's still damp."
        elif not discoveries.get("address"):
            larry "The driver opens the door and waits for a street name. I give him my best smile."
            larry "He closes the door six inches."
        elif not discoveries.get("fare"):
            larry "Exact change. The kitchen cash drawers are still open."
        else:
            call screen bus_choice
            if _return:
                $ passenger = _return
    elif location == 1:
        if spot == 0:
            larry "Sal found his glasses. The bandage is gone, too."
        elif spot == 1:
            if first_order == "box" or napkin.get("order") == "box":
                vesper "I saved you the sugar rose."
                larry "I thought your mother saved those for Mondays."
                vesper "She says some Fridays qualify."
            else:
                larry "There's a single sugar rose on the counter, hard enough to cut glass."
        elif discoveries.get("fare"):
            larry "I leave the rest in the drawer. My hand goes back and straightens the bills."
        else:
            $ discoveries["fare"] = True
            larry "A little paper envelope. BUS. There's enough for one fare and a note in ballpoint."
            larry "‘If you miss it, give the sign two flashes. I'll wait across the street.’"
    elif location == 2:
        if spot == 0:
            larry "The rabbit's gone. There's a perfect little suit hanging inside the lid."
        elif spot == 1:
            larry "The last act on the bill is a blank space with a staple through it."
            if curtain_choice == "spot":
                larry "Somebody's pencilled my measurements in the margin."
        elif discoveries.get("key"):
            larry "My reflection has a stripe of clean glass across its mouth."
        else:
            $ discoveries["key"] = True
            larry "I rub a little lipstick off the mirror. There's a key taped underneath, flat as a dime."
            larry "‘Film library.’ Convenient. I was starting to run out of places to look handsome."
    elif location == 3:
        if spot == 0:
            larry "There's a claim slip here for a pair of glasses, a wedding ring and a Wednesday afternoon."
        elif spot == 1:
            if not discoveries.get("slide"):
                $ discoveries["slide"] = True
                larry "That slide from the lining. Sal's sign on one side. A little house in the reflection of the window."
                first "That's it. That's our porch."
                larry "If I blow it up in the projection booth I might be able to read the number."
            else:
                first "Leave the coat. The pockets are empty now."
        else:
            larry "By lamplight I can make out something stitched inside the collar. PLEASE RETURN TO."
            larry "The name has worn away."
    elif location == 4:
        if spot == 0:
            if discoveries.get("voice"):
                larry "The spool's in my pocket. My fingers keep turning it."
            else:
                $ discoveries["voice"] = True
                larry "The speaker grille swings open. There's a reel of tape inside, labelled SOUND FOR HOME MOVIE."
                first "Does it say who took it?"
                larry "It says don't record over it."
        elif spot == 1:
            larry "Four sets of wet footprints come out of the dark. Three lead back in."
        else:
            larry "Twelve oh five. The second hand is moving. I hadn't realized how much I'd missed that."
    elif spot == 0:
        if discoveries.get("film"):
            larry "Every other can in the drawer is marked FRIDAY. I leave them shut."
        elif not discoveries.get("key"):
            larry "Locked. There's a pink thumbprint on the handle. Same shade as the writing on the stage mirror."
        else:
            $ discoveries["film"] = True
            larry "The little key turns. Under a hundred cans of Friday there's a single reel marked SATURDAY MORNING."
            first "That's the one she shot through the front window."
    elif spot == 1:
        if discoveries.get("address"):
            larry "Six Linden Avenue. I say it again so there'll be two of us who know."
        elif not discoveries.get("slide"):
            larry "There's an empty slide mount in front of the lens. I need that picture from the tan coat."
        elif not discoveries.get("film"):
            larry "The house number's a blur. I need another angle. Maybe one of those film cans in the archive."
        elif not discoveries.get("voice"):
            larry "There's the number six on the porch. A woman on the film is saying the street name."
            larry "No sound. A cable from the tape deck runs downstairs to the left speaker."
        else:
            $ discoveries["address"] = True
            larry "I slip the slide in, thread the film and start the tape. The two pictures line up."
            scene bg marquee
            hide screen house
            larry "The sign. The green Plymouth. The picture wobbles and swings around."
            scene bg linden with dissolve
            "A woman's voice" "Six Linden Avenue. Saturday morning. Here's my husband coming back from his big night out."
            first "I was bringing her the paper."
            "A woman's voice" "Wave, sweetheart. You're going to want to remember how good you looked."
            larry "He lifts his hand. For once he isn't checking his hair."
            first "Can you run that last little bit again?"
            larry "I run it until he says when."
            scene bg projection
            if curtain_choice == "spot":
                spotlight "There's a new fella downstairs who'd like that address."
                larry "Let him find his own."
            else:
                first "Somebody's turned off the sign. I can see the house a lot better."
    else:
        larry "A tiny brass plaque says PLEASE LEAVE THE AUDIENCE AS YOU FOUND IT."
        larry "I leave my fingerprints on it."
    return

screen bus_choice():
    modal True
    add Solid("#100818d9") xysize (1280,720)
    vbox:
        align (0.5,0.5)
        spacing 16
        text "12:06    /    LINDEN AVENUE" color "#ffe08a" size 36 bold True
        text "One fare. The driver holds out his hand." size 24
        textbutton "1    Give the man from the corner the fare" style "check_button" xsize 720 action Return("first")
        key "K_1" action Return("first")
        textbutton "2    Take the bus yourself" style "check_button" xsize 720 action Return("self")
        key "K_2" action Return("self")
        if discoveries.get("signal"):
            textbutton "3    Walk over to the Plymouth together" style "check_button" xsize 720 action Return("both")
            key "K_3" action Return("both")
        else:
            text "Across the street, a green car waits in the dark." size 21 color "#a8e6cf"
        textbutton "4    Step back from the curb" style "check_button" xsize 720 action Return("")
        key "K_4" action Return("")
    key "game_menu" action Return("")

label bus_departure:
    if passenger == "first":
        larry "I tuck the coins in his palm. He counts them twice."
        first "You coming?"
        larry "I'm waiting for somebody."
        larry "He climbs aboard. Halfway down the block a hand comes up in the rear window."
        if curtain_choice == "spot":
            host "Your spot's still warm."
            larry "I go back inside. The new guy's already halfway through my opening line."
        else:
            larry "I sit on the curb till the bakery across the street raises its blind."
            larry "I didn't know that was a bakery."
    elif passenger == "self":
        larry "I pay the driver. The man on the curb has his hand up. I don't know whether he's waving or asking me to wait."
        scene bg linden with dissolve
        larry "Six Linden Avenue. A light comes on over the porch."
        "A woman's voice" "Did you remember the paper?"
        larry "I look down. There's a newspaper under my arm."
        if curtain_choice == "spot":
            larry "It's Friday's."
        else:
            larry "It's the Saturday edition. I leave it on the step and walk on."
    else:
        larry "We cross the street together. The passenger door sticks. We both know to lift it a little."
        sal "Slide over. Watch the upholstery."
        first "Where's your dad?"
        sal "He lets me drive on Saturdays."
        if curtain_choice == "spot":
            larry "Through the back window I see a man in a white suit take his place under the light."
            larry "I keep watching till we turn the corner."
        else:
            larry "Behind us the lounge goes dark, one letter at a time."
            first "I used to think it would make a noise."
        sal "You boys want the paper?"
        larry "We both say yes. He buys two."
    $ persistent.larry_left = passenger != "first" or curtain_choice == "coat"
    scene black with fade
    if curtain_choice == "spot":
        call screen lounge_win_card(suave, get_suave_rank(), turns_taken, total_fails(), final=True)
    else:
        centered "{size=38}SATURDAY{/size}\n{size=24}6:12 a.m.{/size}"
    return
