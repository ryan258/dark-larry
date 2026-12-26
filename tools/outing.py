"""Author 5x pixel close-ups for the 16 date landmarks from the couple rig.
Each sheet is 8 x 6 cels. Each response gets a separate cut where appropriate.
"""
import math
import random
from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
import romance as rig
from romance import Figure, r, oval, line, poly, star, ease, between, color, INK, GOLD, IVORY, ROSE

ROOT=Path(__file__).resolve().parents[1]
ART=ROOT/'game/images'
W,H=256,108
N=48
TAU=math.tau
sin,cos=math.sin,math.cos
red='ce2139'; scarlet='ff5252'; wine='731839'; blue='393163'; violet='7363ad'
navy='18102a'; plum='391839'; peach='ff946b'; pink='ffadd6'; mint='84e7ce'
aqua='318c94'; teal='105252'; brass='ad6331'; bark='522131'; chrome='cecee7'
steel='737394'; snow='fff7ff'
sets=['drive_in','motor_pool','breakfast','wink','midway','illusion','florist','terrace']
@lru_cache(None)
def back(k):
    return Image.open(ART/(sets[k]+'.webp')).convert('RGBA').resize((256,144),Image.Resampling.NEAREST).crop((0,0,W,H))
@lru_cache(None)
def font(size):return ImageFont.load_default(size=size)
def txt(x,y,text,fill=IVORY,size=8):
    rig.pen.fontmode='1'
    rig.pen.text((round(x),round(y)),text,font=font(size),anchor='mm',fill=color(fill))
def box(x,y,w,h,c,edge=INK):
    r(x,y,w,h,edge);r(x+1,y+1,w-2,h-2,c)
def ring(x,y,rad,c,width=1):
    x,y=round(x),round(y)
    rig.pen.ellipse((x-rad,y-rad,x+rad,y+rad),outline=color(c),width=width)
def arc(t,start=.12,end=.8):
    return sin(math.pi*min(1,max(0,(t-start)/(end-start))))**2
def reach(t):
    return ease((t-.09)/.29)*ease((.96-t)/.23)
def station(y=80):
    r(0,y,256,108-y,bark);r(0,y,256,4,brass);r(0,y,256,1,GOLD)
    for j in range(y+6,106,8):r(0,j,256,2,plum)
def actor(k,x,y,t,lean=0,outer=None,legs=False,eyes=False):
    side=1 if k==4 else -1
    f=Figure(k,x,y+60,side,.65*sin((t*2+k*.14)*TAU),lean)
    if legs:f.legs([(x-5,y+60),(x+5,y+60)],0)
    f.arm(-side,outer or (x-side*12,y+31),side*.53)
    f.torso();f.face(False,eyes or .43<(t+k*.18)%1<.47)
    return f
def arm(f,point):
    f.arm(f.side,point,.85*f.side)
def glow(x,y,c=GOLD):
    oval(x,y,3,3,brass);oval(x,y,2,2,c);r(x-1,y-1,2,2,IVORY)
def sky(t,dusk=False,horizon=78):
    r(0,0,W,H,blue if dusk else navy)
    if dusk:
        for j,v in enumerate([violet,'b55a94',ROSE,peach,GOLD]):
            r(0,horizon-40+8*j,W,10,v)
    rng=random.Random(45)
    for _ in range(86):
        x,y=rng.randrange(256),rng.randrange(64)
        if (x+int(t*24))%19==0:star(x,y,IVORY)
        else:r(x,y,1,1,chrome)
    oval(224,31,13,13,IVORY if not dusk else GOLD)
    if not dusk:oval(219,28,12,12,navy)
    for x in range(-5,257,12):
        y=horizon-rng.randrange(9,30)
        r(x,y,13,108-y,INK)
        for u in range(x+2,x+11,4):
            for v in range(y+3,horizon,5):r(u,v,2,2,rng.choice([blue,GOLD,violet]))
