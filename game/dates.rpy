## Four possible weekends. A date can be set aside between decisions.
label date_night:
    $ reset_lounge_state()
    call date_book(True)
    return

label date_book(standalone):
    $ renpy.dynamic("current_room","shoes","facing","status_message","show_hint","instant_steps")
    $ current_room = "date"
    $ show_hint = False
    while True:
        call screen little_black_book(standalone)
        if _return == "back":
            return
        call outing(_return)

screen little_black_book(standalone):
    tag room
    modal True
    add "bg lounge"
    add Solid("#100817e9") xysize (1280,720)
    vbox:
        pos (76,40)
        spacing 13
        text "LARRY'S LITTLE BLACK BOOK" color "#ffe08a" size 38 bold True
        text ("Pick a date. Each weekend tells its own story." if standalone else "A glimpse of a weekend to come. Return to Friday whenever you like.") size 21
        for i, name in enumerate(DATE_NAMES[:4]):
            $ unlocked = can_invite(i,standalone)
            $ result = date_endings.get(i)
            $ info = ("Replay   /   " + DATE_TITLES[i][result] if result is not None else "Resume" if i in date_answers else "Ask her out" if unlocked else "Chat first • " + PLACES[i if act == 1 else (4,5,3)[i]])
            if unlocked:
                key ("K_%d" % (i+1)) action Return(i)
            $ next_id = i+4
            $ ready = unlocked and (result == 2 or next_id in second_memories)
            if ready:
                key ("K_%d" % (next_id+1)) action Return(next_id)
            fixed:
                xysize (1128,103)
                button:
                    xysize (790,103)
                    background Solid("#442337" if unlocked else "#241729")
                    hover_background Solid("#743455")
                    action (Return(i) if unlocked else None)
                    alt ("%d. %s. %s" % (i+1,name,info))
                    add Transform(date_portrait(i),crop=(0,0,108,102)) pos (3,0)
                    text ("%d    %s" % (i+1,name)) pos (135,14) bold True size 27 color "#ffb9d6"
                    text (DATE_STOPS[i][0][0] + "   /   " + DATE_STOPS[i][1][0]) pos (135,56) size 18 color "#fff2dd"
                    text info xalign 0.97 ypos 17 size 18 color "#a8e6cf"
                button:
                    pos (800,0)
                    xysize (328,103)
                    background Solid("#184545" if ready else "#261c30")
                    hover_background Solid("#25675e")
                    action (Return(next_id) if ready else None)
                    if ready:
                        add Transform(date_portrait(next_id),crop=(0,0,108,102)) pos (217,0)
                    $ mode = ("Replay" if next_id in date_endings else "Resume" if next_id in date_answers else "Second date")
                    text ("%d   %s" % (next_id+1,mode)) pos (14,13) size 22 color ("#ffe08a" if ready else "#b09cb6")
                    $ subtitle = DATE_TITLES[next_id][date_endings[next_id]] if next_id in date_endings else DATE_STOPS[next_id][0][0]
                    text (subtitle if ready else "Earn a romantic ending") pos (14,47) xmaximum 206 size 18 color "#e2d1df"
        hbox:
            spacing 16
            textbutton ("Back to title" if standalone else "Back to Friday") style "check_button" xsize 320 action Return("back")
            textbutton "Save" style "check_button" xsize 175 action ShowMenu("save")
            textbutton "Load" style "check_button" xsize 175 action ShowMenu("load")
    key "game_menu" action Return("back")

