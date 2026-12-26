## All image definitions. Art lives in images/.
## Swap art here without touching screens or dialogue.
## Sprites are 16-bit style, 3 screen pixels per art pixel; nearest=True keeps them sharp when scaled.
## Positions are multiples of 3 so every piece sits on the same pixel grid.

init python:
    def pixel(name, **properties):
        return Transform("images/%s.webp" % name, nearest=True, **properties)

## Room (1280 x 720): backdrop, then the bar and booth as transparent layers
image bg lounge = Composite(
    (1280, 720),
    (0, 0), pixel("lounge"),
    (318, 168), pixel("bar"),
    (54, 372), pixel("booth"),
)

## Larry's portrait beside the dialogue box
image side larry = pixel("larry")

## NPC 1: Sal the Bartender (cropped at the counter top, so he stands behind the bar)
image hotspot sal = Composite(
    (250, 210),
    (30, 0), pixel("sal", crop=(0, 0, 192, 147)),
    (0, 172), Text("SAL (Bartender)", size=20, color="#f8e9c8", min_width=250, textalign=0.5, outlines=[(2, "#140b10")]),
)

## NPC 2: Vesper the Mysterious Patron (cropped at the table top, so she sits in the booth)
image hotspot vesper = Composite(
    (230, 200),
    (18, 0), pixel("vesper", crop=(0, 0, 192, 147)),
    (0, 166), Text("VESPER (Patron)", size=20, color="#ffe2eb", min_width=230, textalign=0.5, outlines=[(2, "#140b10")]),
)

## Pickup 1: Bar Dish (Pocket Mint)
image prop bar_dish = Composite(
    (150, 123),
    (0, 0), pixel("bar_dish"),
    (0, 98), Text("BAR DISH", size=18, color="#f8e9c8", min_width=150, textalign=0.5, outlines=[(2, "#140b10")]),
)

image prop bar_dish empty = Composite(
    (150, 123),
    (0, 0), pixel("bar_dish_empty"),
    (0, 98), Text("EMPTY DISH", size=18, color="#bda89d", min_width=150, textalign=0.5, outlines=[(2, "#140b10")]),
)

## Pickup 2: Booth Cushion (Brass Token)
image prop booth_cushion = Composite(
    (171, 105),
    (0, 0), pixel("booth_cushion"),
    (0, 80), Text("CUSHION", size=18, color="#fff2d6", min_width=171, textalign=0.5, outlines=[(2, "#140b10")]),
)

image prop booth_cushion empty = Composite(
    (171, 105),
    (0, 0), pixel("booth_cushion_empty"),
    (0, 80), Text("LINTY CUSHION", size=18, color="#c9a8b5", min_width=171, textalign=0.5, outlines=[(2, "#140b10")]),
)

## Puzzle Gate: VIP Velvet Rope (Exit)
image prop vip_rope = Composite(
    (234, 330),
    (0, 0), pixel("vip_rope"),
    (0, 286), Text("VELVET ROPE", size=18, color="#f8e9c8", min_width=234, textalign=0.5, outlines=[(2, "#140b10")]),
)

## Inventory Icons (96 x 96)
image icon pocket_mint = pixel("icon_mint")
image icon brass_token = pixel("icon_token")
image icon vip_wristband = pixel("icon_wristband")

## VIP room (night two). The three men are the same Larry, older each time.
init python:
    def vip_label(name, width):
        return Text(name, size=18, color="#f8e9c8", min_width=width, textalign=0.5, outlines=[(2, "#140b10")])

image prop vip_curtain = Composite((132, 366), (0, 0), pixel("vip_curtain"), (0, 336), vip_label("CURTAIN", 132))
image prop rope_inside = Composite((198, 366), (0, 0), pixel("rope_inside"), (0, 336), vip_label("ROPE", 198))

## Their portraits. The spotlight's Larry is Larry, mirrored.
image side spotlight = pixel("larry", xzoom=-1)
image side host = pixel("side_host")
image side first = pixel("side_first")

