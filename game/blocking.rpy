## All foot positions are virtual screen coordinates. Dialogue and puzzle effects
## stay in the room routers, so a cancelled approach never fires the action.
init python:
    import math
    MARKS = {
        "sal": (582,480,-1), "bar_dish": (783,465,-1),
        "vesper": (342,573,-1), "booth_cushion": (615,564,-1),
        "vip_rope": (945,471,1),
        "spotlight": (153,540,1), "host": (465,540,1),
        "first": (1068,540,1), "curtain": (756,540,1), "rope": (891,540,1),
        "dish": (783,465,-1), "cushion": (615,564,-1), "close": (933,486,1),
    }
    # Sprite, X, facing, accessible name. The final act intentionally has empty rooms.
    COMPANY = ((11,405,1,"Sal"),(11,861,-1,"Sal"),(12,408,1,"Vesper"),
               (13,393,1,"The man with the coat"),(14,861,-1,"The host"),
               (15,402,1,"The man in the light"))
    def room_company():
        if act == 3 and location in (0,1,2):
            return None
        return COMPANY[location]

    def house_mark(verb, i):
        if verb == "guest":
            gx = guest_position()
            side = 1 if gx > 600 else -1
            return (gx-144*side,495,side)
        if verb == "talk":
            actor = room_company()
            if not actor:
                return shoes + (facing,)
            return (actor[1] + 144*actor[2], 495, -actor[2])
        # Approach from the side, keeping the object in view.
        px = LANDMARKS[location][i][1]*3
        side = 1 if i == 0 or (i == 1 and COMPANY[location][1] < 600) else -1
        return (px+side*96, 501, -side)

    def toggle_gait():
        global instant_steps, status_message
        instant_steps = not instant_steps
        status_message = "Instant travel • M to walk" if instant_steps else "Walking • M for instant travel"

    def walk_floor():
        x,y = renpy.get_mouse_pos()
        x = 3 * round(max(84,min(x,1194))/3)
        if current_room == "tour":
            y = max(483,min(y,504))
            if act < 3 and abs(x-guest_position()) < 105:
                x = guest_position() + (105 if x>=guest_position() else -105)
            actor = room_company()
            if actor and abs(x-actor[1]) < 105:
                x = actor[1] + (105 if x>=actor[1] else -105)
        elif current_room == "vip":
            y = max(522,min(y,567))
        else:
            y = max(573 if x<585 else 450,min(y,567))
        return ("floor",(x,3*round(y/3),1 if x>=shoes[0] else -1))

    def make_path(start, end):
        # Skirt the booth before approaching the bar, and vice versa.
        points = [start]
        if current_room in ("lounge","curtain"):
            if min(start[0],end[0]) < 585 and min(start[1],end[1]) < 573:
                points.append((585,573))
        points.append(end)
        segments = []
        elapsed = 0.
        for a,b in zip(points,points[1:]):
            length = math.hypot(b[0]-a[0], b[1]-a[1])
            if length:
                # The supporting foot travels 18px backwards every frame.
                segments.append((a,b,elapsed,length/324.))
                elapsed += length/324.
        return segments,elapsed

    def gait(st, at, path, destination, reach):
        segments, _duration = path
        x,y,side = destination
        pose = 9 if reach else 8
        for a,b,offset,span in segments:
            if st < offset+span:
                phase = (st-offset)/span
                x,y = [3*round((v+(w-v)*phase)/3) for v,w in zip(a,b)]
                side = 1 if b[0] >= a[0] else -1
                pose = int(st*18) % 8
                break
        return Composite((1280,720),(x-84,y-240),standing_actor(pose,side)), 1./60

screen hero():
    if not walking:
        add standing_actor(8, facing) pos (shoes[0]-84, shoes[1]-240)

screen crossing(path, destination, reach):
    modal True
    zorder 5
    add DynamicDisplayable(gait, path, destination, reach)
    frame:
        pos (0,0)
        xysize (1280,64)
        background Solid("#140b10f5")
        padding (24,15)
        text "Walking    •    Space or click to arrive    /    Esc to cancel" size 21 color "#ffe08a"
    key "dismiss" action Return(True)
    key "game_menu" action Return(False)
    timer (path[1]+(0.16 if reach else 0.02)) action Return(True)

label approach(destination, reach=False):
    if not instant_steps and (shoes != destination[:2] or reach):
        $ walking = True
        call screen crossing(make_path(shoes,destination[:2]), destination, reach)
        $ walking = False
        if not _return:
            return False
    $ shoes, facing = destination[:2], destination[2]
    return True

screen walk_controls():
    key "m" action Function(toggle_gait)
    button:
        pos (0,396)
        xysize (1280,184)
        background None
        action Function(walk_floor)
        alt "Walk here"
