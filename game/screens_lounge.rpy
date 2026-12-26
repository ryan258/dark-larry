## Clickable Lounge Room, HUD Overlay, and Inventory Bar

## interactive=False is the same room as a backdrop, so it stays visible during dialogue.
screen lounge(interactive=True):
    tag room

    add "bg lounge"

    if interactive:
        use room_shortcuts

    # --- Hotspot 1: Sal (Bartender) ---
    imagebutton:
        xpos 339
        ypos 165
        idle "hotspot sal"
        hover Transform("hotspot sal", matrixcolor=BrightnessMatrix(0.14))
        action (Return(("interact", "sal")) if interactive else None)
        alt "Sal, the bartender"

    # --- Hotspot 2: Bar Dish (Pocket Mint pickup) ---
    $ bar_dish_image = "prop bar_dish empty" if flags["picked_mint"] else "prop bar_dish"
    imagebutton:
        xpos 624
        ypos 240
        idle bar_dish_image
        hover Transform(bar_dish_image, matrixcolor=BrightnessMatrix(0.18))
        action (Return(("interact", "bar_dish")) if interactive else None)
        alt "Bar dish"

    # --- Hotspot 3: Vesper (Mysterious Patron) ---
    imagebutton:
        xpos 105
        ypos 345
        idle "hotspot vesper"
        hover Transform("hotspot vesper", matrixcolor=BrightnessMatrix(0.14))
        action (Return(("interact", "vesper")) if interactive else None)
        alt "Vesper, in the corner booth"

    # --- Hotspot 4: Booth Cushion (Brass Token pickup) ---
    $ booth_cushion_image = "prop booth_cushion empty" if flags["picked_token"] else "prop booth_cushion"
    imagebutton:
        xpos 396
        ypos 435
        idle booth_cushion_image
        hover Transform(booth_cushion_image, matrixcolor=BrightnessMatrix(0.18))
        action (Return(("interact", "booth_cushion")) if interactive else None)
        alt "Booth cushion"

    # --- Hotspot 5: VIP Velvet Rope (Puzzle Gate / Exit) ---
    imagebutton:
        xpos 978
        ypos 141
        idle "prop vip_rope"
        hover Transform("prop vip_rope", matrixcolor=BrightnessMatrix(0.16))
        action (Return(("interact", "vip_rope")) if interactive else None)
        alt "VIP velvet rope"

    use hero
    use room_hud(interactive)

## --- Shared by the lounge and the VIP room ---
screen room_shortcuts():
    key "n" action Return("notes")
    # Keyboard & mouse shortcuts
    key "K_ESCAPE" action Function(clear_selection)
    key "mouseup_3" action Function(clear_selection)
    key "K_1" action Function(select_inventory_slot, 0)
    key "K_2" action Function(select_inventory_slot, 1)
    key "K_3" action Function(select_inventory_slot, 2)

    # Click-empty-space cancels selection
    button:
        xpos 0
        ypos 64
        xsize 1280
        ysize 516
        background None
        action Function(clear_selection)
        alt "Cancel selected item"
    if selected_item is None:
        use walk_controls
    else:
        key "m" action Function(toggle_gait)

## --- Top HUD Bar ---
## During dialogue the say screen draws this instead (screens.rpy), above its text.
## Otherwise a click on Save or Hint while a line is typing only finishes the line.
screen hud_topbar():
    # Here, not in room_shortcuts, so H is the hint during dialogue too (Ren'Py's own H hides the interface)
    key "h" action ToggleVariable("show_hint")

    frame:
        xpos 0
        ypos 0
        xsize 1280
        ysize 64
        background Solid("#140b10ee")
        padding (18, 12)

        hbox:
            yalign 0.5
            spacing 18

            text "SUAVE: [suave] / 100 · [get_suave_rank()]" size 20 color "#ffe08a" bold True yalign 0.5 xsize 440

            # "[[" is a literal bracket; a single one is a Ren'Py variable lookup.
            textbutton ("Hint [[H]: ON" if show_hint else "Hint [[H]"):
                xsize 115
                action ToggleVariable("show_hint")
                text_size 18
                text_color "#d9c9d2"
                text_hover_color "#ffe08a"
                yalign 0.5

            text (status_message if status_message else ""):
                size 18
                color "#f5f1e6"
                yalign 0.5
                xsize 460

        hbox:
            xalign 1.0
            yalign 0.5
            spacing 12
            textbutton "Save" action ShowMenu("save") text_size 18 text_hover_color "#ffe08a"
            textbutton "Load" action ShowMenu("load") text_size 18 text_hover_color "#ffe08a"
            textbutton "Quit" action Quit(confirm=True) text_size 18 text_hover_color "#ff8a8a"

