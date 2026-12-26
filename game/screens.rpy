## Dialogue box, title, save/load and confirm screens.
## Preferences still uses Ren'Py's built-in fallback.

style button_text:
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color

screen say(who, what):
    zorder 10  # above the lounge backdrop

    window:
        id "window"
        yalign gui.textbox_yalign
        xfill True
        ysize gui.textbox_height
        padding (0, 0)
        background Solid("#140b10")  # opaque: it covers the inventory bar

        if who is not None:
            text who id "who":
                pos (gui.name_xpos, gui.name_ypos)
                size gui.name_text_size
                bold True

        text what id "what":
            pos (gui.dialogue_xpos, gui.dialogue_ypos)
            xsize gui.dialogue_width
            size gui.text_size
            color gui.text_color

    # After the window, so its buttons get a click before the typing text does
    if hud_showing():
        use hud_topbar

    if current_room == "date" and who in DATE_NAMES:
        add date_portrait(person if getattr(renpy.store,"person",None) in range(4,8) else DATE_NAMES.index(who)) xpos 15 yalign 1.0
    else:
        add SideImage() xalign 0.0 yalign 1.0

## --- Shared menu look ---
style plaque_button:
    background "ui panel"
    hover_background "ui panel hover"
    padding (24, 12)

style plaque_button_text:
    size 22
    idle_color gui.text_color
    hover_color "#ffffff"
    align (0.5, 0.5)

screen main_menu():
    tag menu

    add "bg title"
    if not persistent.larry_left:
        add "larry big" pos (687, 384)
    text "FRIDAY NIGHT   •   A POINT-AND-CLICK ADVENTURE" pos (66, 347) size 18 color gui.idle_color

    vbox:
        style_prefix "plaque"
        pos (66, 378)
        spacing 5
        textbutton "Start Game" action Start() xsize 330
        textbutton "Date Night" action Start("date_night") xsize 330
        textbutton "Short Game" action Start("short_game") xsize 330
        textbutton "Load Game" action ShowMenu("load") xsize 330
        textbutton "Preferences" action ShowMenu("preferences") xsize 330
        textbutton "Quit" action Quit(confirm=False) xsize 330

screen save():
    tag menu
    use file_slots("Save Game")

screen load():
    tag menu
    use file_slots("Load Game")

screen file_slots(title):
    $ page = FileCurrentPage()

    add "bg lounge"
    add Solid("#0c0810d8")
    text title xalign 0.5 ypos 24 size 36 color gui.hover_color bold True

    grid 3 2:
        style_prefix "plaque"
        xalign 0.5
        ypos 90
        spacing 18

        for slot in range(1, 7):
            button:
                xysize (380, 228)
                action FileAction(slot)

                vbox:
                    align (0.5, 0.5)
                    spacing 10
                    add FileScreenshot(slot) xalign 0.5
                    text FileTime(slot, format="%b %d, %I:%M %p", empty="Slot %d: empty" % slot):
                        size 20
                        color gui.text_color
                        xalign 0.5

                key "save_delete" action FileDelete(slot)

    hbox:
        style_prefix "plaque"
        xalign 0.5
        ypos 600
        spacing 12

        textbutton "Return" action Return()
        textbutton "<" action FilePagePrevious() alt "Previous page"
        text {"auto": "Autosaves", "quick": "Quick saves"}.get(page, "Page " + page):
            size 22
            color gui.text_color
            min_width 140
            textalign 0.5
            yalign 0.5
        textbutton ">" action FilePageNext() alt "Next page"
        if not main_menu:
            if title == "Save Game":
                textbutton "Load Game" action ShowMenu("load")
            else:
                textbutton "Save Game" action ShowMenu("save")
        textbutton "Preferences" action ShowMenu("preferences")
        if not main_menu:
            textbutton "Main Menu" action MainMenu()

## "Overwrite this save?", "Quit?" and similar questions
screen confirm(message, yes_action, no_action):
    modal True
    zorder 200

    add Solid("#0c0810b0")

    frame:
        style_prefix "plaque"
        align (0.5, 0.5)
        xsize 640
        padding (40, 36)
        background "ui panel"

        vbox:
            xalign 0.5
            spacing 30
            text message size 24 color gui.text_color xalign 0.5 textalign 0.5
            hbox:
                xalign 0.5
                spacing 24
                textbutton "Yes" action yes_action xsize 160
                textbutton "No" action no_action xsize 160

    key "game_menu" action no_action