screen date_scene(person, stop, interactive=True, hud=True):
    tag room
    $ place = DATE_STOPS[person][stop]
    add place[1]
    $ side = -1 if shoes[0] < 639 else 1
    $ companion = date_sprite(person,side)
    if interactive:
        use walk_controls
        use hud_topbar
        for i in range(2):
            $ do_it = Return(i)
            key ("K_%d" % (i+1)) action do_it
            button:
                pos (i*795,75)
                xysize (485,377)
                background None
                hover_background Solid("#ffe08a22")
                action do_it
                alt place[2+i]
        key "t" action Return("talk")
        key "y" action Return("chat")
        key "b" action Return("book")
        if show_hint:
            frame:
                pos (16,68)
                background Solid("#140b10ee")
                text DATE_HINTS[person][stop] size 20 color "#ffe08a"
    imagebutton:
        pos (555,240)
        idle companion
        hover Transform(companion,matrixcolor=BrightnessMatrix(0.15))
        focus_mask True
        action (Return("talk") if interactive else None)
        alt ("Talk with " + DATE_NAMES[person])
    use hero
    if interactive:
        frame:
            pos (0,523)
            xysize (1280,197)
            background Solid("#140b10f7")
            padding (32,14)
            vbox:
                spacing 12
                text ("%s    /    %s    •    Stop %d of 2" % (DATE_NAMES[person],place[0],stop+1)) size 26 color "#ffe08a" bold True
                hbox:
                    spacing 15
                    for i in range(2):
                        textbutton ("%d    %s%s" % (i+1,place[2+i],"    • Done" if stop*2+i in date_answers[person] else "")) style "check_button" xsize 395 action Return(i)
                    textbutton ("T    Talk with " + DATE_NAMES[person]) style "check_button" xsize 390 action Return("talk")
                hbox:
                    spacing 50
                    textbutton "B    Back to date book" text_size 21 text_idle_color "#a8e6cf" action Return("book")
                    textbutton "Y    Voice chat" text_size 21 text_idle_color "#a8e6cf" action Return("chat")
                    text "Visit both landmarks with 1 and 2." size 19 color "#e2d1df" yalign 0.5

screen date_choice(person,lead,options):
    modal True
    frame:
        pos (25,15)
        xsize 1230
        background Solid("#140b10f0")
        padding (22,12)
        text (DATE_NAMES[person] + "   /   " + lead) size 22 color "#ffe08a"
    frame:
        pos (0,507)
        xysize (1280,213)
        background Solid("#140b10fc")
        padding (36,10)
        vbox:
            spacing 6
            for i, option in enumerate(options):
                key ("K_%d" % (i+1)) action Return(i)
                textbutton ("%d    %s" % (i+1,option[0])) style "check_button" xsize 1208 action Return(i)
    key "game_menu" action Return("back")

label outing(person):
    $ renpy.dynamic("stop","answer","step","lead","options","result","selection")
    $ stop = 0
    $ shoes, facing = (405,501),1
    $ status_message = "Date night • H for a clue • M toggles walking"
    if person not in date_answers or person in date_endings:
        if person >= 4 and date_endings.get(person-4) == 2:
            $ second_memories[person] = dict(date_answers[person-4])
        $ persona_history.pop(person,None)
        $ date_answers[person] = {}
        $ date_endings.pop(person,None)
        show screen date_scene(person,0,False)
        if person >= 4:
            call second_invitation
        else:
            call invitation
    else:
        $ stop = len(date_answers[person]) // 2
    while len(date_answers[person]) < 4:
        call screen date_scene(person,stop)
        $ selection = _return
        if selection == "book":
            return
        show screen date_scene(person,stop,False)
        if isinstance(selection,tuple):
            call approach(selection[1])
        elif selection == "chat":
            call date_chat(person,stop)
        elif selection == "talk":
            call approach((495,501,1))
            if _return:
                show screen date_activity(person,stop*2 + int(stop == 0 and person in (1,2)))
                call date_line(person,DATE_HINTS[person][stop])
        else:
            $ step = stop*2+selection
            call approach(((351,501,-1),(924,501,1))[selection], True)
            if _return:
                if step in date_answers[person]:
                    larry "I know better than to ask for a second take on that one."
                else:
                    $ lead, options = DATE_BEATS[person][step]
                    show screen date_activity(person,step)
                    call date_line(person,lead)
                    call screen date_choice(person,lead,options)
                    if _return != "back":
                        $ answer = _return
                        $ date_answers[person][step] = answer
                        $ facing = 1 if selection == 0 else -1
                        show screen date_activity(person,step,answer)
                        larry "[options[answer][2]]"
                        call date_line(person,options[answer][3])
                        if len(date_answers[person]) == 2:
                            if person >= 4:
                                call second_transition
                            else:
                                call change_of_scene
                            $ stop = 1
                            $ shoes, facing = (405,501),1
                            show screen date_scene(person,1,False)
                            with dissolve
    $ result = date_result(person)
    $ date_endings[person] = result
    $ shoes, facing = (495,501),1
    show screen date_scene(person,1,False,hud=False)
    if person >= 4:
        call second_farewell
    else:
        if result == 2:
            if person+4 not in date_answers:
                $ second_memories[person+4] = dict(date_answers[person])
            call date_dance(person)
        call date_goodnight
    while True:
        call screen date_card(person,result)
        if _return == "highlights":
            call highlights(person)
        elif _return == "replay":
            call moment(person,0)
            call moment(person,1)
            call moment(person,2)
        else:
            return

