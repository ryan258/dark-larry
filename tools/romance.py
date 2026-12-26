"""Draw date wardrobe and paired animation cels from joint positions, offline."""
from PIL import Image, ImageDraw
from math import sin, cos, pi, sqrt, hypot
from functools import lru_cache
from pathlib import Path

INK='211021'
IVORY='fff7de'
GOLD='ffce52'
ROSE='ff528c'
# Hair, complexion, cloth, detail. Last entry is Larry.
PALETTES=[
 ('731821 c63121 ff7342','b55a39 ffad73 ffdebd','731021 c62139 ff5252',IVORY),
 ('291021 521839 943952','733139 ad5239 de8452','a55a29 e79c42 ffde8c','42e7ce'),
 ('a55229 efad39 fff78c','ad6352 efad8c ffdebd','31215a 6342ad ad8cf7','ffb5de'),
 ('180829 29184a 584284','b56352 f7b594 ffdebd','084239 087b63 39ce94','ff849c'),
 ('421808 732908 b55218','c67352 ffb584 ffdebd','632910 ad4210 de8421',GOLD)]
@lru_cache(None)
def color(h):
    if isinstance(h,tuple): return h
    return tuple(round(round(v*31/255)*255/31) for v in bytes.fromhex(h))+(255,)
def pts(x,y): return (round(x),round(y))
def oval(x,y,w,h,c):
    x,y=pts(x,y)
    pen.ellipse((x-w,y-h,x+w,y+h),color(c))
def r(x,y,w,h,c):
    x,y=pts(x,y)
    pen.rectangle((x,y,x+w-1,y+h-1),color(c))
def line(c,width,*points):
    pen.line([pts(*p) for p in points],color(c),width,joint='curve')
def poly(c,*points):
    pen.polygon([pts(*p) for p in points],color(c))
def star(x,y,c):
    r(x-1,y,3,1,c);r(x,y-1,1,3,c)
def ease(t):
    t=max(0,min(t,1))
    return t*t*(3-2*t)
def mix(a,b,t): return a+(b-a)*t
def between(a,b,t): return tuple(mix(x,y,t) for x,y in zip(a,b))

