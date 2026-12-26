"""Original 56 x 80 guest sprites. Run from the project root with Pillow."""
from PIL import Image, ImageDraw

def color(code):
    return tuple(round(round(n*31/255)*255/31) for n in bytes.fromhex(code)) + (255,)

def rect(x,y,w,h,c):
    pen.rectangle((x,y,x+w-1,y+h-1),color(c))

def oval(x,y,w,h,c):
    pen.ellipse((x-w,y-h,x+w,y+h),color(c))

def poly(c,*points):
    pen.polygon(points,color(c))

def line(c,w,*points):
    pen.line(points,color(c),w,joint='curve')

ink='211021'
cream='fff7de'
gold='ffce52'
rose='ff528c'
atlas=Image.new('RGBA',(168,80))
for k in range(3):
    im=Image.new('RGBA',(56,80))
    pen=ImageDraw.Draw(im)
    shade,skin,light=[('b55a39','ffad73','ffdebd'),('733139','ad5239','de8452'),('ad6352','efad8c','ffdebd')][k]
    dark,hair,shine=[('731821','c63121','ff7342'),('291021','521839','943952'),('a55229','efad39','fff78c')][k]
    seam,cloth,trim=[('212142','393963','8484ad'),('105252','188484','5affde'),('631842','ad216b','ff84ce')][k]
    # Legs, pumps, and boots.
    for a,b in [(22,19),(31,35)]:
        line(ink,8,(a,48),(a,60),(b,75))
        line(skin if k==1 else seam,6,(a,48),(a,60),(b,75))
        line(light if k==1 else cloth,2,(a+1,50),(a+1,60),(b+1,73))
        if k!=1:
            line(ink,8,(a+(b-a)//2,65),(b,75))
            rect(a+(b-a)//2-4,64,8,2,trim)
        poly(ink,(b-4,73),(b+2,73),(b+7,77),(b+7,78),(b-4,78))
        rect(b+1,76,4,1,trim)
    # Silhouette of hair behind shoulders.
    if k==0:
        oval(18,14,11,11,dark)
        poly(hair,(12,9),(24,7),(20,24),(11,34),(6,29),(12,24))
        line(shine,2,(12,16),(15,22),(9,29))
    elif k==1:
        for x,y in [(15,17),(19,10),(28,9),(35,12),(39,20),(36,25),(16,25)]:
            oval(x,y,7,7,ink);oval(x,y,6,6,hair);oval(x-2,y-3,2,1,shine)
    else:
        oval(26,20,13,13,dark);oval(26,20,12,12,hair)
        rect(14,19,25,11,hair);rect(15,22,2,6,shine)
    # Hand on hip, prop hand raised.
    for path in [[(18,33),(10,44),(20,49)],[(35,33),(40,45),(46,32)]]:
        line(ink,8,*path);line(skin if k==1 else cloth,6,*path)
        line(light if k==1 else trim,1,*path)
        oval(*path[-1],3,3,shade);oval(*path[-1],2,2,light)
    poly(ink,(15,33),(24,28),(31,28),(39,33),(35,44),(38,54),(15,54),(19,44))
    poly(cloth,(16,33),(25,29),(30,29),(38,33),(34,44),(37,53),(16,53),(20,44))
    rect(24,25,7,8,shade)
    if k==0:
        poly(cream,(20,32),(33,32),(29,47))
        line(trim,2,(19,32),(23,39),(20,39),(27,46))
        rect(17,47,19,3,ink);rect(25,47,5,3,gold)
        # Aviators and ignition key.
        rect(17,16,23,2,ink)
        oval(46,27,4,4,gold);oval(46,27,2,2,ink);rect(47,30,2,9,gold);rect(48,36,3,2,gold)
    elif k==1:
        poly(skin,(18,32),(32,30),(36,35),(25,38))
        poly(cloth,(19,46),(34,46),(40,62),(15,62))
        line(trim,2,(16,61),(21,50),(35,35));line(gold,1,(19,32),(26,37),(33,32))
        for x,y in [(25,42),(30,39),(34,51),(27,57),(35,58)]:rect(x,y,2,2,trim)
        rect(46,26,2,12,ink);oval(47,25,4,5,ink);oval(47,24,3,3,'9484ad');rect(45,23,4,1,cream)
    else:
        poly(cream,(18,31),(35,31),(27,45))
        rect(23,32,10,3,ink);rect(27,32,2,3,gold)
        poly(seam,(19,46),(24,47),(17,65),(12,67))
        for y in (43,47,51):rect(27,y,2,2,gold)
        rect(42,20,10,12,cream)
        rect(44,23,2,2,rose);rect(48,23,2,2,rose)
        poly(rose,(44,25),(49,25),(47,29))
    oval(27,18,10,12,shade);oval(29,18,9,11,skin)
    oval(19,20,3,3,skin);oval(18,24,1,2,gold)
    for x in (25,33):
        line(dark,1,(x-2,15),(x+2,14))
        rect(x-2,17,5,3,cream);rect(x,17,2,3,ink);rect(x-3,16,6,1,ink)
    line(shade,1,(30,19),(31,22),(29,22))
    rect(26,24,8,1,'942139');rect(28,25,5,2,rose);rect(29,25,3,1,cream)
    if k==0:
        poly(hair,(16,19),(15,8),(23,3),(33,5),(39,12),(30,10),(24,13))
        line(shine,2,(18,12),(24,7),(32,7))
        for x in (25,34):
            oval(x,17,4,3,ink);line(trim,1,(x-2,17),(x,15))
    elif k==1:
        for x,y in [(18,12),(23,9),(29,7),(35,9)]:
            oval(x,y,5,4,hair);oval(x,y-2,2,1,shine)
        rect(17,19,3,5,gold);rect(38,20,2,4,gold)
    else:
        poly(hair,(15,20),(17,10),(34,8),(39,16),(32,12),(24,14))
        line(shine,2,(18,16),(22,12),(30,10))
        rect(17,1,18,9,ink);rect(13,9,26,3,ink);rect(17,6,18,3,trim)
    atlas.paste(im,(56*k,0))
atlas.resize((504,240), Image.Resampling.NEAREST).save('game/images/guests.webp',lossless=True)