screen date_card(person,result):
    modal True
    frame:
        pos (0,517)
        xysize (1280,203)
        background Solid("#140b10fa")
        padding (42,14)
        vbox:
            spacing 8
            text (DATE_NAMES[person] + "   /   " + ("A bust","New friends","Going steady" if person >= 4 else "A second date")[result]) color "#ffb9d6" size 23
            text DATE_TITLES[person][result] size 36 bold True color "#ffe08a"
            hbox:
                spacing 20
                textbutton "Back to date book" style "check_button" xsize 389 action Return()
                textbutton "P   Replay date" style "check_button" xsize 310 action Return("highlights")
                key "p" action Return("highlights")
                if result == 2:
                    textbutton "R   Replay our dance & kiss" style "check_button" xsize 414 action Return("replay")
                    key "r" action Return("replay")
    key "K_RETURN" action Return()


label date_line(person, words):
    if person % 4 == 0:
        ruby "[words]"
    elif person % 4 == 1:
        gloria "[words]"
    elif person % 4 == 2:
        kit "[words]"
    else:
        vesper "[words]"
    return

## Interludes take over the room layer so the idle sprites cannot show through.
## Re-show the regular date before dialogue or the ending card resumes.
label moment(person, phrase):
    call screen duet(person,phrase)
    show screen date_scene(person,1,False,hud=False)
    return

screen duet(person, phrase):
    tag room
    modal True
    add DATE_STOPS[person][1][1]
    add Solid("#10081870") xysize (1280,720)
    add DynamicDisplayable(duet_frame, person, phrase) pos (320,103)
    $ description = ("Larry and %s take each other's hands.", "Larry and %s dance together.", "Larry and %s share a kiss.")[phrase] % DATE_NAMES[person]
    frame:
        pos (0,600)
        xysize (1280,120)
        background Solid("#140b10ef")
        padding (32,18)
        vbox:
            spacing 6
            text description size 26 color "#ffe08a"
            text "Click or press Space to skip this moment." size 19 color "#e2d1df"
    timer (DUET_TIMING[phrase][1]/12.0) action Return()
    key "dismiss" action Return()
    key "game_menu" action Return()

label date_dance(person):
    if person == 0:
        ruby "Give me your hand. I want to see how you handle a tight corner."
    elif person == 1:
        gloria "We've got a couple of minutes before the news. May I have this dance?"
    elif person == 2:
        kit "Take my hand. Now watch my feet. That's where the misdirection is."
    else:
        vesper "You can put down the dirt now, Larry. I want both hands."
    call moment(person,0)
    call moment(person,1)
    return

screen date_activity(person, step, answer=-1, hud=True):
    tag room
    add Solid("#140b10") xysize (1280,720)
    add DynamicDisplayable(outing_frame, person, step, answer)

label highlights(person):
    $ renpy.dynamic("clips","clip_index")
    $ clips = list(date_answers[person])
    $ clip_index = 0
    while clip_index < len(clips):
        call screen date_clip(person, clips[clip_index])
        if _return == "back":
            $ clip_index = len(clips)
        else:
            $ clip_index += 1
    show screen date_scene(person,1,False,hud=False)
    return

screen date_clip(person, step):
    tag room
    modal True
    use date_activity(person,step,date_answers[person][step],False)
    $ place = DATE_STOPS[person][step//2]
    vbox:
        pos (42,563)
        spacing 16
        text ("%s    /    %s    •    %s" % (DATE_NAMES[person],place[0],place[2+step%2])) size 28 color "#ffe08a"
        hbox:
            spacing 20
            textbutton "Space    Next scene" style "check_button" xsize 400 action Return("next")
            textbutton "Esc    End replay" style "check_button" xsize 400 action Return("back")
    timer 4.0 action Return("next")
    key "dismiss" action Return("next")
    key "game_menu" action Return("back")