def toy_car(x,y):
    box(x-13,y-5,27,6,red);poly(scarlet,(x-9,y-5),(x-5,y-10),(x+3,y-10),(x+9,y-5))
    r(x-4,y-9,8,4,blue);r(x+10,y-4,3,2,IVORY)
    for c in [-8,8]:oval(x+c,y,3,3,INK);oval(x+c,y,1,1,chrome)
def seats():
    for x in (80,136):
        box(x,48,43,35,wine)
        for i in range(4):r(x+5+i*9,51,4,26,red)
def drive(t,a):
    sky(t)
    # Road movie on the outdoor screen.
    r(7,60,4,35,steel);r(66,60,4,35,steel)
    box(3,18,71,48,steel,chrome);r(6,21,65,41,blue)
    for x in range(8,70,7):r(x,47-(x%5)*2,4,12,navy)
    poly(steel,(6,56),(28,47),(28,61),(6,61));poly(steel,(50,47),(70,56),(70,61),(50,61))
    q=ease((t-.05)/.82)
    toy_car(19+38*q,49-14*sin(q*math.pi))
    if .27<t<.56:star(16+38*q,35-13*sin(q*math.pi),snow)
    seats()
    h=reach(t)
    f=actor(4,101,46,t,2*h,outer=between((86,70),(79+4*sin(6*TAU*t),36),h) if a==0 else None)
    g=actor(0,154,46,t,-3*h)
    # Popcorn carton, a shared handful, and Ruby's steering wheel.
    poly(red,(114,62),(134,62),(131,81),(117,81))
    for j in range(117,134,5):r(j,63,2,14,IVORY)
    for j in range(8):oval(116+j*2,62-j%3,2,2,IVORY if j%2 else GOLD)
    arm(f,between((119,63),(108,52) if a!=2 else (120,40),h))
    arm(g,between((137,72),(132,56),arc(t,.48,.99)))
    ring(159,73,14,INK,4);ring(159,73,13,steel)
    line(steel,3,(146,70),(159,76),(171,69))
    # Chrome windshield surround, mirrors, grille, twin headlamps.
    for col,w in [(INK,6),(chrome,3)]:
        line(col,w,(56,82),(70,24),(186,24),(203,82))
    for x in (48,207):oval(x,73,9,5,INK);oval(x,72,8,3,chrome)
    poly(wine,(31,92),(56,78),(204,78),(227,92),(232,108),(23,108))
    poly(red,(26,92),(58,80),(201,80),(231,92),(231,107),(26,107))
    line(scarlet,2,(45,89),(81,82),(177,82),(211,89))
    box(73,93,111,17,INK,chrome)
    for y in range(96,108,4):r(76,y,105,1,steel)
    for x in (38,57,201,220):oval(x,99,9,9,chrome);oval(x,99,7,7,GOLD);oval(x,99,5,5,IVORY)
    star(128,89,IVORY)
def hood(t,a):
    sky(t);seats();h=reach(t)
    f=actor(4,97,43,t,4*h);g=actor(0,159,43,t,-5*h)
    r(15,75,226,34,wine);r(18,76,220,18,red);r(31,78,194,2,scarlet)
    box(46,94,164,9,INK,chrome)
    for j in range(50,207,5):r(j,96,2,5,steel)
    if a==-1:
        arm(f,(111,72));arm(g,(145,73))
        line(IVORY,2,(147,75),(144,60-5*h))
    elif a==2:
        arm(g,(146,68))
        x,y=between((111,67),(108,43),h)
        arm(f,(x,y));box(x-7,y-6,17,12,navy,chrome);oval(x+2,y,4,4,steel);oval(x+2,y,2,2,INK)
        if .49<t<.54:star(x+7,y-6,snow);line(snow,1,(x+3,y-10),(x+11,y-2))
        txt(135,87,'STAR-LITE',pink)
    else:
        driver=a!=1
        q=ease((t-.17)/.57)
        x=136+13*q if driver else 112+6*q
        y=71+2*sin(TAU*5*t)*h
        arm(f,(112,64) if driver else (x,y));arm(g,(x,y) if driver else (144,66))
        line(INK,3,(x+4,y-6),(x-2,y+11));line(IVORY,1,(x+4,y-6),(x-2,y+11))
        txt(130,87,('Ruby Delgado' if driver else 'L')[:round(q*(12 if driver else 1))],IVORY,9)
