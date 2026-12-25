## Automated playtest of the spec's smoke checklists (spec.md, sections 9.1, 9.2 and 10.5).
## Run it with the test command in README.md. Never runs in normal play.

testsuite global:
    setup:
        $ _test.timeout = 5.0
        run Start()
        pause until screen "say"
    before testcase:
        run Jump("start")
        pause until screen "say"
        advance until not screen "say"
        assert eval (suave == 10 and inventory == [] and not any(flags.values()))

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
        click "in the spotlight"
        pause until screen "say"
        for line in ["85 Suave. 5 moves.", "Not one fail gag", "Velvet Legend. They put it on a card"]:
            advance until text line
        advance until not screen "say"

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
            (None, "Vesper", "I do mind"), (None, "Vesper", "By the toothpicks"), (None, "Vesper", "You go ahead"),
            (None, "Sal, the", "You look good"), (None, "Sal, the", "She has to say it first"),
            (None, "Booth cushion", "warm and metallic"), ("Use Brass Token", "Sal, the", "Not yet"),
            (None, "Bar dish", "eleven questionable"), ("Use Pocket Mint", "Vesper", "I vouch for him"),
            (None, "Vesper", "You've got what you need"), (None, "Sal, the", "Take your time"),
            ("Use Brass Token", "Sal, the", "One band per customer"), (None, "Sal, the", "wipe down this end")]:
            if eval item:
                click text item
            click text target
            pause until screen "say"
            advance until text line
            advance until not screen "say"
        assert eval (inventory == ["vip_wristband"])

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