class Figure:
    def __init__(self,k,x,base,side,bob=0,lean=0):
        h,s,f,self.accent=PALETTES[k]
        self.h=h.split();self.s=s.split();self.f=f.split()
        self.k=k;self.man=k==4;self.x=x;self.base=base;self.side=side
        self.hip=base-28+bob
        self.chest=(x+lean*.55,self.hip-18)
        self.head=(x+lean,self.hip-32)
    def legs(self,feet,flare):
        x,y=self.x,self.hip
        seam,cloth,bright=self.f
        for i,(u,v) in zip((-1,1),feet):
            # Feet are planted in world space between beats.
            a=(x+4*i,y)
            b=((u+a[0])/2+self.side*(1+max(0,self.base-v)*.45),(v+y)/2)
            leg=(a,b,(u,v-4))
            pants=self.k in (1,4)
            line(INK,9 if pants else 6,*leg)
            line((bright if self.man else cloth) if pants else self.s[1],7 if pants else 4,*leg)
            line(seam if pants else self.s[0],2,*[(j-2,z) for j,z in leg])
            if pants:
                poly(INK,(u-3,v-13),(u+3,v-13),(u+6,v-3),(u-6,v-3))
                poly(bright,(u-2,v-12),(u+2,v-12),(u+4,v-4),(u-4,v-4))
                line(cloth,1,(u,v-13),(u+2,v-4))
            shoe=INK if self.k!=0 else seam
            poly(shoe,(u-3,v-5),(u+2,v-5),(u+7*self.side,v-2),(u+6*self.side,v),(u-3*self.side,v))
            r(u-3,v-3,6,4,shoe);r(u+2*self.side,v-2,3,1,self.accent)
        if self.k in (0,2,3):
            w=(16,0,13,12)[self.k]+round(abs(flare)*1.4)
            n=(12,0,10,17)[self.k]
            hem=y+n
            for pad,col in ((1,INK),(0,cloth)):
                poly(col,(x-8-pad,y-5),(x+8+pad,y-5),(x+w+flare+pad,hem-2+pad),
                     (x+flare,hem+pad),(x-w+flare-pad,hem-2+pad))
            for j in (-.75,-.3,.45,.8):
                line(seam,1,(x+j*7,y-3),(x+flare+j*w,hem-2))
            line(bright,2,(x-w+flare,hem-3),(x+flare,hem-1),(x+w+flare,hem-3))
            if self.k==0:
                for j in range(-2,3):
                    r(x+flare+j*5,hem-5-(j%2)*3,2,2,IVORY)
            if self.k==2:
                star(x-6+flare,hem-5,self.accent);star(x+7+flare,hem-7,IVORY)
            if self.k==3:line(self.accent,1,(x+5,y),(x+flare+7,hem-3))
    def arm(self,side,hand,curve,front=True):
        x,y=self.chest
        shoulder=(x+side*7,y+1)
        dx,dy=hand[0]-shoulder[0],hand[1]-shoulder[1]
        dist=max(1,hypot(dx,dy))
        bend=min(8,sqrt(max(0,11**2-(dist/2)**2)))*curve
        elbow=(shoulder[0]+dx*.5-dy*bend/dist,shoulder[1]+dy*.5+dx*bend/dist)
        sleeve=self.f if self.man or self.k==2 else self.s
        path=(shoulder,elbow,hand)
        line(INK,7,*path);oval(*elbow,3,3,INK)
        line(sleeve[1 if not self.man else 2],5,*path);oval(*elbow,2,2,sleeve[1 if not self.man else 2])
        line(sleeve[0],1,*[(j,z+2) for j,z in path])
        if self.man:
            for t in (.36,.82):r(*between(shoulder,elbow,t),2,3,self.f[1])
        if self.k in (1,3):
            oval(*shoulder,4,4,self.f[2]);oval(*shoulder,3,3,self.f[1])
        oval(*hand,3,3,self.s[0]);oval(*hand,2,2,self.s[1])
        r(hand[0]-1,hand[1]-2,2,1,self.s[2])
    def torso(self):
        x,y=self.chest; u,v=self.x,self.hip; a,b,c=self.f
        r(x-4,y-8,9,10,self.s[0])
        for pad,col in ((1,INK),(0,c if self.man else b)):
            poly(col,(x-9-pad,y),(x-4,y-3),(x+5,y-3),(x+9+pad,y),(u+8+pad,v+2),(u-9-pad,v+2))
        if self.man:
            for i in range(-7,9,5):line(b,1,(x+i,y+1),(u+i,v+1))
            for j in range(4,20,5):r(x-8,y+j,17,1,b)
            poly(GOLD,(x-8,y),(x+9,y),(x+3,y+14))
            poly('18736b',(x-6,y-3),(x+8,y-3),(x+3,y+11))
            for j in (12,16,19):r(x+3,y+j,2,1,GOLD)
        else:
            poly(self.s[1],(x-6,y-3),(x+6,y-3),(x+2,y+4))
            line(c,2,(x-7,y+1),(x+2,y+6),(x+7,y))
            r(u-8,v-4,17,3,self.accent);r(u-2,v-4,4,3,GOLD)
            if self.k==0:
                for i,j in [(-5,5),(1,9),(5,5),(-4,12),(5,12)]:r(x+i,y+j,2,2,IVORY)
            if self.k==1:
                line(IVORY,1,(x+6,y+2),(u-5,v-5))
                poly(self.accent,(u-6,v-3),(u-9,v+9),(u-3,v+3))
            if self.k==2:
                star(x+3,y+8,IVORY);star(x-3,y+11,GOLD)
            if self.k==3:
                line(GOLD,1,(x-4,y),(x+1,y+3),(x+5,y))
                oval(x+1,y+4,1,2,IVORY)
    def face(self,close,eyes):
        x,y=pts(*self.head);s=self.side
        dark,hair,shine=self.h
        shade,skin,light=self.s
        if self.k==0:
            oval(x-10*s,y-7,6,8,dark);oval(x-11*s,y-7,5,7,hair)
            poly(hair,(x-14*s,y-8),(x-9*s,y+4),(x-16*s,y+13),(x-11*s,y+14),(x-6*s,y))
            line(shine,2,(x-14*s,y-9),(x-11*s,y-2),(x-12*s,y+5))
        if self.k==1:
            for dx,dy in [(-10,3),(-11,-5),(-6,-10),(0,-11),(5,-9)]:
                oval(x+dx*s,y+dy,6,6,INK);oval(x+dx*s,y+dy,5,5,hair)
                oval(x+(dx-1)*s,y+dy-2,2,1,shine)
        if self.k in (2,3):
            oval(x-2*s,y,12,14,dark)
            if self.k==3:
                for j in range(3):oval(x-(10+j)*s,y+5+j*5,5,7,hair)
            else:
                r(x-12,y,24,11,hair);line(shine,2,(x-10*s,y),(x-10*s,y+9))
        oval(x,y,10,12,INK);oval(x,y,9,11,shade);oval(x+2*s,y+1,8,10,skin)
        oval(x-7*s,y+2,3,3,shade);oval(x-7*s,y+1,2,2,skin)
        if self.man:
            oval(x-2,y-6,10,10,dark);oval(x+2,y-10,10,7,hair)
            oval(x-5,y-8,6,6,hair)
            line(shine,2,(x-9,y-6),(x-5,y-12),(x+2,y-15),(x+9,y-13))
            line('ef9439',1,(x-6,y-11),(x,y-14),(x+5,y-14))
            line(dark,2,(x-6,y-5),(x-2,y-9),(x+6,y-10))
            poly(skin,(x-4,y-2),(x,y-7),(x+8,y-7),(x+10,y),(x+5,y+6),(x-3,y+4))
        else:
            oval(x-2*s,y-7,10,7,hair)
            poly(hair,(x-10*s,y+1),(x-10*s,y-7),(x+5*s,y-12),(x+10*s,y-4),(x+3*s,y-7),(x-4*s,y-4))
            line(shine,2,(x-9*s,y-5),(x-4*s,y-10),(x+2*s,y-11))
            oval(x-8*s,y+5,1,2,GOLD)
            if self.k==0:
                poly(IVORY,(x-9*s,y-10),(x-14*s,y-17),(x-7*s,y-15),(x-4*s,y-18),(x-2*s,y-11))
                oval(x-8*s,y-12,2,2,ROSE)
            elif self.k==1:
                for j in range(3):oval(x-(10-j)*s,y-6-j*2,1,1,self.accent)
            elif self.k==2:
                line(self.f[2],3,(x-10*s,y-8),(x-3*s,y-13),(x+4*s,y-12))
                star(x-9*s,y-8,IVORY)
            else:
                for j in (-2,0,2):oval(x-(9+j)*s,y-6+abs(j),2,2,self.accent)
                oval(x-9*s,y-5,1,1,GOLD)
        for i in ([4] if close else [0,7]):
            xx=x+i*s
            r(xx-2,y-4,4,1,dark)
            if eyes:
                line(INK,1,(xx-2,y),(xx,y+1),(xx+2,y))
            else:
                r(xx-2,y-2,4,3,IVORY);r(xx+(0 if s>0 else -2),y-2,2,3,INK)
                if not self.man:r(xx-2,y-3,4,1,INK)
        if close:
            poly(skin,(x+7*s,y-1),(x+11*s,y+2),(x+7*s,y+4))
            r(x+10*s-2,y+5,5,2,shade if self.man else ROSE)
            r(x-3,y+3,4,1,'ef8473')
        elif self.man:
            poly(INK,(x-2,y+4),(x+8,y+5),(x+5,y+9),(x+1,y+9));r(x,y+5,7,2,IVORY)
        else:
            r(x+3*s-3,y+5,7,1,'942139');r(x+3*s-2,y+6,5,1,ROSE)

