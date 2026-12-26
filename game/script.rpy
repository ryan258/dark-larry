## Entry point, lounge loop, the hinge into night two, and the win card

default full_game = True

label short_game:
    $ full_game = False
    jump fresh_friday

label start:
    $ full_game = True

label fresh_friday:
    $ reset_lounge_state()
    $ persistent.larry_left = False
    jump lounge_intro

label lounge_intro:
    scene bg lounge
    show screen lounge(interactive=False)
    larry "Friday night. Freshly pressed polyester. A lounge so dimly lit my confidence counts as mood lighting."
    larry "Just one crimson velvet rope between me and the VIP Lounge. How hard can it be?"
    jump lounge_loop

label lounge_loop:
    scene bg lounge
    call screen lounge
    if _return == "notes":
        show screen lounge(interactive=False)
        call screen bar_notes
        if _return is None:
            jump lounge_loop
        if _return[0] == "story":
            call napkin_story(_return[1])
            jump lounge_loop
    $ action_type, action_target = _return

    if action_type == "floor":
        show screen lounge(interactive=False)
        call approach(action_target)
        jump lounge_loop

    if action_type == "interact":
        # call screen hides the room when it returns; keep it up behind the dialogue.
        show screen lounge(interactive=False)
        call approach(MARKS[action_target], action_target in ("bar_dish", "booth_cushion") or selected_item is not None)
        if not _return:
            jump lounge_loop
        call handle_lounge_interaction(action_target, selected_item)

    if flags["door_unlocked"]:
        if night == 2:
            jump vip_room
        jump lounge_win

    jump lounge_loop

label lounge_win:
    hide screen lounge
    scene bg vip with fade

    larry "I flash the VIP Wristband. The velvet rope parts with a dramatic swoon that only I seem to notice."
    larry "Another flawless victory for charisma, mint-adjacent hygiene, and cushion archaeology."

    if full_game:
        call work_shift(0, 3)
    call screen lounge_win_card(suave, get_suave_rank(), turns_taken, total_fails())
    jump night_two

## The card fades straight into the same evening, starting over.
label night_two:
    $ night_one = {"suave": suave, "rank": get_suave_rank(), "moves": turns_taken, "fails": total_fails()}
    $ reset_lounge_state(2)
    scene black with fade
    jump lounge_intro

## Night one's card has no choices, only a way onward. The final card has Play Again and Quit.
screen lounge_win_card(final_suave, final_rank, total_turns, fail_total, final=False):
    modal True
    default ready = False
    if not final:
        # A short hold, so clicking quickly through dialogue can't skip the score
        timer 1.0 action SetScreenVariable("ready", True)
        if ready:
            button:
                xysize (1280, 720)
                background None
                action Return()
                alt "Continue"
            key "dismiss" action Return()

    add "larry big" pos (198, 384)

    frame:
        style_prefix "plaque"
        xpos 552
        ypos 210
        xsize 660
        padding (40, 34)
        background "ui panel"

        vbox:
            spacing 16
            xalign 0.5

            text ({"first":"THE LAST FARE", "self":"THE MORNING PAPER", "both":"TWO FOR THE ROAD"}.get(passenger, "VIP LOUNGE UNLOCKED")) size 36 color "#ffe08a" bold True xalign 0.5
            null height 4

            text "[final_rank]" size 40 color "#f8b0d8" bold True xalign 0.5
            text "Final Suave: [final_suave] / 100" size 28 color "#a8e6cf" xalign 0.5
            text "Interactions: [total_turns]   |   Fail Gags: [fail_total]" size 20 color "#d9c9d2" xalign 0.5

            null height 4

            if final:
                hbox:
                    spacing 24
                    xalign 0.5
                    textbutton "Play Again" action Jump("fresh_friday") xsize 220
                    textbutton "Quit" action Quit(confirm=False) xsize 220
                text "Friday night. Freshly pressed polyester." size 18 color "#a898a2" xalign 0.5
            else:
                text ("Click to continue" if ready else " ") size 18 color "#d9c9d2" xalign 0.5
