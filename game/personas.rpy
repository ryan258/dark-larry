init python:
    import weekend_chat
    def poll_chat(ticket):
        if weekend_chat.jobs.get(ticket, True) is not None:
            return "ready"

    def conversation_context(person, stop):
        notes = [DATE_STOPS[person][stop][0]]
        if person >= 4:
            notes.append("Second date. Last time Larry said:")
            notes.extend(DATE_BEATS[person-4][i][1][a][2] for i,a in second_memories[person].items())
        notes.append("Today Larry said:")
        notes.extend(DATE_BEATS[person][i][1][a][2] for i,a in date_answers[person].items())
        return " / ".join(notes)

screen chat_options(person):
    modal True
    frame:
        background Solid("#170d20f8")
        xysize (1280,310)
        pos (0,410)
        padding (40,20)
        vbox:
            spacing 12
            text ("Talk with " + DATE_NAMES[person]) size 30 color "#ffe08a"
            if weekend_chat.configured(config.basedir):
                text "Send text, recent conversation and date choices to OpenRouter. Replies are spoken on Mac. Chats stay in your saves and never affect your score." size 21
                hbox:
                    spacing 15
                    if renpy.macintosh:
                        textbutton "Mac Dictation" style "check_button" xsize 355 action Return("dictate")
                    textbutton "Type a message" style "check_button" xsize 355 action Return("type")
                    textbutton "Clear chat" style "check_button" xsize 355 action Return("clear")
            else:
                text "Optional chat is off. Set OPENROUTER_API_KEY and OPENROUTER_MODEL in the project’s .env file. You can still press T for scripted conversation." size 21
            textbutton "Back to date" style "check_button" xsize 355 action Return("back")
    key "game_menu" action Return("back")

screen chat_wait(ticket):
    modal True
    frame:
        pos (0,545)
        xysize (1280,175)
        background Solid("#170d20")
        padding (40,20)
        vbox:
            spacing 12
            text "Waiting for conversation…" size 24 color "#ffe08a"
            textbutton "Cancel" style "check_button" xsize 300 action Return("cancel")
    timer 0.15 repeat True action Function(poll_chat,ticket)
    key "game_menu" action Return("cancel")

label date_chat(person,stop):
    $ renpy.dynamic("chat_mode","ticket","message","spoken","reply","problem")
    show screen date_activity(person,stop*2)
    call screen chat_options(person)
    $ chat_mode = _return
    if chat_mode == "clear":
        $ persona_history.pop(person,None)
        return
    if chat_mode not in ("dictate","type"):
        return
    $ message = None
    if chat_mode == "type":
        call screen chat_entry(person)
        $ message = _return.strip() if isinstance(_return,str) else ""
        if not message:
            return
    $ renpy.block_rollback()
    $ ticket = weekend_chat.create()
    $ renpy.invoke_in_thread(weekend_chat.run,ticket,config.basedir,person,DATE_NAMES[person],conversation_context(person,stop),list(persona_history.get(person,[])),message)
    call screen chat_wait(ticket)
    if _return == "ready" and weekend_chat.jobs.get(ticket):
        $ spoken, reply, problem = weekend_chat.jobs[ticket]
        if problem:
            "[problem]"
        elif reply:
            $ persona_history[person] = (persona_history.get(person,[]) + [(spoken,reply)])[-4:]
            $ renpy.block_rollback()
            call date_line(person,reply.replace("{","{{"))
    $ weekend_chat.finish(ticket)
    return

screen chat_entry(person):
    modal True
    default draft = ""
    frame:
        pos (0,400)
        xysize (1280,320)
        background Solid("#170d20fa")
        padding (40,18)
        vbox:
            spacing 12
            text ("Message for " + DATE_NAMES[person] + "    •    Send to OpenRouter") color "#ffe08a" size 25
            fixed:
                xysize (1180,140)
                input value ScreenVariableInputValue("draft") length 360 size 21 color "#fff2dd" xmaximum 1170
            hbox:
                spacing 20
                textbutton "Send" style "check_button" xsize 280 action Return(draft) sensitive bool(draft.strip())
                textbutton "Cancel" style "check_button" xsize 280 action Return(False)
    key "K_RETURN" action Return(draft)
    key "game_menu" action Return(False)
