## All game state and helper functions

## --- Core State ---
default current_room = "lounge"
default suave = 10
default inventory = []
default selected_item = None
default status_message = "Click around the lounge. Find a way past the velvet rope."
default show_hint = False
default turns_taken = 0
default fail_counts = {}
default flags = {
    "picked_mint": False,
    "picked_token": False,
    "talked_sal_intro": False,
    "talked_vesper_intro": False,
    "vesper_approved": False,
    "got_wristband": False,
    "door_unlocked": False,
    "house_duty": False,
    "placed_mint": False,
    "placed_token": False,
    "curtain_warned": False,
}

## --- Night Two (spec section 10) ---
default night = 1
default night_one = None        # the night-one win, recited back by the Larry in the spotlight
default vip_clicks = {}
default persistent.larry_left = False

## --- Static Item Metadata ---
init python:
    ITEM_NAMES = {
        "pocket_mint": "Pocket Mint",
        "brass_token": "Brass Token",
        "vip_wristband": "VIP Wristband",
    }

    ITEM_ICONS = {
        "pocket_mint": "icon pocket_mint",
        "brass_token": "icon brass_token",
        "vip_wristband": "icon vip_wristband",
    }

    # What to click in the VIP room, and how the hint describes it
    VIP_TARGETS = {
        "spotlight": "the man in the spotlight",
        "host": "the man with the tray",
        "first": "the man in the corner",
        "curtain": "the curtain",
        "rope": "the rope",
    }

    def reset_lounge_state(new_night=1):
        global current_room, suave, inventory, selected_item, status_message
        global show_hint, turns_taken, fail_counts, flags
        global night, night_one, vip_clicks

        current_room = "lounge"
        suave = 10
        inventory = []
        selected_item = None
        status_message = "Click around the lounge. Find a way past the velvet rope."
        show_hint = False
        turns_taken = 0
        fail_counts = {}
        flags = {
            "picked_mint": False,
            "picked_token": False,
            "talked_sal_intro": False,
            "talked_vesper_intro": False,
            "vesper_approved": False,
            "got_wristband": False,
            "door_unlocked": False,
            "house_duty": False,
            "placed_mint": False,
            "placed_token": False,
            "curtain_warned": False,
        }
        night = new_night
        vip_clicks = {}
        if new_night == 1:
            night_one = None

    def item_name(item_id):
        return ITEM_NAMES.get(item_id, item_id)

    def has_item(item_id):
        return item_id in inventory

    def add_item(item_id):
        global status_message
        if item_id not in inventory:
            inventory.append(item_id)
            status_message = "Picked up: %s" % item_name(item_id)
            return True
        return False

    def remove_item(item_id):
        global selected_item
        if item_id in inventory:
            inventory.remove(item_id)
            if selected_item == item_id:
                selected_item = None
            return True
        return False

    def adjust_suave(delta, reason=""):
        global suave, status_message
        suave = max(0, min(100, suave + int(delta)))
        if delta > 0:
            prefix = "+%d Suave" % delta
        elif delta < 0:
            prefix = "%d Suave" % delta
        else:
            prefix = "Suave unchanged"
        status_message = ("%s — %s" % (prefix, reason)) if reason else prefix
        return suave

    def select_item(item_id):
        global selected_item, status_message
        if item_id not in inventory:
            return
        if selected_item == item_id:
            selected_item = None
            status_message = "Selection cleared."
        else:
            selected_item = item_id
            status_message = "Using %s — click a target (Esc cancels)." % item_name(item_id)

    def select_inventory_slot(index):
        if 0 <= index < len(inventory):
            select_item(inventory[index])

    def clear_selection():
        global selected_item, status_message
        if selected_item is not None:
            selected_item = None
            status_message = "Selection cleared."

    def record_fail(key):
        fail_counts[key] = fail_counts.get(key, 0) + 1
        return fail_counts[key]

    def total_fails():
        return sum(fail_counts.values())

    def get_suave_rank(score=None):
        val = suave if score is None else score
        if val < 20:
            return "Carpet Stain"
        if val < 50:
            return "Polyester Optimist"
        if val < 70:
            return "Lounge Regular"
        return "Velvet Legend"

    def hud_showing():
        # True while a room is up with its HUD; the endings pass hud=False
        room = renpy.get_screen("room")
        return room is not None and room.scope.get("hud", True)

    def count_vip_click(target):
        vip_clicks[target] = vip_clicks.get(target, 0) + 1
        return vip_clicks[target]

    def get_hint():
        if current_room == "curtain":
            return "The dish and the cushion are empty. You could also leave them that way."
        if flags["house_duty"]:
            return "Open the curtain."
        if current_room == "vip":
            for target, description in VIP_TARGETS.items():
                if target not in vip_clicks:
                    return "Mingle. You haven't tried %s." % description
        if not flags["picked_mint"]:
            return "Check the bar dish for something that might rescue your breath."
        if not flags["vesper_approved"]:
            return "Select the Pocket Mint and click Vesper in the corner booth."
        if not flags["picked_token"]:
            return "Something shiny might be tucked in the booth cushion."
        if not flags["got_wristband"]:
            return "Use the Brass Token on Sal now that Vesper vouched for you."
        if not flags["door_unlocked"]:
            return "Use the VIP Wristband on the Velvet Rope to enter."
        return "You're already in the clear."
