## The house is freely traversable within each act. Keys are stable across acts.
screen house(interactive=True):
    tag room
    if location == 0 and act == 1 and not finished(0):
        add "bg broken_sign"
    elif location == 3 and discoveries.get("lamp"):
        add "bg lamp_taken" ypos -78
    elif location == 0 and discoveries.get("signal"):
        add "bg plymouth"
    else:
        add SCENERY[location] ypos (-78 if location in (1,3,5) else 0)
    if location == 4 and act == 2 and not finished(4):
        add Solid("#04041668") xysize (1280,720)
    if location == 5 and discoveries.get("address"):
        add Solid("#ffdfaf59") pos (780,189) xysize (426,57)
    if interactive:
        use walk_controls
        use hud_topbar
        if show_hint:
            frame:
                pos (30,68)
                background Solid("#180d23f5")
                padding (14,5)
                text get_hint() size 19 color "#ffe08a"
        for i, point in enumerate(LANDMARKS[location]):
            $ caption, px, top, bottom = point
            $ lift = 78 if location in (1,3,5) else 0
            $ completed = act != 3 and i == JOB_SPOTS[location] and finished(location)
            key ("K_%d" % (i+1)) action Return(("look",i))
            button:
                xpos px*3 xanchor 0.5 ypos max(156,top*3-lift)
                xysize (315, bottom*3-lift-max(156,top*3-lift))
                background None
                hover_background Solid("#ffe08a30")
                action Return(("look",i))
                alt caption
            textbutton ("%d   %s%s" % (i+1, caption, "   •" if completed else "")):
                style "check_button"
                xsize 303 ysize 48
                xpos px*3 xanchor 0.5 ypos 108
                text_idle_color ("#a8e6cf" if completed else "#fff2dd")
                action Return(("look",i))
    $ company = room_company()
    if company:
        $ actor_frame, actor_x, direction, actor_name = company
        $ direction = 1 if shoes[0] > actor_x else -1
        imagebutton:
            pos (actor_x-84,231)
            idle standing_actor(actor_frame,direction)
            hover Transform(standing_actor(actor_frame,direction),matrixcolor=BrightnessMatrix(0.15))
            focus_mask True
            action (Return(("talk",0)) if interactive else None)
            alt ("Speak with " + actor_name)
    if act < 3:
        $ guest_id = GUEST_BY_ROOM[location]
        $ gx = guest_position()
        $ guest_art = guest_sprite(guest_id, 1 if shoes[0] > gx else -1)
        imagebutton:
            pos (gx-84,231)
            idle guest_art
            hover Transform(guest_art,matrixcolor=BrightnessMatrix(0.15))
            focus_mask True
            action (Return(("guest",guest_id)) if interactive else None)
            alt ("Chat with " + GUEST_NAMES[guest_id])
    use hero
    if interactive:
        frame:
            pos (0,515)
            xysize (1280,205)
            background Solid("#100818f7")
            padding (24,12)
            vbox:
                spacing 8
                fixed:
                    xysize (1232,35)
                    text (("I   •   ON THE CLOCK","II   •   AFTER HOURS","III   •   THE LAST BUS")[act-1] + "    /    " + PLACES[location]) size 24 bold True color "#ffe08a" xsize 751
                    text ("Jobs done   %d / 3" % sum(finished(k) for k in routes()) if act < 3 else "Find the address. Get someone home.") size 21 color "#a8e6cf" xalign 1.0
                $ contents = [name for flag,name in POCKETS if discoveries.get(flag)]
                text ("Carrying   /   " + (", ".join(contents) if contents else "Explore the room. Use the names below to travel.")) color "#ecd9e5" size 19
                hbox:
                    spacing 9
                    for k in routes():
                        key TRAVEL[k] action Return(("go",k))
                        textbutton (TRAVEL[k].upper() + "   " + PLACES[k]):
                            style "check_button"
                            xsize (199 if act == 3 else 289)
                            text_size 19
                            background Solid("#245047" if k == location else "#45243b")
                            action Return(("go",k))
                    if act != 3 and all(finished(k) for k in routes()):
                        key "e" action Return(("done",0))
                        textbutton "E   Finish shift" style "check_button" xsize 282 action Return(("done",0)) text_idle_color "#ffe08a"
                key "t" action Return(("talk",0))
                hbox:
                    spacing 40
                    textbutton ("T   " + (("Talk to " + actor_name) if company else "Call out into the empty room")):
                        text_size 20 text_idle_color "#ffb9d6" text_hover_color "#ffffff"
                        action Return(("talk",0))
                    if act < 3:
                        key "c" action Return(("guest",guest_id))
                        textbutton ("C   Chat with " + GUEST_NAMES[guest_id]):
                            text_size 20 text_idle_color "#ffe08a" text_hover_color "#ffffff"
                            action Return(("guest",guest_id))
                        key "b" action Return(("dates",0))
                        textbutton "B   Date book" action Return(("dates",0)) text_size 20 text_idle_color "#a8e6cf" text_hover_color "#ffffff"

