"""Return dates. Reuse the actor skeleton and draw the new sets at native scale."""
from outing import *

class ReturnFigure(Figure):
    def legs(self,feet,flare):
        super().legs(feet,flare)
        x,y=self.x,self.hip
        if self.k==0:
            for j in (-1,1):
                line(self.f[0],6,(x+5*j,y+4),feet[(j+1)//2])
            poly(self.f[1],(x-9,y),(x+9,y),(x+15,y+11),(x-14,y+11))
            for d in (5,9):r(x-11,y+d,23,1,mint)
        if self.k==2:
            for j in (-1,1):
                line(plum,4,(x+5*j,y+10),feet[(j+1)//2])
            for j in range(-10,11,5):oval(x+j+flare,y+9,3,3,self.accent)
        if self.k==3:
            for j in range(-9,10,5):
                star(x+j,y+7+abs(j)//2,GOLD)
    def torso(self):
        super().torso()
        x,y=self.chest
        if self.k==0:
            poly(GOLD,(x-7,y),(x+7,y),(x+4,y+5),(x-8,y+11),(x-2,y+4))
        if self.k==1:
            for j in range(4,15,3):r(x-7,y+j,15,1,IVORY)
            line(self.f[0],3,(x-8,y),(x-5,y+17)); line(self.f[0],3,(x+7,y),(x+5,y+17))
        if self.k==2:
            line(IVORY,3,(x-8,y),(x,y+6),(x+8,y))
            for j in (7,11,15):oval(x,y+j,1,1,INK)
        if self.k==3:
            line(GOLD,2,(x-8,y),(x+7,y+13))
            oval(x-6,y+2,3,3,ROSE);star(x-6,y+2,IVORY)
    def face(self,close,eyes):
        super().face(close,eyes)
        x,y=self.head
        if self.k==1:
            oval(x-2,y-13,12,4,self.f[1]);r(x-7,y-11,18,2,IVORY)
        if self.k==2:
            oval(x-6*self.side,y-12,6,4,red);star(x-5*self.side,y-12,GOLD)

def dress():
    import outing
    rig.Figure=outing.Figure=ReturnFigure
    for i,(cloth,accent) in enumerate([('102942 186b84 52ced6',GOLD),('521042 bd2963 ff94bd',IVORY),('842110 ef5229 ffad52',GOLD),('311842 73398c d694e7',GOLD)]):
        rig.PALETTES[i]=(*rig.PALETTES[i][:2],cloth,accent)
        sheet=Image.new('RGBA',(1536,1056))
        pos=0
        for j,count in enumerate(rig.LENGTHS):
            for n in range(count):
                sheet.paste(rig.duet(i,j,n),(128*(pos%12),96*(pos//12)));pos+=1
        sheet.save(ART/f'duet_{i+4}.webp',lossless=True)
        rig.outfit(i).resize((168,240),Image.Resampling.NEAREST).save(ART/f'return_{i}.webp',lossless=True)

def house(x,y,w,h,c):
    box(x,y,w,h,c);r(x+2,y+2,w-4,2,GOLD)
    for u in range(x+4,x+w-5,9):
        for v in range(y+8,y+h-5,11):box(u,v,6,8,peach)
def plant(x,y,c):
    for j in range(-2,3):
        line(teal,2,(x,y),(x+5*j,y-17+j*j))
        oval(x+5*j,y-17+j*j,4,3,mint if j%2 else aqua)
        oval(x+5*j,y-19+j*j,3,2,c);star(x+5*j,y-19+j*j,GOLD)
    poly(brass,(x-8,y-4),(x+8,y-4),(x+5,y+5),(x-5,y+5))
def water(y,t):
    r(0,y,256,108-y,teal)
    for j in range(80):
        r((j*47+round(24*t))%256,y+(j*13)%(108-y),3+j%9,1,[mint,aqua,blue,GOLD][j%4])
def tower(x,y):
    poly(IVORY,(x-6,y),(x+6,y),(x+12,y+49),(x-12,y+49))
    for j in (10,30):r(x-8,y+j,17,7,red)
    box(x-9,y-12,19,14,GOLD);poly(red,(x-12,y-12),(x,y-21),(x+12,y-12))
    for j in (-5,4):r(x+j,y-12,2,12,bark)
def vessel(x,y,h,c):
    oval(x,y-h//2,10,h//2,c);r(x-6,y-h,13,6,c)
    oval(x,y-h,7,2,GOLD);oval(x,y-h,5,1,bark);r(x-9,y-7,18,2,IVORY)
def set_art(k,t=0):
    im=rig.canvas(256,144)
    sky(t,k in (0,3,7))
    if k in (0,1,3):
        water(60,t)
        if k==0:
            poly(bark,(0,30),(34,44),(65,72),(0,94))
            for j in range(0,256,23):box(j,69,4,18,chrome)
            r(0,71,256,3,IVORY)
            box(14,36,54,18,teal);txt(41,45,'COAST  9')
            tower(192,37)
        if k==1:
            poly('ffde94',(42,30),(174,9),(174,51))
            tower(42,36);box(178,23,62,42,bark);box(182,27,54,34,IVORY)
            txt(209,44,'REEL 2',wine,11)
        if k==3:
            for x in (20,176,235):
                poly(IVORY,(x,39),(x,62),(x+17,62));r(x-5,63,28,3,bark)
            for x in range(0,256,11):
                if x<72 or x>188:oval(x,80+x%7,6,2,mint);star(x,78+x%7,ROSE)
    if k in (2,4,6):
        r(0,0,256,108,blue if k==2 else wine if k==6 else teal)
        for j in range(0,256,8):r(j,0,1,100,plum)
        for x in (14,104,192):
            box(x,9,49,42,peach)
            for j in range(4):r(x+1,11+j*5,47,4,[violet,ROSE,peach,GOLD][j])
            r(x+23,9,3,42,bark);r(x,32,49,2,bark)
        if k==2:
            box(6,39,79,48,steel)
            for x in (26,64):
                oval(x,52,15,15,INK);ring(x,52,12,chrome,3);oval(x,52,4,4,GOLD)
            for j in range(6):box(172+j,80-j*5,72,6,IVORY)
            txt(210,53,'THE LINDEN SUN',INK)
        if k==4:
            for x in range(2,256,43):
                box(x,43,42,44,chrome);oval(x+21,66,17,17,INK);ring(x+21,66,14,aqua,3);glow(x+6,49)
                oval(x+21+6*sin(t*TAU),66+6*cos(t*TAU),6,4,ROSE)
        if k==6:
            for y in (43,79):
                r(0,y,256,5,brass)
                for x in range(12,255,29):vessel(x,y,15+x%13,[aqua,peach,mint][x%3])
    if k==5:
        for j in range(3):
            line([ROSE,mint,violet][j],2,(0,14+j*6),(128,36+j*6),(256,14+j*6))
        oval(128,31,14,14,steel)
        for x in range(-10,11,5):
            for y in range(-10,11,5):star(128+x,31+y,[mint,pink,IVORY][(x+y+int(t*9))%3])
        for x in (10,204):
            box(x,37,42,45,plum)
            for y in (48,70):ring(x+21,y,10,ROSE,2);ring(x+21,y,6,chrome)
        r(0,83,256,25,violet)
    if k==7:
        for x in range(-50,320,28):
            line(teal,3,(x,87),(x,37),(128+(x-128)*.63,0))
        r(0,37,256,3,mint)
        for x in range(0,264,19):plant(x,79+x%7,[ROSE,IVORY,peach][x%3])
    floor=[steel,bark,blue,brass,aqua,violet,brass,teal][k]
    r(0,87,256,57,floor)
    for y in (88,97,110,129):r(0,y,256,1,plum)
    for x in range(0,257,24):line(plum,1,(x,87),(x+(x-128)*.6,144))
    if k==5:
        for x in range(0,256,15):oval(x,94+x%11,6,2,[mint,ROSE,GOLD][x%3])
    return im

def shot(k,n,a):
    t=n/48;w=TAU*t;h=arc(t);b=sin(w)
    im=set_art(k//2,t)
    def pair(x=91,y=42,z=165,legs=False):
        return actor(4,x,y,t,2*h,legs=legs),actor(k//4,z,y,t,-2*h,legs=legs)
    if k==0:
        f,g=pair(96,48+sin(2*w),160)
        if a==1 and .25<t<.8:
            for u in (58,198):oval(u,97,15,11,peach)
        arm(f,(109,73));arm(g,(146,78-18*h))
        ring(96,78,14,INK,4);line(INK,3,(83,75),(109,75))
        poly(teal,(32,107),(43,81),(213,81),(224,107))
        line(chrome,3,(44,83),(54,24),(202,24),(212,83),(44,83))
        for x in (57,199):oval(x,97,11,8,GOLD);ring(x,97,9,IVORY,2)
        for x in range(85,172,7):r(x,91,3,16,INK)
        for j in range(3):box((j*90-int(t*270))%270,74,4,8,red)
    elif k==7:
        water(73,t);u=11*b
        f,g=pair(100+u,46+2*sin(2*w),156+u)
        for p,d in ((f,-1),(g,1)):
            x=p.x+d*14;y=69+6*b
            arm(p,(x,y));line(brass,3,(x,y),(x+d*(29+9*b),94+5*cos(w)))
            oval(x+d*(29+9*b),94+5*cos(w),8,3,GOLD)
        poly(wine,(52+u,76),(203+u,76),(177+u,96),(81+u,96))
        r(53+u,76,149,3,peach);txt(128+u,86,'SUNDAY')
    elif k==10:
        x=95+29*b
        for id, offset, side in [(4,0,1),(2,51,-1)]:
            cx=x+offset
            p=ReturnFigure(id,cx,96,side,2*sin(2*w),4*cos(w))
            feet=[]
            for j in (-1,1):
                lift=max(0,j*sin(2*w))
                u,v=cx+j*(6+8*lift),96-8*lift
                feet.append((u,v))
                for dx in (-2,4):oval(u+dx*side,v+2,2,2,GOLD)
            p.legs(feet,2*b)
            p.arm(-side,(cx-side*18,53+8*b*side),side*.5)
            p.torso();p.face(False,.47<t<.51)
            arm(p,(x+25+4*cos(w),62+8*b))
    else:
        f,g=pair(98,39,158)
        arm(f,(115+6*h,69-8*h));arm(g,(141-6*h,69-(15 if a==1 else 8)*h))
        if a==0:f.arm(-1,(86-7*h,70-18*h),.7)
        if a==2:g.arm(1,(170+4*h,70-24*h),-.7)
        station(78)
        if k==1:
            box(107,58,43,30,IVORY);line(teal,2,(128,58),(128,88))
            line(red,2,(110,83),(118,75),(128,79),(139,65),(146,63));star(110+32*h,83-17*h,red)
        elif k==2:
            box(105,59,46,22,steel)
            poly(GOLD,(150,65),(182,39),(182,59))
            r(183,28,52,32,navy)
            u=189+37*t
            oval(u,47-10*h,6,3,red)
            for j in (-4,4):oval(u+j,50-10*h,2,2,chrome)
            if a==2 and n%12<5:star(220,32,GOLD)
            for x in (116,140):
                oval(x,51,12,12,INK);ring(x,51,10,chrome,2)
                for j in range(4):oval(x+6*cos(w+j*1.57),51+6*sin(w+j*1.57),2,2,steel)
        elif k==3:
            box(95,64,66,23,IVORY);txt(128,76,['R. DELGADO','DELGADO','RUBY','R. DELGADO'][a+1],INK)
            r(97,84,round(60*h)+1,1,red);line(GOLD,3,(97+60*h,84),(115+8*h,60))
        elif k==4:
            for i in range(7):
                for j in range(4):box(104+i*7,60+j*7,8,8,INK if (i+j*3)%8==2 else IVORY)
            txt(128,71,'S U N',wine);line(GOLD,3,(109+32*h,84),(116+6*h,61))
        elif k==6:
            box(105,61,46,23,brass)
            for j,c in enumerate('GLORIA'):box(108+j*7,68-9*h*(j==3),8,11,IVORY);txt(112+j*7,73-9*h*(j==3),c,INK)
        elif k==5:
            box(100,61,56,27,IVORY);txt(128,69,'SUNDAY SUN',INK)
            for j in range(3):r(105,77+j*3,round(42*h)+1,1,INK)
            line(red,2,(105+42*h,81),(115+6*h,60))
        elif k==8:
            oval(128,70,23,23,chrome);oval(128,70,19,19,navy)
            for j,c in enumerate((red,GOLD,mint)):oval(128+10*cos(w*2+j*2),70+10*sin(w*2+j*2),7,6,c)
        elif k==9:
            for j in range(3):box(106,84-j*6,44,7,[mint,red,IVORY][j])
            box(109+5*h,50+10*h,31-round(10*h),13,pink);r(117+4*h,48+10*h,8,4,red)
            box(116,63-15*h,24,13,IVORY)
            line(wine,1,(117,64-15*h),(128,71-15*h),(138,64-15*h))
        elif k==11:
            box(103,58,50,29,INK);box(107,61,42,21,IVORY)
            for j,c in enumerate((wine,teal)):oval(119+j*17,70,6,6,c);r(111+j*17,76,16,5,c)
            if 0.45<t<.52:r(104,59,48,27,IVORY)
            r(113,84,30,round(14*h)+1,chrome)
        elif k==12:
            oval(128,83,26,6,steel);vessel(128,80,12+round(16*h),peach);r(121+6*b,73,4,2,IVORY)
        elif k==13:
            vessel(128,81,24,mint);line(ROSE,3,(120,70),(121+14*h,70-5*h));line(brass,2,(121+14*h,70-5*h),(143-6*h,56))
        elif k==14:
            plant(128,81,ROSE);line(mint,1,(142,63-8*h),(130,76));oval(145,62-8*h,8,5,steel)
            for j in range(4):r(134+j,64+(j*4+int(t*32))%16,1,2,chrome)
        else:
            for j in range(5):
                x=100+j*14;y=60+7*sin(w+j)
                line(GOLD,1,(x,89),(x,y));box(x-5,y-9,11,15,peach);glow(x,y)
    return im.crop((0,0,256,108))
if __name__=='__main__':
    dress()
    for i in range(8):
        set_art(i).convert('RGB').resize((1280,720),Image.Resampling.NEAREST).save(ART/f'weekend_{i}.webp',lossless=True)
    for k in range(16):
        for a in (-1,0,1,2):
            sheet=Image.new('RGB',(2048,648))
            for n in range(48):sheet.paste(shot(k,n,a),(n%8*256,n//8*108))
            sheet.save(ART/f'outing_{4+k//4}_{k%4}_{a}.webp',lossless=True,method=2)