def garage(t,a,sign):
    h=reach(t)
    f=actor(4,95,45,t,4*h);g=actor(0,159,45,t,-3*h)
    station(77)
    if sign:
        y=80-28*h
        arm(f,(113,y+2));arm(g,(142,y+2))
        box(100,y-7,57,20,navy,chrome)
        txt(128,y-1,('SIGNS' if a==-1 else 'PRETTY FAST' if a==2 else 'DELGADO'),GOLD,7)
        txt(128,y+7,'THIS SIDE UP' if a==-1 else 'FOR A GIRL' if a==2 else 'MOTOR WORKS',IVORY,6)
    else:
        q=ease((t-.15)/.6)
        arm(g,(144-8*h,66-7*h))
        arm(f,between((108,73),(114,48) if a==0 else (118,64),h))
        box(83,79,95,13,INK,brass)
        for x in range(85,177,9):r(x,85,6,1,IVORY)
        toy_car(97+62*q,82-15*sin(math.pi*q))
        if a==2:txt(129,96,'STUNT DOUBLE',IVORY)
        if .68<t<.76:
            for i in range(6):star(156+3*i,74-i%3*3,GOLD)
def mug(x,y,t):
    ring(x+6,y,4,IVORY,2);box(x-6,y-6,13,12,chrome,IVORY)
    oval(x,y-5,5,2,bark)
    for j in range(3):
        q=(t*2+j/3)%1
        r(x+3*sin(q*7),y-9-9*q,2,2,chrome)
def meal(t,a,cakes):
    box(87,18,82,15,navy,ROSE);txt(128,25,"LINDEN DINER",IVORY,9)
    for x in (43,169):
        box(x,46,44,47,wine)
        for j in range(5):box(x+2+8*j,48,8,41,red,scarlet)
    diners=[]
    for k,side in ((4,1),(1,-1)):
        q=(t+(.46 if k==1 else 0))%1
        u=arc(q,.04,.89)
        x=128-41*side
        f=actor(k,x,48,t,4*side*u)
        diners.append((f,x,side,u,q))
    r(35,77,186,21,chrome);r(34,97,188,4,aqua);r(36,101,184,4,teal)
    for f,x,s,u,q in diners:
        px=x+22*s
        oval(px,85,17,5,steel);oval(px,84,16,4,IVORY)
        for j in range(3):
            oval(px,83-j*3,12,4,brass);oval(px,82-j*3,12,3,GOLD)
        r(px-3,73,6,3,IVORY)
        for j in (-5,5):oval(px+j,77,1,1,blue)
        if cakes:
            mug(x-11*s,80,t)
            target=between((px,76),(x+7*s,54),u)
            hand=(target[0]-9*s,target[1]+1)
            arm(f,hand);line(steel,2,hand,target);line(IVORY,1,hand,target)
            if q<.45:oval(*target,3,2,GOLD)
            if .32<q<.43:oval(x+7*s,54,2,1,INK)
        else:
            mx,my=between((x+18*s,72),(x+12*s,57),u)
            arm(f,(mx-5*s,my+2));mug(mx,my,t)
    if cakes:
        for dx,dy in [(-4,0),(4,0),(-7,-4),(7,-4),(-4,-7),(4,-7),(0,-5),(0,3)]:
            oval(128+dx,90+dy,2,2,blue)
    elif a==1:box(121,79,13,11,brass,GOLD);txt(127,84,'H',IVORY)
    elif a==2:
        star(110+36*reach(t),72,IVORY)