screen found_solution(tool):
    modal True
    add Solid("#13081bbd") xysize (1280,720)
    vbox:
        align (0.5,0.5)
        spacing 15
        text JOBS[shift][0] color "#ffe08a" size 34 bold True
        for i, pair in enumerate([("use","Use the " + tool),("board","Work it out by hand"),("back","Return to the room")]):
            key ("K_%d" % (i+1)) action Return(pair[0])
            textbutton ("%d   %s" % (i+1,pair[1])) style "check_button" xsize 535 action Return(pair[0])
    key "game_menu" action Return("back")

label explore_house:
    $ shoes, facing = (1146,501), -1
    $ status_message = "1–3 inspect • T talks • M toggles walking"
label resume_exploration:
    while True:
        call screen house
        $ verb, point_id = _return
        if verb == "go":
            if location != point_id:
                $ shoes, facing = ((96,501),1) if point_id > location else ((1146,501),-1)
            $ location = point_id
            $ status_message = PLACES[location]
        elif verb == "dates":
            call date_book(False)
        elif verb == "done":
            return
        else:
            show screen house(interactive=False)
            if verb == "floor":
                call approach(point_id)
                jump resume_exploration
            call approach(house_mark(verb,point_id), verb == "look")
            if not _return:
                jump resume_exploration
            $ turns_taken += 1
            if verb == "guest":
                call chat_up(point_id)
            elif verb == "talk":
                call house_talk
            elif act == 3:
                call after_hours(point_id)
                if passenger:
                    return
            elif point_id == JOB_SPOTS[location]:
                if finished(location):
                    larry "I've done that job. If I stand here looking competent they'll give me another."
                else:
                    call run_job
            else:
                call inspect_house(location, point_id)