screen room_hud(interactive):
    if interactive:
        use hud_topbar

    # Optional subtle hint banner beneath HUD
    if show_hint:
        frame:
            xpos 18
            ypos 70
            background Solid("#2b1622ee")
            padding (14, 8)
            text ("Hint: " + get_hint()) size 18 color "#ffe08a"

    # --- Bottom Inventory Bar ---
    frame:
        xpos 0
        ypos 580
        xsize 1280
        ysize 140
        background Solid("#140b10f2")
        padding (24, 16)

        hbox:
            yalign 0.5
            spacing 24

            vbox:
                yalign 0.5
                xsize 220
                if interactive:
                    textbutton "Napkin [[N]" action Return("notes") text_size 22 text_bold True text_idle_color "#ffe08a" text_hover_color "#ffffff" background Solid("#502339") xsize 212 ysize 46
                else:
                    text "INVENTORY" size 20 color "#e0b354" bold True
                if selected_item:
                    text ("Using: " + item_name(selected_item)) size 16 color "#a8e6cf"
                    text "Click target or Esc" size 14 color "#b8a8b2"
                else:
                    text "Inventory • 1–3 select" size 15 color "#b8a8b2"
                    text "Esc/Right-click cancel" size 14 color "#8f7e88"

            for idx in range(3):
                $ slot_item = inventory[idx] if idx < len(inventory) else None
                $ is_selected = (slot_item is not None and slot_item == selected_item)

                button:
                    xsize 290
                    ysize 104
                    background (Solid("#365947") if is_selected else Solid("#26151f"))
                    hover_background (Solid("#426e58") if is_selected else Solid("#3a2030"))
                    padding (8, 4)
                    action (Function(select_inventory_slot, idx) if (slot_item and interactive) else None)
                    alt (("Selected: " if is_selected else "Use ") + item_name(slot_item) if slot_item else "Empty slot")

                    hbox:
                        spacing 14
                        yalign 0.5
                        if slot_item:
                            add ITEM_ICONS[slot_item] yalign 0.5
                            vbox:
                                yalign 0.5
                                text ("%d. %s" % (idx + 1, item_name(slot_item))) size 18 color "#f5f1e6"
                                text ("SELECTED" if is_selected else "Click to use") size 14 color ("#a8e6cf" if is_selected else "#b8a8b2")
                        else:
                            frame:
                                xsize 96
                                ysize 96
                                background Solid("#1b0f16")
                                text ("%d" % (idx + 1)) size 22 color "#594550" xalign 0.5 yalign 0.5
                            text "Empty Slot" size 18 color "#6e5864" yalign 0.5

screen bar_notes():
    modal True
    key "game_menu" action Return()
    key "n" action Return()
    add Solid("#090611cb") xysize (1280, 720)
    frame:
        align (0.5, 0.5)
        xysize (1120, 606)
        background Solid("#edcf92")
        padding (3, 3)
        frame:
            background Solid("#20101d")
            padding (38, 28)
            vbox:
                spacing 15
                hbox:
                    text "THE VELVET LOUNGE" bold True size 32 color "#ffe08a" xsize 730
                    text "FRIDAY   /   CHECK  006" size 21 color "#f8b0d8" yalign 0.5
                add Solid("#744461") xysize (1038, 2)
                hbox:
                    spacing 36
                    vbox:
                        xsize 440
                        spacing 8
                        text ("Use " + item_name(selected_item) + " on…" if selected_item else "Around the room") size 23 color "#a8e6cf" bold True
                        for i, pair in enumerate(room_actions()):
                            $ dest, caption = pair
                            $ done = current_room == "vip" and dest in vip_clicks
                            $ go = Return(("interact", dest))
                            key ("asdfg"[i]) action go
                            textbutton ("%s    %s%s" % ("ASDFG"[i], caption, "   •" if done else "")) style "check_button" action go
                    vbox:
                        xsize 562
                        spacing 8
                        text "On the side   /   optional" size 23 color "#f8b0d8" bold True
                        text napkin_notes() size 21 color "#fff3d9" ysize 105
                        for j, entry in enumerate(napkin_topics()):
                            $ topic, title = entry
                            $ ask = Return(("story", topic))
                            key ("K_%d" % (j + 1)) action ask
                            textbutton ("%d    %s%s" % (j + 1, title, "   •" if napkin.get(topic) else "")) style "check_button" action ask
            hbox:
                yalign 1.0
                text "•  Already visited     /     Side stories keep your item selected." size 19 color "#d9c9d2" xsize 740 yalign 0.5
                textbutton "Back to room   [[N]" style "check_button" xsize 292 action Return()

style check_button:
    background Solid("#45243b")
    hover_background Solid("#753653")
    padding (18, 8)
    xfill True
    ysize 56

style check_button_text:
    size 21
    idle_color "#fff3d9"
    hover_color "#ffe08a"
    yalign 0.5
