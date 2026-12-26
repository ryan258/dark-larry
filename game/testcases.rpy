## Automated playtest of the spec's smoke checklists (spec.md, sections 9.1, 9.2 and 10.5).
## Run it with the test command in README.md. Never runs in normal play.

testsuite global:
    setup:
        $ _test.timeout = 5.0
        run Start()
        pause until screen "say"
    before testcase:
        # A scoreless ending returns to the title. Jump alone would leave us
        # in the menu context with saves disabled for every subsequent case.
        if eval main_menu:
            run Start("short_game")
        else:
            run Jump("short_game")
        pause until screen "say"
        advance until not screen "say"
        assert eval (suave == 10 and inventory == [] and not any(flags.values()) and not introductions and not rendezvous)

        # Use the player-facing instant mode for dialogue-only regression cases.
        type "m"
        pause until eval instant_steps

    testcase walk_to_click:
        type "m"
        pause until eval (not instant_steps)
        click "Booth cushion"
        pause until screen "crossing"
        assert eval (walking and not inventory and turns_taken == 0)
        keysym "K_ESCAPE"
        pause until eval (not walking)
        assert eval (not inventory and turns_taken == 0 and shoes == (843,513))
        click pos (969,516)
        pause until screen "crossing"
        pause until eval (not walking)
        assert eval (shoes == (969,516) and turns_taken == 0)
        click "Bar dish"
        pause until screen "crossing"
        pause until screen "say"
        assert eval (inventory == ["pocket_mint"] and shoes == (783,465))
        advance until not screen "say"
        keysym "K_1"
        click "Vesper"
        pause until screen "crossing"
        assert eval (not flags["vesper_approved"] and selected_item == "pocket_mint")
        keysym "K_SPACE"
        pause until screen "say"
        assert eval (flags["vesper_approved"] and shoes == (342,573))
        advance until not screen "say"
        screenshot "lounge-walk" max_pixel_difference 0.03

    testcase walk_to_actor:
        type "m"
        $ full_game = True
        run Jump("lounge_win")
        advance until screen "house"
        click pos (405,300)
        pause until screen "crossing"
        pause until screen "say"
        assert eval (shoes == (549,495) and facing == -1)
        advance until not screen "say"
        type "d"
        pause until eval (location == 2)
        click "Speak with Vesper"
        pause until screen "crossing"
        pause until screen "say"
        assert eval (shoes == (552,495))
        advance until not screen "say"
        screenshot "stage-guests" max_pixel_difference 0.03

    testcase night_one_leads_into_night_two:
        for item, target in [(None, "Bar dish"), (None, "Booth cushion"), ("Use Pocket Mint", "Vesper"), ("Use Brass Token", "Sal, the"), ("Use VIP Wristband", "VIP velvet rope")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until not screen "say"
            assert eval (night == 1 and not renpy.get_screen("vip_room") and not renpy.get_screen("curtain_view")) # nothing from night two yet
        assert screen "lounge_win_card"
        assert eval (suave == 85 and turns_taken == 5 and total_fails() == 0)
        click pos (640, 100) # too soon: the score has to stay up
        assert screen "lounge_win_card"
        pause 1.3
        click pos (640, 100)
        pause until screen "say"
        advance until not screen "say"
        assert eval (night == 2 and suave == 10 and inventory == [] and turns_taken == 0 and not any(flags.values()))
        assert eval (night_one == {"suave": 85, "rank": "Velvet Legend", "moves": 5, "fails": 0})
        for item, target in [(None, "Bar dish"), (None, "Booth cushion"), ("Use Pocket Mint", "Vesper"), ("Use Brass Token", "Sal, the"), ("Use VIP Wristband", "VIP velvet rope")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until not screen "say"
        advance until eval (renpy.get_screen("vip_room") and not renpy.get_screen("say")) # past the fade
        type "m"
        click "in the spotlight"
        pause until screen "crossing"
        pause until screen "say"
        assert eval (shoes == (153,540) and vip_clicks["spotlight"] == 1)
        for line in ["85 Suave. 5 moves.", "Not one fail gag", "Velvet Legend. They put it on a card"]:
            advance until text line
        advance until not screen "say"

        screenshot "vip-walk" max_pixel_difference 0.03

    testcase pickups_only_once:
        for target in ["Bar dish", "Bar dish", "Booth cushion", "Booth cushion"]:
            click text target
            pause until screen "say"
            assert screen "lounge" # the room stays visible behind dialogue
            advance until not screen "say"
        assert eval (inventory == ["pocket_mint", "brass_token"] and suave == 20)

    testcase early_token_comes_back:
        click "Booth cushion"
        pause until screen "say"
        advance until not screen "say"
        click "Use Brass Token"
        click "Sal, the"
        pause until screen "say"
        advance until not screen "say"
        assert eval (inventory == ["brass_token"] and selected_item is None and suave == 13)

    testcase wrong_items_escalate_and_floor_at_zero:
        click "Bar dish"
        pause until screen "say"
        advance until not screen "say"
        for line in ["It has standards", "wrist looks terrific"] + ["Still not a thing"] * 7:
            click "Use Pocket Mint"
            click "VIP velvet rope"
            pause until screen "say"
            assert text line timeout 3.0
            advance until not screen "say"
        assert eval (suave == 0 and inventory == ["pocket_mint"])

    testcase characters_react_to_progress:
        for item, target in [(None, "Bar dish"), (None, "Booth cushion"), ("Use Pocket Mint", "Vesper")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until not screen "say"
        click "Sal, the"
        advance until "Vesper already vouched for you"
        advance until not screen "say"
        click "Use Brass Token"
        click "Sal, the"
        pause until screen "say"
        advance until not screen "say"
        click "Vesper"
        pause until "the rope's that way" timeout 3.0
        advance until not screen "say"

    testcase hotkeys:
        click "Bar dish"
        pause until screen "say"
        advance until not screen "say"
        keysym "K_1"
        pause until eval (selected_item == "pocket_mint")
        keysym "K_ESCAPE"
        pause until eval (selected_item is None)
        keysym "K_1"
        pause until eval (selected_item == "pocket_mint")
        click pos (800, 450) button 3
        pause until eval (selected_item is None)
        type "h"
        pause until eval show_hint
        type "h"
        pause until eval (not show_hint)
        click "Booth cushion"
        pause until screen "say"
        advance until not screen "say"
        keysym "K_2"
        pause until eval (selected_item == "brass_token")
        keysym "K_2" # the same key again puts it back
        pause until eval (selected_item is None)

    testcase hud_buttons_work_while_a_line_is_typing:
        click "Bar dish"
        pause until screen "say"
        click "Save" # at once, mid-line
        pause until screen "save"
        click "Return"
        pause until not screen "save"
        assert screen "say"
        type "h" # the hint key works during dialogue too
        pause until eval show_hint
        assert screen "lounge"
        type "h"
        pause until eval (not show_hint)
        advance until not screen "say"

    testcase save_load_and_rollback:
        click "Bar dish"
        pause until screen "say"
        advance until not screen "say"
        run FileSave(9, confirm=False, page=99)
        click "Booth cushion"
        pause until screen "say"
        advance until not screen "say"
        assert eval (len(inventory) == 2)
        run FileLoad(9, confirm=False, page=99)
        pause until eval (inventory == ["pocket_mint"] and suave == 15)
        run Rollback()
        pause until screen "say"
        run Rollback() until eval (inventory == [] and suave == 10)
        $ renpy.unlink_save("99-9")

    ## Uses page 99 so it can never touch a real save.
    testcase save_and_load_screens:
        click "Bar dish"
        pause until screen "say"
        advance until not screen "say"
        run FilePage(99)
        click "Save"
        pause until screen "save"
        click "Slot 1: empty"
        pause until eval renpy.can_load("99-1")
        pause 0.5
        click pos (250, 200) # same slot again: must ask before overwriting
        pause until screen "confirm"
        click "No"
        pause until not screen "confirm"
        click "Load Game"
        pause until screen "load"
        click "Return"
        pause until not screen "load"
        click "Booth cushion"
        pause until screen "say"
        advance until not screen "say"
        click "Load"
        pause until screen "load"
        click pos (250, 200)
        pause until screen "confirm"
        click "Yes"
        pause until eval (inventory == ["pocket_mint"] and suave == 15)
        $ renpy.unlink_save("99-1")
        run FilePage(1)

    testcase title_screen:
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        click "Load Game"
        pause until screen "load"
        click "Return"
        pause until screen "main_menu"
        click "Start Game"
        pause until screen "say"

    testcase night_two_lounge_lines:
        run Jump("night_two")
        pause until screen "say"
        advance until not screen "say"
        for item, target, line in [
            (None, "Vesper", "I do mind"), (None, "Vesper", "By the toothpicks"),
            (None, "Sal, the", "You look good"), (None, "Sal, the", "She has to say it first"),
            (None, "Booth cushion", "warm and metallic"), ("Use Brass Token", "Sal, the", "Not yet"),
            (None, "Bar dish", "eleven questionable"), ("Use Pocket Mint", "Vesper", "I vouch for him"),
            (None, "Vesper", "You've got what you need"),
            ("Use Brass Token", "Sal, the", "One band per customer"), (None, "Sal, the", "wipe down this end")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until text line
            advance until not screen "say"
        assert eval (inventory == ["vip_wristband"])

    ## Night two's shortcut: no mint, no token, and he carries both into the VIP room.
    testcase night_two_room_hurries_him:
        run Jump("night_two")
        pause until screen "say"
        advance until not screen "say"
        for item, target, line in [
            (None, "Vesper", "I do mind"), (None, "Vesper", "By the toothpicks"), (None, "Vesper", "I vouch for him"),
            (None, "Sal, the", "Forget the token"), (None, "Bar dish", "eleven questionable"),
            (None, "Booth cushion", "warm and metallic"), ("Use Pocket Mint", "Vesper", "like a receipt"),
            ("Use Brass Token", "Sal, the", "Keep it, champ")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until text line
            advance until not screen "say"
        assert eval (inventory == ["vip_wristband", "pocket_mint", "brass_token"] and suave == 50)
        click "Use VIP Wristband"
        click "VIP velvet rope"
        advance until eval (renpy.get_screen("vip_room") and not renpy.get_screen("say")) # past the fade
        click "Use Pocket Mint"
        click "in the spotlight"
        pause until screen "say"
        assert "He's got one" timeout 3.0
        advance until not screen "say"
        for target in ["in the spotlight", "with the tray", "in the corner", "Gap in the curtain"]:
            click text target
            pause until screen "say"
            advance until not screen "say"
        click "from the inside"
        advance until "It's empty"
        advance until not screen "say"
        assert eval (flags["house_duty"] and len(inventory) == 3)
        click "Gap in the curtain"
        pause until screen "say"
        advance until not screen "say"
        click "Use Pocket Mint"
        click "Bar dish"
        pause until screen "say"
        advance until not screen "say"
        click "Use Brass Token"
        click "Booth cushion"
        pause until screen "say"
        advance until screen "lounge_win_card"
        assert eval (suave == 90)

    testcase ending_spotlight_then_play_again:
        run Jump("night_two")
        pause until screen "say"
        advance until not screen "say"
        for item, target in [(None, "Bar dish"), (None, "Booth cushion"), ("Use Pocket Mint", "Vesper"), ("Use Brass Token", "Sal, the"), ("Use VIP Wristband", "VIP velvet rope")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until not screen "say"
        advance until eval (renpy.get_screen("vip_room") and not renpy.get_screen("say")) # past the fade
        for target in ["in the spotlight", "with the tray", "in the corner", "Gap in the curtain"]:
            click text target
            pause until screen "say"
            advance until not screen "say"
            assert eval (not flags["house_duty"])
        click "from the inside"
        pause until screen "say"
        advance until not screen "say"
        assert eval (flags["house_duty"] and inventory == ["vip_wristband", "pocket_mint", "brass_token"])
        click "Gap in the curtain"
        pause until screen "say"
        assert "Already?" timeout 3.0
        advance until not screen "say"
        click "Bar dish" # nothing selected: nothing is placed
        pause until screen "say"
        advance until not screen "say"
        assert eval (not flags["placed_mint"])
        for item, target in [("Use Brass Token", "Bar dish"), ("Use Pocket Mint", "Booth cushion"), ("Use Pocket Mint", "Bar dish")]:
            click text item
            click text target
            pause until screen "say"
            advance until not screen "say"
        assert eval (flags["placed_mint"] and not flags["placed_token"] and inventory == ["vip_wristband", "brass_token"])
        click "Use Brass Token"
        click "Booth cushion"
        pause until screen "say"
        advance until screen "lounge_win_card"
        assert eval (suave == 95 and total_fails() == 0)
        click "Play Again"
        pause until screen "say"
        advance until not screen "say"
        assert eval (night == 1 and night_one is None and vip_clicks == {} and suave == 10 and not any(flags.values()))

    testcase ending_coat_takes_back_what_was_placed:
        run Jump("night_two")
        pause until screen "say"
        advance until not screen "say"
        for item, target in [(None, "Bar dish"), (None, "Booth cushion"), ("Use Pocket Mint", "Vesper"), ("Use Brass Token", "Sal, the"), ("Use VIP Wristband", "VIP velvet rope")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until not screen "say"
        advance until eval (renpy.get_screen("vip_room") and not renpy.get_screen("say")) # past the fade
        for target in ["Gap in the curtain", "in the corner", "with the tray", "in the spotlight"]:
            click text target
            pause until screen "say"
            advance until not screen "say"
            assert eval (not flags["house_duty"])
        click "from the inside"
        pause until screen "say"
        advance until not screen "say"
        assert eval (flags["house_duty"] and inventory == ["vip_wristband", "pocket_mint", "brass_token"])
        click "Gap in the curtain"
        pause until screen "say"
        assert "Already?" timeout 3.0
        advance until not screen "say"
        click "Close the curtain"
        pause until screen "say"
        advance until not screen "say"
        assert screen "curtain_view" # the first click only warns
        click "Use Pocket Mint"
        click "Bar dish"
        pause until screen "say"
        advance until not screen "say"
        assert eval (not flags["curtain_warned"]) # placing something asks again
        click "Close the curtain"
        pause until screen "say"
        advance until not screen "say"
        click "Close it anyway"
        advance until "I take it back"
        for line in ["Huh. Just toothpicks", "Yes. I mind", "Fair enough", "It fits him", "goes home", "That was my coat"]:
            advance until text line
        advance until screen "main_menu"
        assert eval persistent.larry_left
        click "Start Game"
        pause until screen "say"
        assert eval (not persistent.larry_left and night == 1)

    testcase ending_coat_with_nothing_placed:
        run Jump("night_two")
        pause until screen "say"
        advance until not screen "say"
        for item, target in [(None, "Bar dish"), (None, "Booth cushion"), ("Use Pocket Mint", "Vesper"), ("Use Brass Token", "Sal, the"), ("Use VIP Wristband", "VIP velvet rope")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until not screen "say"
        advance until eval (renpy.get_screen("vip_room") and not renpy.get_screen("say")) # past the fade
        for target in ["in the spotlight", "with the tray", "in the corner", "Gap in the curtain"]:
            click text target
            pause until screen "say"
            advance until not screen "say"
            assert eval (not flags["house_duty"])
        click "from the inside"
        pause until screen "say"
        advance until not screen "say"
        assert eval (flags["house_duty"] and inventory == ["vip_wristband", "pocket_mint", "brass_token"])
        click "Gap in the curtain"
        pause until screen "say"
        assert "Already?" timeout 3.0
        advance until not screen "say"
        click "Close the curtain"
        pause until screen "say"
        advance until not screen "say"
        click "Close it anyway"
        pause until screen "say"
        assert "so dimly lit my" timeout 3.0
        for line in ["Huh. Just toothpicks", "Yes. I mind", "Fair enough", "It fits him", "goes home", "That was my coat"]:
            advance until text line
        advance until screen "main_menu"
        assert eval persistent.larry_left
        click "Start Game"
        pause until screen "say"
        assert eval (not persistent.larry_left and night == 1)

    testcase vip_room_repeats_hints_and_saving:
        run Jump("night_two")
        pause until screen "say"
        advance until not screen "say"
        for item, target in [(None, "Bar dish"), (None, "Booth cushion"), ("Use Pocket Mint", "Vesper"), ("Use Brass Token", "Sal, the"), ("Use VIP Wristband", "VIP velvet rope")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until not screen "say"
        advance until eval (renpy.get_screen("vip_room") and not renpy.get_screen("say")) # past the fade
        assert eval ("spotlight" in get_hint())
        for target, line in [("with the tray", "Tonight's the night"), ("with the tray", "Say it with me"), ("with the tray", "We toast anyway"),
            ("in the corner", "That's my coat"), ("in the corner", "says it's theirs"), ("in the corner", "still raining"),
            ("from the inside", "I check it twice"), ("from the inside", "so nobody trips")]:
            click text target
            pause until screen "say"
            advance until text line
            advance until not screen "say"
        click "Use VIP Wristband"
        click "in the spotlight"
        pause until screen "say"
        assert "We match" timeout 3.0
        advance until not screen "say"
        assert eval ("spotlight" not in vip_clicks and has_item("vip_wristband"))
        run FileSave(9, confirm=False, page=99)
        click "in the spotlight"
        pause until screen "say"
        advance until not screen "say"
        run FileLoad(9, confirm=False, page=99)
        pause until eval ("spotlight" not in vip_clicks)
        assert screen "vip_room"
        assert eval (vip_clicks == {"host": 3, "first": 3, "rope": 2} and night_one["suave"] == 10)
        $ renpy.unlink_save("99-9")

    ## Also covers the 3 key and saving while looking through the curtain.
    testcase ending_coat_with_only_the_token_placed:
        run Jump("night_two")
        pause until screen "say"
        advance until not screen "say"
        for item, target in [(None, "Bar dish"), (None, "Booth cushion"), ("Use Pocket Mint", "Vesper"), ("Use Brass Token", "Sal, the"), ("Use VIP Wristband", "VIP velvet rope")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until not screen "say"
        advance until eval (renpy.get_screen("vip_room") and not renpy.get_screen("say")) # past the fade
        for target in ["in the corner", "in the spotlight", "from the inside", "with the tray", "Gap in the curtain", "Gap in the curtain"]:
            click text target
            pause until screen "say"
            advance until not screen "say"
        assert eval (current_room == "curtain" and inventory == ["vip_wristband", "pocket_mint", "brass_token"])
        run FileSave(9, confirm=False, page=99)
        keysym "K_3"
        pause until eval (selected_item == "brass_token")
        click "Booth cushion"
        pause until screen "say"
        advance until not screen "say"
        assert eval (flags["placed_token"] and not flags["placed_mint"] and inventory == ["vip_wristband", "pocket_mint"])
        run FileLoad(9, confirm=False, page=99)
        pause until eval (not flags["placed_token"] and len(inventory) == 3)
        assert screen "curtain_view"
        assert eval (current_room == "curtain")
        $ renpy.unlink_save("99-9")
        keysym "K_3"
        pause until eval (selected_item == "brass_token")
        click "Booth cushion"
        pause until screen "say"
        advance until not screen "say"
        click "Close the curtain"
        pause until screen "say"
        advance until not screen "say"
        click "Close it anyway"
        advance until "I take it back"
        for line in ["Huh. Just toothpicks", "It fits him", "That was my coat"]:
            advance until text line
        advance until screen "main_menu"
        assert eval persistent.larry_left
        click "Start Game"
        pause until screen "say"
        assert eval (not persistent.larry_left and night == 1)

    testcase long_friday:
        run Jump("start")
        pause until screen "say"
        advance until not screen "say"
        type "m"
        pause until eval instant_steps
        for choice in ["1","1","2","3"]:
            type "n"
            pause until screen "bar_notes"
            type choice
            pause until screen "say"
            advance until not screen "say"
        assert eval (napkin["order"] == "box" and suave == 25)
        for friday in [1,2]:
            for item, target in [(None, "Bar dish"), (None, "Booth cushion"), ("Use Pocket Mint", "Vesper"), ("Use Brass Token", "Sal, the"), ("Use VIP Wristband", "VIP velvet rope")]:
                if eval item:
                    click text item
                click text target
                pause until screen "say"
                advance until not screen "say"
            if eval (friday == 1):
                advance until screen "house"
                screenshot "marquee-guests" max_pixel_difference 0.03
                click pos (183,310)
                advance until screen "shift_board"
                click "Ask the house"
                pause until screen "relief"
                click "Keep playing"
                pause until screen "shift_board"
                keysym "K_2"
                pause until eval (attempts == 1)
                run FileSave(8, confirm=False, page=99)
                click "Undo move"
                pause until eval (attempts == 0)
                run FileLoad(8, confirm=False, page=99)
                pause until eval (attempts == 1)
                assert eval (board == [1,0,1,1,0] and len(job_history) == 1)
                $ renpy.unlink_save("99-8")
                click "Reset board"
                pause until eval (attempts == 0)
                for path, solution in [("","153"),("s2","122331231223"),("d2","1435")]:
                    if eval path:
                        advance until eval (renpy.get_screen("house") and not renpy.get_screen("say"))
                        type path
                    advance until screen "shift_board"
                    type solution
                    pause until screen "say"
                advance until "Finish shift"
                type "e"
                advance until screen "lounge_win_card"
                assert eval (len(shift_log) == 3 and suave == 100)
                pause 1.3
                click pos (640,100)
                advance until eval (night == 2 and renpy.get_screen("lounge") and not renpy.get_screen("say"))
                assert eval (first_order == "box")
            else:
                advance until eval (renpy.get_screen("vip_room") and not renpy.get_screen("say"))
                for guest in ["in the spotlight","with the tray","in the corner","Gap in the curtain","from the inside"]:
                    click text guest
                    pause until screen "say"
                    advance until not screen "say"
                for path, solution in [("f2","24531243"),("g2","1215342512"),("j3","1568")]:
                    advance until eval (renpy.get_screen("house") and not renpy.get_screen("say"))
                    type path
                    advance until screen "shift_board"
                    type solution
                    pause until screen "say"
                advance until "Finish shift"
                click "Finish shift"
                advance until eval (flags["house_duty"] and not renpy.get_screen("say"))
                assert eval (len(shift_log) == 6 and not any(row[2] for row in shift_log))

                click "Gap in the curtain"
                pause until screen "say"
                advance until not screen "say"
                click "Use Pocket Mint"
                click "Bar dish"
                pause until screen "say"
                advance until not screen "say"
                click "Use Brass Token"
                click "Booth cushion"
                advance until eval (act == 3 and renpy.get_screen("house") and not renpy.get_screen("say"))
                assert eval (curtain_choice == "spot")
                screenshot "last-bus-walk" max_pixel_difference 0.03
                for path in ["j1","f2","d3","j1","g1","j2","s3","a1"]:
                    type path
                    pause until screen "say"
                    advance until eval (renpy.get_screen("house") and renpy.get_screen("house").scope.get("interactive", True) and not renpy.get_screen("say"))
                assert eval (discoveries["signal"] and discoveries["address"] and discoveries["fare"])
                type "3"
                pause until screen "bus_choice"
                type "3"
                advance until screen "lounge_win_card"
                assert eval (passenger == "both")
                click "Play Again"
                pause until screen "say"
                assert eval (full_game and not shift_log and not napkin and first_order is None)


    testcase found_objects_and_last_bus:
        $ full_game = True
        run Jump("lounge_win")
        advance until screen "house"
        type "m"
        click pos (888,288)
        pause until screen "crossing"
        pause until screen "say"
        assert eval (shoes == (744,495) and not introductions)
        advance until screen "come_on"
        screenshot "ruby-opener" max_pixel_difference 0.03
        click "What happened to your car"
        advance until "Stunt double"
        advance until not screen "say"
        type "m"
        for path, reply in [("sc","1"),("dc","2")]:
            type path
            advance until screen "come_on"
            type reply
            pause until screen "say"
            advance until not screen "say"
        assert eval (introductions == {0:2,1:1,2:2})
        type "c"
        advance until "parking meter"
        advance until not screen "say"
        for path in ["a2","s3","d1"]:
            type path
            pause until screen "say"
            advance until not screen "say"
        for path in ["d2","a1","s2"]:
            type path
            advance until screen "found_solution"
            type "1"
            pause until screen "say"
            advance until not screen "say"
        assert eval (shift_log == [(2,0,False),(0,0,False),(1,0,False)])
        type "e"
        pause until screen "lounge_win_card"
        run Jump("night_two")
        pause until screen "say"
        advance until not screen "say"
        for guest in ["Vesper","Vesper","Vesper","Sal, the"]:
            click text guest
            pause until screen "say"
            advance until not screen "say"
        click "Use VIP Wristband"
        click "VIP velvet rope"
        advance until eval (renpy.get_screen("vip_room") and not renpy.get_screen("say"))
        for guest in ["in the spotlight","with the tray","in the corner","Gap in the curtain","from the inside"]:
            click text guest
            pause until screen "say"
            advance until not screen "say"
        advance until screen "house"
        for path, memory, reply, payoff in [
            ("fc","third first impression","1","lipstick print"),
            ("gc","They towed him","2","Chin in"),
            ("jc","man I go to bed with","2","Interrupt me")]:
            type path
            advance until text memory
            advance until screen "come_on"
            type reply
            advance until text payoff
            advance until not screen "say"
        assert eval (rendezvous == {0:2,1:2,2:1})
        for path in ["g1","f3","j1"]:
            type path
            pause until screen "say"
            advance until not screen "say"
        for path in ["f2","g2","j3"]:
            type path
            advance until screen "found_solution"
            type "1"
            pause until screen "say"
            advance until not screen "say"
        type "e"
        advance until eval (flags["house_duty"] and not renpy.get_screen("say"))
        for target in ["Gap in the curtain","Close the curtain","Close it anyway"]:
            click text target
            pause until screen "say"
            advance until not screen "say"
        advance until eval (act == 3 and renpy.get_screen("house") and not renpy.get_screen("say"))
        assert eval (curtain_choice == "coat")
        for path in ["f2","d3","j1","g1","j2","s3"]:
            type path
            pause until screen "say"
            advance until eval (renpy.get_screen("house") and renpy.get_screen("house").scope.get("interactive", True) and not renpy.get_screen("say"))
        run FileSave(7, confirm=False, page=99)
        type "a3"
        pause until screen "bus_choice"
        type "4"
        pause until screen "house"
        run FileLoad(7, confirm=False, page=99)
        pause until eval (location == 1 and discoveries.get("fare"))
        $ renpy.unlink_save("99-7")
        type "a3"
        pause until screen "bus_choice"
        type "1"
        advance until "I didn't know that was a bakery"
        advance until screen "main_menu"
        assert eval persistent.larry_left

    testcase take_the_bus:
        $ full_game = True
        $ curtain_choice = "spot"
        run Jump("last_bus")
        advance until screen "house"
        type "h"
        pause until eval show_hint
        assert eval ("lining" in get_hint())
        type "t"
        advance until "Check the seams"
        advance until not screen "say"
        for path in ["s3","g1","d3","j1","f2","j2"]:
            type path
            pause until screen "say"
            advance until eval (renpy.get_screen("house") and renpy.get_screen("house").scope.get("interactive", True) and not renpy.get_screen("say"))
        type "a3"
        pause until screen "bus_choice"
        type "2"
        advance until "It's Friday's."
        advance until screen "lounge_win_card"
        assert eval (passenger == "self" and persistent.larry_left)

    testcase polite_exit:
        $ full_game = True
        run Jump("lounge_win")
        advance until screen "house"
        type "sc"
        advance until screen "come_on"
        keysym "K_ESCAPE"
        advance until "reaching for the dial"
        advance until not screen "say"
        assert eval (introductions == {1:3} and inventory == [] and suave == 10)
        run Jump("start")
        pause until screen "say"
        assert eval (not introductions and not rendezvous)

    testcase campaign_date_book:
        $ full_game = True
        run Jump("lounge_win")
        advance until screen "house"
        type "c"
        advance until screen "come_on"
        type "2"
        advance until text "Date book"
        $ before_date = (tuple(inventory),suave,shoes,facing,location,turns_taken)
        type "b"
        pause until screen "little_black_book"
        assert eval (can_invite(0,False) and not can_invite(1,False) and can_invite(3,False))
        type "1"
        advance until eval (renpy.get_screen("date_scene") and renpy.get_screen("date_scene").scope.get("interactive", True) and not renpy.get_screen("say"))
        type "2"
        advance until screen "date_choice"
        type "1"
        advance until eval (renpy.get_screen("date_scene") and renpy.get_screen("date_scene").scope.get("interactive", True) and not renpy.get_screen("say"))
        type "b"
        pause until screen "little_black_book"
        assert eval (date_answers == {0:{1:0}})
        run FileSave(6, confirm=False, page=99)
        type "1"
        advance until eval (renpy.get_screen("date_scene") and renpy.get_screen("date_scene").scope.get("interactive", True) and not renpy.get_screen("say"))
        type "1"
        advance until screen "date_choice"
        type "2"
        advance until eval (renpy.get_screen("date_scene") and renpy.get_screen("date_scene").scope.get("interactive", True) and not renpy.get_screen("say"))
        assert eval (len(date_answers[0]) == 2)
        run FileLoad(6, confirm=False, page=99)
        pause until screen "little_black_book"
        $ renpy.unlink_save("99-6")
        assert eval (date_answers == {0:{1:0}})
        click "Back to Friday"
        pause until screen "house"
        assert eval (current_room == "tour" and before_date == (tuple(inventory),suave,shoes,facing,location,turns_taken))
        run Jump("night_two")
        pause until screen "say"
        assert eval (date_answers == {0:{1:0}})

    testcase all_date_outcomes:
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        screenshot "date-title" max_pixel_difference 0.03
        click "Date Night"
        pause until screen "little_black_book"
        screenshot "date-book-weekends" max_pixel_difference 0.03
        assert eval (not second_memories)
        type "5"
        assert screen "little_black_book"
        for person_id, paths in [(0,["2121","1332","3213"]),(1,["2312","3133","1221"]),(2,["1212","3323","2131"]),(3,["1312","2233","3121"]),(4,["2132","3213","1321"]),(5,["3123","1231","2312"]),(6,["1321","2132","3213"]),(7,["2312","3123","1231"])]:
            if eval (person_id >= 4):
                assert eval (person_id in second_memories and second_memories[person_id] != date_answers[person_id-4])
            for expected, answers in [(2,paths[0]),(1,paths[1]),(0,paths[2])]:
                type str(person_id+1)
                advance until eval (renpy.get_screen("date_scene") and renpy.get_screen("date_scene").scope.get("interactive", True) and not renpy.get_screen("say"))
                if eval (person_id == 4 and expected == 2):
                    type "y"
                    pause until screen "chat_options"
                    click "Back to date"
                    pause until screen "date_scene"
                    type "1"
                    advance until screen "date_choice"
                    type "2"
                    advance until eval (renpy.get_screen("date_scene") and renpy.get_screen("date_scene").scope.get("interactive", True) and not renpy.get_screen("say"))
                    type "b"
                    pause until screen "little_black_book"
                    type "5"
                    pause until screen "date_scene"
                    assert eval (date_answers[4] == {0:1})
                if eval (person_id == 0 and expected == 2):
                    screenshot "date-drive-chat" max_pixel_difference 0.03
                    click pos (1030,364)
                    pause until screen "crossing"
                    pause until screen "say"
                    advance until screen "date_choice"
                    assert screen "date_activity"
                    keysym "K_ESCAPE"
                    pause until eval (renpy.get_screen("date_scene") and renpy.get_screen("date_scene").scope.get("interactive", True))
                    assert eval (date_answers[0] == {} and shoes == (924,501))
                    type "m"
                for idx in ([1,2,3] if person_id == 4 and expected == 2 else [0,1,2,3]):
                    if eval (person_id == 3 and expected == 2 and idx == 2):
                        screenshot "date-roof-chat" max_pixel_difference 0.03
                    type str(idx%2+1)
                    advance until screen "date_choice"
                    assert screen "date_activity"
                    type answers[idx]
                    pause until screen "say"
                    assert eval (renpy.get_screen("date_activity").scope["answer"] == int(answers[idx])-1 and renpy.get_screen("date_activity").scope["step"] == idx)
                    if eval (idx < 3):
                        advance until eval (renpy.get_screen("date_scene") and renpy.get_screen("date_scene").scope.get("interactive", True) and not renpy.get_screen("say"))
                if eval (expected == 2):
                    advance until screen "duet"
                    assert eval (phrase == 0 and person == person_id)
                    if eval (person_id == 0):
                        pause 1.6
                        screenshot "ruby-hands" max_pixel_difference 0.06
                    keysym "K_SPACE"
                    pause until eval (renpy.get_screen("duet") and phrase == 1)
                    if eval (person_id == 1):
                        pause 1.7
                        screenshot "gloria-dance" max_pixel_difference 0.06
                    keysym "K_SPACE"
                    advance until eval (renpy.get_screen("duet") and phrase == 2)
                    if eval (person_id == 3):
                        pause 1.7
                        screenshot "vesper-kiss" max_pixel_difference 0.06
                else:
                    advance until eval (renpy.get_screen("duet") or renpy.get_screen("date_card"))
                    assert not screen "duet"
                advance until screen "date_card"
                if eval (expected == 2 and person_id == 2):
                    type "r"
                    for part in [0,1,2]:
                        pause until eval (renpy.get_screen("duet") and phrase == part)
                        keysym "K_SPACE"
                    pause until screen "date_card"
                if eval (expected == 2):
                    type "p"
                    for clip_idx in [0,1,2,3]:
                        pause until eval (renpy.get_screen("date_clip") and renpy.get_screen("date_clip").scope["step"] == clip_idx)
                        keysym "K_SPACE"
                    pause until screen "date_card"
                assert eval (date_endings[person_id] == expected)
                click "Back to date book"
                pause until screen "little_black_book"
        click "Back to title"
        pause until screen "main_menu"
        click "Start Game"
        pause until screen "say"
        assert eval (not date_answers and not date_endings and not second_memories and not persona_history)

    testcase persona_text_offline:
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        click "Date Night"
        pause until screen "little_black_book"
        type "1"
        advance until eval (renpy.get_screen("date_scene") and renpy.get_screen("date_scene").scope.get("interactive", True) and not renpy.get_screen("say"))
        $ renpy.store.weekend_chat = OfflineConversation()
        type "y"
        pause until screen "chat_options"
        click "Type a message"
        pause until screen "chat_entry"
        type "hello"
        click "Send"
        pause until screen "say"
        assert eval (persona_history[0] == [("hello","Nice wheels.")])
        advance until screen "date_scene"
        type "y"
        pause until screen "chat_options"
        click "Clear chat"
        pause until screen "date_scene"
        assert eval (not persona_history and date_answers[0] == {})
        $ renpy.store.weekend_chat = __import__("weekend_chat")

init python:
    class OfflineConversation:
        def configured(self, root):
            return True
        def create(self):
            self.jobs = {"test":None}
            return "test"
        def run(self, key, root, person, name, context, history, line):
            self.jobs[key] = (line, "Nice wheels.", "")
        def finish(self, key):
            self.jobs.clear()