def canvas(w,h):
    global pen
    im=Image.new('RGBA',(w,h))
    pen=ImageDraw.Draw(im)
    return im

def outfit(k):
    im=canvas(56,80)
    f=Figure(k,27,78,1,1)
    f.legs([(21,78),(34,78)],0)
    f.arm(1,(39,50),-.5)
    f.torso();f.face(False,False);f.arm(-1,(19,48),1)
    return im

# 12 frames/sec. The final contact of each phrase is the next starting pose.
LENGTHS=(30,60,42)
def duet(k,phrase,n):
    im=canvas(128,96)
    t=n/(LENGTHS[phrase]-1)
    sway=bob=lift=flutter=lean=kiss=0
    grasp=1; hold=0; span=40; hand_y=57; hand_x=64
    steps=[0,0];heights=[0,0]
    if phrase==0:
        grasp=ease((t-.08)/.46)
        span=52-12*ease((t-.32)/.51)
        hand_y=54+3*grasp-3*sin(pi*grasp)+2*sin(4*pi*t)*ease((t-.55)/.18)
        bob=sin(2*pi*t)
        for j in (0,1):
            step=ease((t-.24-j*.24)/.32)
            steps[j]=(52-span)/2-6*step
            heights[j]=3*sin(pi*step)
    if phrase==1:
        hold=ease(t*7)*ease((1-t)*7)
        beats=[3,2,4,2][k]
        angle=t*2*pi*beats
        amp=[11,8,8,6][k]
        sway=amp*sin(angle)
        span=40+hold*(-5+6*cos(angle))
        hand_x+=sway+hold*3*sin(angle)
        hand_y=57-hold*(14+6*sin(angle+1))
        bob=hold*2*cos(2*angle)
        flutter=hold*3*cos(angle)
        # Alternate the support leg, sliding the unweighted foot into the next step.
        for j in (0,1):
            phase=angle+j*pi
            heights[j]=max(0,sin(phase))*hold*(6 if k==2 else 3)
            steps[j]=hold*(4*sin(phase)-2*cos(angle))
        if k==0:
            heights[1]+=5*max(0,sin(angle))**6
    if phrase==2:
        kiss=ease((t-.08)/.28)*ease((.93-t)/.25)
        lean=4*kiss
        span=40-10*kiss
        hold=ease(t*4)*ease((1-t)*4)
        hand_y=57-hold*7
        lift=ease((t-.29)/.17)*ease((.82-t)/.22)
    a=Figure(4,64+sway-span/2,88,1,bob,lean)
    b=Figure(k,64+sway+span/2,88,-1,bob,-lean)
    for f,mirror in [(a,1),(b,-1)]:
        oval(round(f.x),89,17,3,(16,8,24,140))
        feet=[]
        for j in (0,1):
            u=f.x+(-5 if j==0 else 5)+(steps[j] if phrase==1 else mirror*steps[j])
            v=88-heights[j]
            if f==b and j==1:
                v-=lift*(10 if k!=3 else 6);u+=lift*7
            feet.append((u,v))
        f.legs(feet,flutter if f==b else 0)
    ax,ay=a.chest;bx,by=b.chest
    if phrase==2:
        a.arm(-1,between((ax-12,ay+18),(ax+10,ay+12),hold),.4)
        b.arm(1,between((bx+11,by+18),(bx-10,by+12),hold),-.4)
    else:
        a.arm(-1,between((ax-12,ay+18),(ax-18,ay+7),hold),.5)
        b.arm(1,between((bx+11,by+18),(bx+16,by+6),hold),-.6)
    for f in (a,b):
        f.torso()
        f.face(kiss>.48,kiss>.32 or (phrase==1 and n in (13,43)))
    joint=(hand_x,hand_y)
    left=between((ax+12,ay+18),joint,grasp)
    right=between((bx-11,by+18),joint,grasp)
    if phrase==2:
        left=between(left,(bx-5,by+9),hold)
        right=between(right,(ax+4,ay+1),hold)
    a.arm(1,left,.85)
    b.arm(-1,right,-.85)
    if grasp==1 and phrase!=2:
        line(a.s[2],2,(hand_x-3,hand_y-1),(hand_x+1,hand_y))
    if phrase==2 and .42<t<.88:
        h=round(12-15*(t-.42))
        for x in (62,66):oval(x,h,2,2,ROSE)
        poly(ROSE,(60,h),(68,h),(64,h+5));r(61,h-1,2,1,IVORY)
        if n%6<3:star(54,h+1,GOLD)
        else:star(74,h+3,IVORY)
    return im

if __name__=='__main__':
    dest=Path('game/images')
    dresses=Image.new('RGBA',(224,80))
    for k in range(4):
        dresses.paste(outfit(k),(k*56,0))
        sheet=Image.new('RGBA',(128*12,96*11))
        pos=0
        for j,count in enumerate(LENGTHS):
            for n in range(count):
                sheet.paste(duet(k,j,n),(128*(pos%12),96*(pos//12)))
                pos+=1
        sheet.save(dest/('duet_%d.webp'%k),lossless=True)
    dresses.resize((672,240),Image.Resampling.NEAREST).save(dest/'wardrobe_dates.webp',lossless=True)
