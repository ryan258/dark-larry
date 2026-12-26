## Two shifts on opposite sides of the velvet rope.
label work_shift(begin, end):
    $ current_room = "shift"
    $ shift = begin
    $ status_message = "On the clock."
    if begin == 0:
        scene bg lounge
        sal "Congratulations. You're our hundredth guest."
        larry "What do I win?"
        sal "The other ninety-nine are waiting for drinks. Take off your jacket."
        larry "I keep it on. There are legal limits to how much of this shirt you can show in public."
    else:
        hide screen vip_room
        scene bg vip
        host "You've met everybody. Now you get to see how we do it."
        first "Don't let him give you the lamp."
    $ act = night
    $ location = begin
    $ current_room = "tour"
    if act == 1:
        sal "Get the sign lit, mix my special and put on the floor show. There's a shortcut to every job if you poke around."
    else:
        host "Sort the coats. Clear the dance floor. Go upstairs and see what you can do about the audience."
    call explore_house
    hide screen house
    $ current_room = "lounge" if begin == 0 else "vip"
    $ status_message = "Off the clock."
    if begin == 0:
        scene bg vip
    return

label run_job:
    $ shift = location
    $ current_room = "shift"
    $ shift_reset()
    $ assistance = False
    call shift_intro
    if discoveries.get(POCKETS[shift][0]):
        call screen found_solution(POCKETS[shift][1])
        if _return == "use":
            call use_find
            $ shift_log.append((shift, 0, False))
            jump job_complete
        if _return == "back":
            $ current_room = "tour"
            return
    hide screen house
    scene expression SCENERY[shift]
    while not shift_won() and not assistance:
        call screen shift_board
        if _return == "leave":
            $ current_room = "tour"
            return
        if _return == "reset":
            $ shift_reset()
        elif _return == "undo":
            $ board, held, attempts, cue = job_history.pop()
        elif _return == "help":
            call screen relief
            $ assistance = _return
        else:
            $ job_history.append((list(board), held, attempts, cue))
            $ shift_move(_return)
    $ shift_log.append((shift, attempts, assistance))
    $ turns_taken += attempts
    if assistance:
        if night == 1:
            sal "Slide over. Watch the hands."
        else:
            host "That's what the spares are for."
label job_complete:
    $ current_room = "tour"
    show screen house(interactive=False)
    call shift_outro
    $ status_message = "Finished: " + JOBS[shift][0]
    return

label shift_intro:
    if shift == 0:
        sal "First, the sign. Right now the street thinks I run a place called A apostrophe."
        larry "Five switches. I used to sell these door to door."
        sal "Yeah. I know."
    elif shift == 1:
        sal "Eight measures of pineapple juice in the jug. I need four in the shaker. The lines washed off."
        larry "They come off in the dishwasher?"
        sal "Only if you use it. We had an inspection."
    elif shift == 2:
        vesper "The magician's in the men's room sewing his thumb back on. You're up."
        larry "I've done a little magic. I made a Buick disappear once."
        vesper "They repossessed it, Larry."
    elif shift == 3:
        first "Two tan coats came in from the left. Two black ones from the right. Now they want to trade ends."
        larry "Who does?"
        first "The coats."
    elif shift == 4:
        host "Four fellas left on the dance floor. One lamp. Room for two in the light."
        first "Get them all to the bar by midnight. It's eleven forty-three."
        larry "Where's the fourth guy?"
        first "Hold the lamp up to your face."
    else:
        spotlight "I tried to stop once. The gentleman next to me kept going. Got me started again."
        larry "What if I asked everybody nicely?"
        spotlight "That's what the little buttons are for."
    return

label shift_outro:
    if shift == 0:
        sal "Look at that. My name in lights."
        larry "Quite a feeling, isn't it?"
        sal "My dad hung that sign. He'd park across the street and wait for me to turn it on."
    elif shift == 1:
        larry "Four measures. Who's the lucky lady?"
        sal "Me. I take a pill the size of a travel iron."
    elif shift == 2:
        larry "The rabbit takes a bow. I've got lipstick on my collar and a live dove in my pants."
        if not any(row[2] for row in shift_log):
            vesper "You got through the whole shift without Sal lifting a finger. He'll be insufferable."
        else:
            vesper "The rabbit wants his share. Sal says he's good for it."
        sal "Take a bow. Mind the bird."
    elif shift == 3:
        first "That's the one. Second from the right. Feel the pocket."
        larry "There's a little square of glass in there. A slide."
        first "My dad took it from across the street. Hold it up to the lamp."
        larry "It's a picture of Sal's sign. There's a guy underneath it, waving."
    elif shift == 4:
        larry "The minute hand touches twelve just as the last shoe clears the parquet."
        host "Look again."
        larry "Eleven forty-three. I tap the glass. Something taps back."
    else:
        larry "For a second I can hear the rain on the roof."
        first "That's all I wanted."
        if not any(row[2] for row in shift_log):
            first "You did it all yourself. That's how they know who can take over."
        host "Places, gentlemen."
        larry "He snaps his fingers. Nine pairs of hands come together."
    return