def radio(t,a,live):
    h=reach(t)
    f=actor(4,96,49,t,5*h);g=actor(1,158,49,t,-4*h)
    station(80)
    if live:
        for x in (107,145):
            line(steel,3,(x,80),(x+3,68));oval(x+3,65,5,8,INK);oval(x+3,65,4,7,chrome)
            for y in range(60,70,3):r(x,y,7,1,steel)
        arm(f,(119,76-6*h));arm(g,(147,76))
        box(113,68-7*h,26,16,IVORY)
        txt(126,76-7*h,('DATE','RAIN','DOG','WINK')[a],INK,7)
        if h>.2:oval(101+5*h,55,2,2,INK)
        for i in range(28):
            z=round(3+abs(sin(t*TAU*4+i*2))*10)
            r(70+i*4,97-z,3,z,mint if z<11 else ROSE)
    else:
        for ch in (f,g):
            x,y=ch.head
            line(INK,3,(x-10,y),(x-9,y-12),(x,y-16),(x+9,y-12),(x+11,y))
            oval(x-9*ch.side,y+1,4,6,INK);oval(x-9*ch.side,y+1,3,4,steel)
        arm(f,(114,73));arm(g,(142,73))
        box(102,69,52,28,blue,chrome)
        for x in (116,140):
            oval(x,82,11,11,red if a==1 and h>.5 else steel);ring(x,82,11,INK)
            for j in range(4):
                theta=t*TAU*2+j*TAU/4
                oval(x+7*cos(theta),82+7*sin(theta),3,3,navy)
            oval(x,82,2,2,IVORY)
def midway(t,a):
    h=reach(t)
    f=actor(4,121,45,t,3*h,legs=True);g=actor(2,172,45,t,-2*h,legs=True)
    arm(g,(153,60))
    if a==0:
        arm(f,(141,65+h*4));box(144,62+4*h,9,11,GOLD);star(148,67+4*h,red)
    else:
        arm(f,(137,64))
    # A pop and a spray of paper stars.
    hand=between((109,53),(94,57),ease(t*5)*ease((1-t)*2))
    f.arm(-1,hand,1)
    dart=ease((t-.18)/.23)
    if t<.43:
        oval(45,57,7,10,ROSE)
        x,y=between(hand,(46,57),dart)
        line(IVORY,1,(x-5,y),(x+6,y));r(x+4,y-2,3,5,red)
    else:
        for i in range(13):
            z=(t-.42)*50
            star(45+z*cos(i*3),57+z*sin(i*3)+z*z/35,[GOLD,mint,ROSE][i%3])
def wheel(t,a):
    # The camera follows one bucket. The axle and second car travel behind it.
    theta=t*TAU
    x=128-42*cos(theta);y=50-10*sin(theta)
    ax=x+73*cos(theta);ay=y+73*sin(theta)
    sky(t,True,79+round(10*sin(theta)))
    for r0,c0 in [(73,steel),(69,plum),(65,GOLD)]:
        ring(ax,ay,r0,c0,2)
    for j in range(16):
        b=theta+TAU*j/16
        ex,ey=ax-73*cos(b),ay-73*sin(b)
        line(steel,2,(ax,ay),(ex,ey))
        if j:glow(ex,ey)
        if j in (4,8,12):
            box(ex-14,ey+8,28,15,wine,GOLD)
            line(INK,2,(ex-14,ey+9),(ex,ey),(ex+14,ey+9))
    line(blue,6,(ax,ay),(ax-34,ay+165));line(blue,6,(ax,ay),(ax+34,ay+165))
    for radius,c0 in [(13,navy),(10,red),(6,GOLD)]:oval(ax,ay,radius,radius,c0)
    line(steel,4,(x,y),(x,y-22));oval(x,y-22,3,3,brass)
    # Suspended bench stays level, with a small pendulum lag.
    x+=2*sin(2*theta)
    box(x-45,y+5,90,32,wine,INK)
    h=arc(t,.06,.9)
    f=actor(4,x-19,y,t,3*h);g=actor(2,x+19,y,t,-4*h)
    arm(f,(x-5,y+24));arm(g,(x+7,y+24))
    g.arm(1,between((x+32,y+23),(x+43,y+3),h),-.65)
    if a==1:star(70,34,GOLD)
    if a==2:
        f.arm(-1,(x-25,y+1),1)
        for j in (-2,5):oval(x-19+j,y,4,5,INK);oval(x-19+j,y,3,3,steel)
    for dx in (-43,43):
        line(chrome,2,(x+dx,y+29),(x+dx,y-18),(x,y-22))
    box(x-47,y+25,94,25,red,INK);r(x-45,y+26,90,3,GOLD)
    for j in range(-39,40,13):star(x+j,y+37,IVORY)
    box(x-8,y+29,16,16,wine,GOLD);txt(x,y+37,'6',IVORY,10)