label inspect_house(place, spot):
    if place == 0:
        if spot == 1:
            if discoveries.get("cuecard"):
                larry "The poster's blank on this side. I should know. I took the other side."
            else:
                $ discoveries["cuecard"] = True
                larry "Tonight's magician has taped his running order to the glass. Backwards, for the benefit of people leaving."
                larry "I peel off the cue sheet. I can use this on stage."
        else:
            larry "Last bus, twelve oh six. There's a little picture of a man running beside it."
            larry "First piece of municipal art I've really felt."
    elif place == 1:
        if spot == 0:
            larry "One adhesive bandage, one antacid, and a photograph of what the meat should look like."
            sal "You find my glasses?"
        elif discoveries.get("wire"):
            larry "The remaining drawer is marked drawers. I respect a man who knows when to stop."
        else:
            $ discoveries["wire"] = True
            larry "A coil of copper wire from a novelty bow tie. The little tag says it still works."
            sal "That's the pull cord for the sign's master switch. I was wondering where I put it."
    elif place == 2:
        if spot == 0:
            if discoveries.get("cup"):
                larry "A pair of handcuffs. Both ends are already attached to the trunk."
            else:
                $ discoveries["cup"] = True
                larry "The magician's bottomless cup has a false bottom and a very real four-ounce mark."
                larry "Into the pocket. The bar could use some magic."
        else:
            larry "Somebody's written BREAK A LEG in lipstick."
            vesper "It's a list of things the last magician did."
    elif place == 3:
        if spot == 0:
            larry "All the tickets have the same number. Six. On some of them the ink's gone brown."
            first "Turn one over."
            larry "An address in pencil. It's been rubbed out hard enough to tear the paper."
        elif discoveries.get("lamp"):
            larry "There's a clean little circle in the dust where the lamp was."
        else:
            $ discoveries["lamp"] = True
            first "I said don't let him give it to you."
            larry "I took it myself."
            first "Well. That's different."
    elif place == 4:
        if spot == 0:
            if discoveries.get("plug"):
                larry "I put my ear to the hole. Someone in there clears his throat."
            else:
                $ discoveries["plug"] = True
                larry "A little brass plug marked SILENT. Same shape as the sockets on the applause desk upstairs."
                host "We keep that down here for a reason."
        else:
            larry "The minute hand's worn a groove between eleven forty-three and midnight."
            host "People like a long evening."
    elif spot == 0:
        if discoveries.get("claims"):
            larry "The empty drawer has a label inside. RETURN TO COAT CHECK."
        else:
            $ discoveries["claims"] = True
            larry "The coat claim book. Every entry is in my handwriting."
            larry "Nice to see penmanship making a comeback."
    else:
        larry "A strip of film hangs out the back. Every frame is a different man holding his hand up in front of his face."
        spotlight "That's how you tell when the show's over."
    return

label use_find:
    if shift == 0:
        larry "I hook the pull cord over the master switch. One tug and the whole block turns pink."
    elif shift == 1:
        larry "I measure up to the line and tap the cup twice. Out comes the juice. And a very small silk scarf."
    elif shift == 2:
        larry "I read the cue sheet out loud. The rabbit corrects me exactly once."
    elif shift == 3:
        larry "Under ALTERATIONS there's a sketch of every hook. I move the rail, coats and all."
    elif shift == 4:
        larry "The lamp has a little flap on the side. Open it and the light spreads all the way across the floor."
        first "Nobody ever reads the instructions."
    else:
        larry "I seat the brass plug in the socket marked HOUSE. The applause dies halfway through a clap."
    return

label house_talk:
    if act == 3:
        if location == 0:
            first "I'm still here. I just stepped out of the light."
        elif location == 1:
            larry "Sal? The ice machine drops one cube into a bucket. I wait for a second one."
        elif location == 2:
            larry "Hello?"
            larry "My voice comes back without the question mark."
        elif location == 3:
            first "Check the seams. My wife used to sew things into the lining so I couldn't lose them."
        elif location == 4:
            host "It's not too late to put everybody back where you found them."
        else:
            spotlight "If you find the film, run the sound with it. I want to hear her again."
    elif location == 0:
        sal "My old man used to sit across the street in a green Plymouth."
        sal "When I was done closing he'd flash the lights twice. That meant I didn't have to take the bus."
    elif location == 1:
        sal "The magician borrowed my measuring cup. You see a rabbit with a drinking problem, follow him."
    elif location == 2:
        vesper "I used to introduce the acts. Then the owner found out I'd do it for free if he let me insult them."
        larry "How would you introduce me?"
        vesper "Briefly."
    elif location == 3:
        first "She'd put the bus money in my pocket every morning. I used to think it was change I'd forgotten."
    elif location == 4:
        host "Don't worry about the man at the back. He's always the slowest."
        larry "Bad leg?"
        host "He's looking over his shoulder."
    else:
        spotlight "They used to let us pick the film on our birthdays."
        spotlight "After a while everybody picked the same one."
    return