## The lounge seen through the curtain
image fg curtain = pixel("curtain_frame")
image prop bare_rack = pixel("bare_rack")
image newcomer = standing_actor(8,-1)

## Title and win scenes; big Larry is a separate transparent layer
image bg title = pixel("title")
image bg vip = pixel("vip")
image larry big = pixel("larry_big")

## Gold-edged plaque: stretches to any size, used by every menu button and card
image ui panel = Frame("images/panel.webp", 12, 12)
image ui panel hover = Frame("images/panel_hover.webp", 12, 12)

image bg marquee = pixel("marquee")
image bg kitchen = pixel("pantry")
image bg stage = pixel("wings")
image bg coats = pixel("wardrobe")
image bg dance = pixel("ballroom")
image bg projection = pixel("booth_up")
image bg lamp_taken = pixel("lamp_taken")
image bg linden = pixel("linden")
image bg plymouth = pixel("plymouth")
image bg night_bus = pixel("night_bus")
image bg broken_sign = pixel("broken_sign")

## Full-body poses, authored in tools/cast.py. Each frame is anchored at the shoes.
init python:
    def cast_pose(index, facing=1):
        return pixel("cast", crop=((index % 8)*168, (index // 8)*240, 168, 240), xzoom=facing)

    def standing_actor(index, facing):
        return Composite((168, 246), (36,231), Solid("#10081888", xysize=(96,9)),
                         (45,228), Solid("#10081866", xysize=(78,15)),
                         (0,0), cast_pose(index, facing))

image hotspot vip_spotlight = Composite((168,279), (0,0), standing_actor(15,-1), (0,249), vip_label("LARRY",168))
image hotspot vip_host = Composite((168,279), (0,0), standing_actor(14,-1), (0,249), vip_label("LARRY",168))
image hotspot vip_first = Composite((168,279), (0,0), standing_actor(13,-1), (0,249), vip_label("LARRY",168))

init python:
    def guest_sprite(who, direction):
        return Composite((168,246),
            (36,231), Solid("#10081888", xysize=(96,9)),
            (0,0), pixel("guests",crop=(who*168,0,168,240),xzoom=direction))

image side ruby = pixel("guests",crop=(42,0,96,111))
image side gloria = pixel("guests",crop=(210,0,96,111))
image side kit = pixel("guests",crop=(378,0,96,111))

image bg drive_in = pixel("drive_in")
image bg motor_pool = pixel("motor_pool")
image bg breakfast = pixel("breakfast")
image bg wink = pixel("wink")
image bg midway = pixel("midway")
image bg illusion = pixel("illusion")
image bg florist = pixel("florist")
image bg terrace = pixel("terrace")

## The club portraits stay in the club. The book, dates and close-ups share outfits.
init python:
    def date_sprite(person, side):
        dress = pixel("return_%d" % (person-4), xzoom=side) if person>=4 else pixel("wardrobe_dates", crop=(person*168,0,168,240), xzoom=side)
        return Composite((168,246), (36,231), Solid("#10081888", xysize=(96,9)),
                         (45,228), Solid("#10081866", xysize=(78,15)), (0,0), dress)

    def date_portrait(person):
        if person >= 4:
            return pixel("return_%d" % (person-4), crop=(30,0,108,120))
        return pixel("wardrobe_dates", crop=(person*168+30,0,108,120))

    # One 12-column sheet per couple, authored at native pixel scale.
    DUET_TIMING = ((0,30),(30,60),(90,42))
    def duet_frame(st, at, person, phrase):
        start, count = DUET_TIMING[phrase]
        index = start + min(count-1, int(st*12))
        return pixel("duet_%d" % person, crop=(index%12*128,index//12*96,128,96), zoom=5), 1./24

    def outing_frame(st, at, person, step, answer):
        n = int(st*12) % 48
        return pixel("outing_%d_%d_%d" % (person, step, answer),
                     crop=(n%8*256, n//8*108, 256, 108), zoom=5), 1./24
