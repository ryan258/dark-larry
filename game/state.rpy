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
        global introductions, rendezvous, date_answers, date_endings, second_memories, persona_history
        global shoes, facing, walking, instant_steps
        shoes, facing, walking = (843,513), -1, False
        if new_night == 1:
            instant_steps = False
            introductions, rendezvous = {}, {}
            date_answers, date_endings = {}, {}
            second_memories, persona_history = {}, {}
        global current_room, suave, inventory, selected_item, status_message
        global show_hint, turns_taken, fail_counts, flags
        global night, night_one, vip_clicks
        global act, location, discoveries, curtain_choice, passenger
        act, location = new_night, 0 if new_night == 1 else 3
        discoveries, curtain_choice, passenger = {}, "", ""
        global job_history
        job_history = []
        global shift, board, held, attempts, shift_log, cue, assistance
        shift, board, held, attempts, cue, assistance = 0, [], None, 0, "", False
        if new_night == 1:
            shift_log = []
        global napkin, first_order
        first_order = napkin.get("order") if new_night == 2 else None
        napkin = {}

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
        old_score = suave
        suave = max(0, min(100, suave + int(delta)))
        delta = suave - old_score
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
        if current_room == "tour":
            return travel_hint()
        if current_room == "shift":
            return JOBS[shift][3]
        if current_room == "curtain":
            if flags["placed_mint"]:
                return "Tuck the token into the cushion, or close the curtain."
            if flags["placed_token"]:
                return "Put the mint in the dish, or close the curtain."
            return "The dish and the cushion are empty. You could also leave them that way."
        if flags["house_duty"]:
            return "Open the curtain."
        if current_room == "vip":
            for target, description in VIP_TARGETS.items():
                if target not in vip_clicks:
                    return "Mingle. You haven't tried %s." % description
        if flags["got_wristband"] and not flags["door_unlocked"]:
            return "Use the VIP Wristband on the Velvet Rope to enter."
        if night == 2 and flags["vesper_approved"] and not flags["got_wristband"]:
            return "Try talking to Sal. He seems to be in a hurry."
        if not flags["picked_mint"] and not flags["vesper_approved"]:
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

# The napkin travels with a save. Only the first Friday's order survives the hinge.
default napkin = {}
default first_order = None

init python:
    def room_actions():
        if current_room == "lounge":
            return [("sal", "Sal"), ("bar_dish", "Bar dish"), ("vesper", "Vesper"),
                    ("booth_cushion", "Booth cushion"), ("vip_rope", "Velvet rope")]
        if current_room == "vip":
            return [(key, name.capitalize()) for key, name in VIP_TARGETS.items()]
        return [("dish", "Bar dish"), ("cushion", "Booth cushion"),
                ("close", "Close it anyway" if flags["curtain_warned"] else "Close the curtain")]

    def napkin_topics():
        if current_room == "vip":
            return [("toast", "Ask the host for a toast"), ("dance", "Ask the man in the light to sit down"),
                    ("rain", "Ask the man in the corner about home")]
        if current_room == "curtain":
            return [("watch", "Wait and watch the booth"), ("listen", "Listen behind you")]
        if napkin.get("order"):
            return [("after", "Check on the birthday party")]
        if not napkin.get("bill"):
            return [("bill", "Read the order Sal crossed out")]
        if napkin.get("sal") and napkin.get("vesper"):
            return [("bar", "Serve the cake at the bar"), ("booth", "Serve it in the booth"),
                    ("box", "Have Sal box it to go")]
        return [("sal", "Ask Sal about the candle"), ("vesper", "Ask Vesper about the initials")]

    def napkin_notes():
        if current_room == "vip":
            return "Introductions   %d / 5" % len(vip_clicks) if not flags["house_duty"] else "House duty • The curtain is waiting."
        if current_room == "curtain":
            return "Dish   %s     •     Cushion   %s" % ("set" if flags["placed_mint"] else "empty", "set" if flags["placed_token"] else "empty")
        if napkin.get("order"):
            return {"bar": "One slice at the bar.", "booth": "One slice in the booth.", "box": "One slice to go."}[napkin["order"]]
        lines = []
        if napkin.get("bill"):
            lines.append("Birthday special • V.S. • No forks")
        if napkin.get("sal"):
            lines.append("Sal brings the candle to work.")
        if napkin.get("vesper"):
            lines.append("Vesper has two plates at home.")
        return "\n".join(lines) or "Sal has scratched a hole right through a dinner check."