def magic(t,a,hat):
    h=reach(t)
    if not hat:
        box(47,15,65,90,violet,GOLD);box(51,19,57,82,navy)
        f=actor(4,79,40,t,0,legs=True);arm(f,(95,66))
        # The curtain crosses him twice. He disappears between passes.
        close=ease((t-.07)/.21)*ease((.52-t)/.17)+ease((t-.6)/.17)*ease((.98-t)/.18)
        if .29<t<.77 and a==0:r(52,20,55,80,navy)
        if a==1:
            line(IVORY,2,(104,91),(114,97));line(IVORY,2,(104,97),(114,91))
        if a==2:line(IVORY,1,(55,27),(55,94))
        w=round(56*close)
        if w:
            r(51,19,w,82,wine)
            for i in range(53,51+w,6):r(i,20,2,80,red)
            r(50+w,19,2,82,GOLD)
        g=actor(2,143,43,t,-3*h,legs=True)
        pt=(125,65-10*h)
        arm(g,pt);line(INK,3,pt,(104,53-22*h));star(104,53-22*h,IVORY)
        for i in range(10):star(60+(i*23)%48,27+(i*19+int(t*54))%58,IVORY if i%2 else GOLD)
    else:
        f=actor(4,92,46,t,h*5);g=actor(2,165,46,t,-4*h)
        station(88)
        arm(f,(110,70-h*7));arm(g,(147,69))
        box(106,64-h*7,13,11,IVORY)
        txt(112,69-h*7,'YES' if a==1 else '?',red,6)
        if a==2:r(110,56-7*h,3,7,f.s[1])
        y=83-round(23*h)
        for dx in (-4,4):oval(129+dx,y-10,3,9,IVORY);oval(129+dx,y-10,1,6,pink)
        oval(129,y,10,8,IVORY);oval(125,y,1,2,INK);oval(133,y,1,2,INK);r(128,y+2,3,2,ROSE)
        box(113,74,32,20,navy);r(114,79,30,5,violet);r(108,72,42,4,INK)
def bouquet(x,y,t,col):
    for j in range(8):
        xx=x+sin(j*2)*10+sin(TAU*t+j)*2;yy=y-14-j%3*4
        line(teal,1,(x,y),(xx,yy))
        oval(xx,yy,4,4,col[j%len(col)]);star(xx,yy,GOLD)
    poly(IVORY,(x-11,y-10),(x+10,y-10),(x,y+6));r(x-4,y,9,3,ROSE)