screen relief():
    modal True
    add Solid("#100816ee") xysize (1280,720)
    vbox:
        align (0.5,0.5)
        spacing 24
        text "Let the house finish this job?" size 34 color "#ffe08a"
        text "Your score and inventory stay intact." size 24
        textbutton "Keep playing" style "plaque_button" action Return(False) xsize 520
        textbutton "Let the house finish" style "plaque_button" action Return(True) xsize 520
    key "game_menu" action Return(False)

screen shift_board():
    tag room
    $ job = JOBS[shift]
    $ accent = job[5]
    add SCENERY[shift]
    add Solid("#0c0615c9") xysize (1280,720)
    use hud_topbar
    textbutton "Leave & reset" style "check_button" pos (996,114) xsize 230 action Return("leave")
    if show_hint:
        text job[3] pos (48,74) size 20 color "#ffe08a" xsize 1180
    hbox:
        pos (48,110)
        spacing 20
        text ("0%d   /   06" % (shift+1)) size 24 color accent yalign 0.5
        text job[0].upper() size 38 bold True color "#fff2dd"
    text job[1] pos (48,166) size 27 color accent
    text job[2] pos (48,208) size 21 color "#eee2ee"
    for index in range(9 if shift == 5 else 3 if shift == 1 else 5):
        key ("K_%d" % (index+1)) action Return(index)
    if shift == 5:
        grid 3 3:
            spacing 9
            align (0.5,0.53)
            for i in range(9):
                use job_tile(i, ("CLAP" if board[i] else "quiet"), board[i], 270, 82, accent)
    else:
        hbox:
            xalign 0.5
            ypos 283
            spacing 14
            for i in range(3 if shift == 1 else 5):
                if shift == 0:
                    use job_tile(i, "SAL’S"[i], board[i], 208, 174, accent, "ON" if board[i] else "off")
                elif shift == 1:
                    use job_tile(i, ("Jug","Shaker","Cup")[i], held == i, 320, 182, accent, "%d / %d" % (board[i],(8,5,3)[i]))
                elif shift == 2:
                    use job_tile(i, ACTS[board[i]], held == i, 214, 174, accent, "ACT %d" % (i+1))
                elif shift == 3:
                    use job_tile(i, {1:"Tan  >",-1:"<  Black",0:"Empty"}[board[i]], board[i] == 1, 210, 174, "#f2c388")
                elif i < 4:
                    use job_tile(i, "%d min" % SPEEDS[i], held == i, 205, 174, accent, "BAR" if board[i] else "FLOOR")
                else:
                    use job_tile(i, "Go solo", False, 205, 174, accent)
        if shift == 2:
            text "Hat follows Rabbit directly.   •   Cane is third.   •   Gloves come after Hat.   •   Rose closes." xalign 0.5 ypos 483 size 21
        if shift == 4:
            text ("Lamp at the %s      /      %d of 17 minutes used" % ("bar" if board[4] else "floor", board[5])) xalign 0.5 ypos 483 size 23 color accent
    text (cue or "Click a control or press its number.") xalign 0.5 ypos 543 size 24 color "#fff0d8"
    add Solid(accent) pos (48,595) xysize (1184,2)
    hbox:
        pos (48,620)
        spacing 16
        text "Moves   [attempts]" size 23 color accent xsize 220 yalign 0.5
        textbutton "Reset board" style "check_button" xsize 240 action Return("reset")
        textbutton "Undo move" style "check_button" xsize 206 action Return("undo") sensitive bool(job_history)
        textbutton "Ask the house for help" style "check_button" xsize 350 action Return("help")

screen job_tile(i, caption, lit, width, height, accent, detail=""):
    button:
        xysize (width,height)
        background Solid(accent if lit else "#49384f")
        hover_background Solid("#ffffff")
        padding (4,4)
        action Return(i)
        alt ("%d. %s %s %s" % (i+1,caption,detail,"selected" if held == i else ""))
        fixed:
            add Solid(accent if lit else "#24192e") xysize (width-8,height-8)
            $ ink = "#180d23" if lit else "#f4dfed"
            text str(i+1) pos (11,8) size 20 color ink
            text caption align (0.5,0.46) bold True size (67 if shift == 0 else 28) color ink
            if detail:
                text detail align (0.5,0.83) size 22 color ink
            if shift == 1 and board[i]:
                add Solid(ink) pos (10,158) xysize (int(292*board[i]/(8,5,3)[i]),7)