default job_history = []
default shift = 0
default board = []
default held = None
default attempts = 0
default shift_log = []
default cue = ""
default assistance = False

init python:
    # Name, objective, rules, hint, initial board, accent
    JOBS = (
        ("The neon sign", "Light every letter of SAL'S.", "A switch flips its letter and its immediate neighbors.",
         "From reset, flip the two ends, then the middle.", (0,1,0,1,0), "#ff94bc"),
        ("The house special", "Leave exactly four measures in the shaker.", "Select a vessel, then a destination. Pour until full or empty.",
         "From reset pour 1 to 2, 2 to 3, 3 to 1, 2 to 3, 1 to 2, then 2 to 3.", (8,0,0), "#79eddb"),
        ("The floor show", "Put the five acts in billing order.", "Choose any two cards to trade their places.",
         "The rabbit opens. The rose closes. Hat, cane and gloves go between them.", (3,1,4,0,2), "#ffd580"),
        ("The coat check", "Move the tan coats right and the black coats left.", "Move forward one hook or jump one other coat into the gap.",
         "From reset use hooks 2, 4, 5, 3, 1, 2, 4, 3. Reset if you run out of moves.", (1,1,0,-1,-1), "#9abaff"),
        ("Last call", "Get all four guests across the unlit floor in 17 minutes.", "One or two cross with the lamp. The slower guest sets the time.",
         "Send 1 and 2. Bring 1 back. Send 5 and 10. Bring 2 back. Send 1 and 2.", (0,0,0,0,0,0), "#dfacff"),
        ("The applause", "Make all nine seats fall silent.", "A seat changes itself and its neighbors above, below, left and right.",
         "From reset, press seats 1, 5, 6 and 8. The order doesn't matter.", (1,0,1,0,1,0,1,0,0), "#ff9987"),
    )
    ACTS = ("Rabbit", "Hat", "Cane", "Gloves", "Rose")
    SPEEDS = (1,2,5,10)
    def shift_reset():
        global board, held, attempts, cue, job_history
        job_history = []
        board = list(JOBS[shift][4])
        held, attempts, cue = None, 0, ""
    def shift_won():
        if shift == 0: return all(board)
        if shift == 1: return board[1] == 4
        if shift == 2: return board == list(range(5))
        if shift == 3: return board == [-1,-1,0,1,1]
        if shift == 4: return all(board[:4]) and board[5] <= 17
        return not any(board)
    def shift_move(i):
        global held, cue, attempts
        cue = ""
        if shift in (0,5):
            for k in range(len(board)):
                if shift == 0:
                    near = abs(k-i) <= 1
                else:
                    near = abs(k//3-i//3) + abs(k%3-i%3) <= 1
                if near: board[k] ^= 1
        elif shift == 3:
            gap = board.index(0)
            if not board[i] or gap-i not in (board[i], 2*board[i]):
                cue = "Only forward, into the empty hook."
                return
            board[gap], board[i] = board[i], 0
            if not shift_won() and not any(d and i-j in (d,2*d) for j,d in enumerate(board)):
                cue = "No moves left. Reset the hooks to try again."
        elif shift == 4:
            if i == 4:
                if held is None:
                    cue = "Pick a guest to carry the lamp first."
                    return
                group = [held]
            elif board[i] != board[4]:
                cue = "The lamp is on the other side."
                return
            elif held is None:
                held = i
                cue = "Choose a companion or cross alone."
                return
            elif held == i:
                held = None
                return
            else:
                group = [held,i]
            board[5] += max(SPEEDS[k] for k in group)
            for k in group + [4]: board[k] ^= 1
            held = None
            if board[5] > 17:
                cue = "Past midnight. Reset to try a faster crossing."
        elif held is None:
            if shift == 1 and not board[i]:
                cue = "That vessel is empty."
                return
            held = i
            cue = "Choose a destination. Select again to cancel."
            return
        else:
            src, held = held, None
            if src == i: return
            if shift == 1:
                amount = min(board[src], (8,5,3)[i] - board[i])
                if not amount:
                    cue = "Already full. No spills on Sal's bar."
                    return
                board[src] -= amount
                board[i] += amount
            else:
                board[src], board[i] = board[i], board[src]
        attempts += 1

default act = 1
default location = 0
default discoveries = {}
default curtain_choice = ""
default passenger = ""

init python:
    PLACES = ("Marquee", "Kitchen", "Stage", "Coat check", "Dance hall", "Projection")
    SCENERY = ("bg marquee", "bg kitchen", "bg stage", "bg coats", "bg dance", "bg projection")
    TRAVEL = "asdfgj"
    # Label, center x and top/bottom hit area in art pixels.
    LANDMARKS = (
        (("Fuse box",60,77,143),("Glass doors",213,38,145),("Bus stop",367,52,149)),
        (("First aid",64,61,151),("Shaker",206,81,148),("Drawers",360,77,151)),
        (("Trunk",61,83,150),("Playbill",213,85,150),("Mirror",359,64,145)),
        (("Claim slips",50,83,132),("Coats",213,39,132),("Lamp",364,73,132)),
        (("Left speaker",56,81,142),("Dance floor",213,49,148),("Clock",370,39,136)),
        (("Archive",53,52,136),("Projector",212,40,133),("Applause",361,79,134)),
    )
    JOB_SPOTS = (0,1,1,1,1,2)
    POCKETS = (("wire","copper wire"),("cup","marked cup"),("cuecard","cue sheet"),
               ("claims","claim book"),("lamp","lamp"),("plug","silent plug"),
               ("slide","slide"),("key","little key"),("film","home movie"),
               ("voice","recording"),("address","address"),("fare","bus fare"))
    def routes():
        return range(6) if act == 3 else range(3) if act == 1 else range(3,6)
    def finished(place):
        return any(row[0] == place for row in shift_log)
    def travel_hint():
        if act == 3:
            for flag, text in (
                ("slide","Search the lining of the tan coat at the coat check."),
                ("key","Check the stage mirror for a key."),
                ("film","Unlock the archive in Projection with the little key."),
                ("voice","Check the left speaker in the dance hall for a recording."),
                ("address","Run the film through the projector with the slide and recording."),
                ("fare","Look in the kitchen drawers for bus money."),
            ):
                if not discoveries.get(flag): return text
            return "Take the fare and the address to the bus stop under the marquee."
        for i in routes():
            if not finished(i):
                return PLACES[i] + " • " + LANDMARKS[i][JOB_SPOTS[i]][0] + ". " + (
                    "The kitchen drawers have a spare wire.", "The stage trunk holds a measuring cup.",
                    "Check the glass doors for the running order.", "Check the projection archive for the claim book.",
                    "Borrow the lamp at coat check.", "Look inside the left speaker for a plug.")[i]
        return "Use Finish shift to return."

default shoes = (843, 513)
default facing = -1
default walking = False
default instant_steps = False

# Each guest remembers her own conversation across Fridays.
default introductions = {}
default rendezvous = {}

init python:
    GUEST_NAMES = ("Ruby", "Gloria", "Kit")
    GUEST_BY_ROOM = (0,1,2,2,0,1)
    def guest_position():
        # Opposite the regular cast. Keep the middle prop and its approach clear.
        return 888 if COMPANY[location][1] < 600 else 390

# Keys are partner indices. Store each answer by scene and landmark, not visit order.
default date_answers = {}
default date_endings = {}
default second_memories = {}
default persona_history = {}

init python:
    DATE_NAMES = ("Ruby", "Gloria", "Kit", "Vesper")
    DATE_STOPS = (
        (("Star-Lite Drive-In","bg drive_in","Movie screen","Ruby's convertible"),
         ("Ruby's Garage","bg motor_pool","Stunt car","Tool chest")),
        (("Linden Diner","bg breakfast","Coffee mugs","Pancakes"),
         ("WINK Radio","bg wink","Tape deck","Microphone")),
        (("Sunset Pier","bg midway","Balloon game","Ferris wheel"),
         ("Valentine Theatre","bg illusion","Vanishing cabinet","Top hat")),
        (("Night Market","bg florist","Flower stall","Orchids"),
         ("The Roof on Sixth","bg terrace","Birthday cake","Telescope")),
    )
    DATE_TITLES = (
        ("The Long Walk Home","In the Credits","A Second Take"),
        ("Off the Air","A Regular Caller","After the Weather"),
        ("The Amazing Exit","The New Assistant","Nothing Up Her Sleeve"),
        ("Going Down","A Seat at the Table","Monday Morning"),
    )
    def can_invite(person, standalone):
        return standalone or person == 3 or person in introductions or person in rendezvous

    def date_result(person):
        total = sum(DATE_BEATS[person][step][1][answer][1] for step,answer in date_answers[person].items())
        return 2 if total >= 6 else 1 if total >= 3 else 0