def market(t,a,seeds):
    h=reach(t)
    f=actor(4,94,44,t,h*4,legs=True);g=actor(3,162,44,t,-4*h,legs=True)
    station(83)
    arm(f,(114,75-3*h))
    if not seeds or a in (0,-1):
        x,y=between((120,76),(141,66),h)
        arm(g,between((144,74),(x+2,y+4),h))
        bouquet(x,y,t,[pink,ROSE,violet] if seeds else [peach,pink,red])
        if not seeds and a==1:bouquet(x-17,y+3,t,[GOLD,ROSE,IVORY])
        if h>.85:star(x-12,y-21,IVORY)
    elif a==1:
        arm(g,(148,74));box(120,74,16,14,brass,GOLD)
        line(teal,6,(128,74),(128,55));line(teal,4,(121,60),(121,66),(134,66),(134,61))
        star(128,54,ROSE)
    else:
        arm(g,(144,73))
        for i in range(6):
            x=128+(i-2.5)*11*h
            y=76-6*sin(i*.7)*h
            box(x-6,y-8,12,16,IVORY,brass)
            oval(x,y,3,3,[red,violet,ROSE][i%3]);star(x,y,GOLD)
def cake(t,a):
    h=reach(t)
    f=actor(4,91,47,t,4*h);g=actor(3,164,47,t,-4*h)
    station(81)
    arm(g,(144,73))
    for side in (-1,1):
        x=128+side*(10+6*h*(a==0))
        box(x-10,72,20,16,wine,IVORY);r(x-9,78,18,3,pink);r(x-10,71,20,4,pink)
        for j in range(3):oval(x-6+j*6,71,2,2,IVORY)
        r(x,60,2,11,ROSE);oval(x+1,58,1,2+int(1+sin(t*TAU*6)),GOLD)
    hand=between((107,68),(117,60) if a!=1 else (101,58),h)
    arm(f,hand)
    if a==1:
        x,y=between((119,72),(100,53),h)
        line(chrome,2,hand,(x,y));r(x-2,y-2,5,4,pink)
    else:
        if a!=-1:line(chrome,3,hand,(128,71+8*h))
        if a==2:r(126,71,4,round(15*h)+1,ROSE)
def scope(t,a):
    h=reach(t)
    sky(t)
    f=actor(4,85,45,t,5*h,legs=True)
    g=actor(3,172,44,t,-4*h,legs=True)
    for i in (-1,0,1):line(steel,3,(126,64),(126+21*i,107))
    aim=0.15+.56*h if a!=0 else -.08
    ex,ey=105+54*cos(aim),53-54*sin(aim)
    arm(g,(155,62-9*h));arm(f,(106,63))
    line(INK,4,(93+5*h,50),(108,53));line(INK,13,(105,53),(ex,ey));line(brass,10,(105,53),(ex,ey))
    line(GOLD,2,(105,50),(ex,ey-3))
    oval(126,63,4,4,chrome);line(steel,3,(126,64),(126,51-10*h))
    line(INK,5,(ex-8*sin(aim),ey-8*cos(aim)),(ex+8*sin(aim),ey+8*cos(aim)))
    if a==1:
        ring(216,40,29,chrome,2);oval(216,40,27,27,navy)
        oval(212+5*h,42,18,18,IVORY)
        for x,y,z in [(207,33,4),(221,40,6),(211,50,3),(204,42,2)]:oval(x+5*h,y,z,z,chrome)
    if a==2:g.arm(1,(193,41+4*sin(TAU*t)),-1)
def frame(person,step,n,answer):
    im=back(person*2+step//2).copy();rig.pen=ImageDraw.Draw(im)
    t=n/N
    action=(drive,hood,garage,garage,meal,meal,radio,radio,midway,wheel,magic,magic,market,market,cake,scope)[person*4+step]
    if action in (garage,meal,radio,magic,market):action(t,answer,step%2)
    else:action(t,answer)
    return im
if __name__=='__main__':
    for person in range(4):
        for step in range(4):
            for answer in range(-1,3):
                sheet=Image.new('RGB',(W*8,H*6))
                for n in range(N):
                    sheet.paste(frame(person,step,n,answer),((n%8)*W,(n//8)*H))
                sheet.save(ART/f'outing_{person}_{step}_{answer}.webp',lossless=True,method=2)
