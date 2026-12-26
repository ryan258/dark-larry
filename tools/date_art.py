"""Offline pixel scenery source. Run from repository root with Pillow."""
from PIL import Image, ImageDraw, ImageFont
from random import Random
from math import sin,cos,pi
rng=Random(82)
pick=rng.choice
rand=rng.randrange
colors='100818 211029 391831 522139 842139 b52942 e74a52 ff8473 ffb55a ffde84 fff7ce ad6339 733121 421821 211839 312952 4a4273 635294 9484bd deb5de 183139 215252 397373 52adb5 84e7d6 c6ffef 731852 c62973 ff52a5 ff9cce 4263a5 73a5de'.split()
pal=[tuple(round(round(v*31/255)*255/31) for v in bytes.fromhex(c)) for c in colors]
def rect(x,y,w,h,c):
 if w>0 and h>0: d.rectangle((x,y,x+w-1,y+h-1),pal[c])
def line(x,y,X,Y,c,w=1): d.line((x,y,X,Y),pal[c],w)
def poly(coords,c): d.polygon(coords,pal[c])
def oval(x,y,w,h,c): d.ellipse((x-w,y-h,x+w,y+h),pal[c])
def box(x,y,w,h,c,b,a):
 rect(x,y,w,h,b);rect(x+1,y+1,w-2,h-2,a);rect(x+3,y+3,w-4,h-4,c)
def txt(x,y,t,size,c):
 d.fontmode='1';d.text((x,y),t,pal[c],font=ImageFont.load_default(size=size),anchor='mm')
def bulb(x,y):
 oval(x,y,3,3,11);oval(x,y,2,2,9);rect(x-1,y-1,2,2,10)
def city(y):
 for x in range(-4,427,19):
  h=rand(16,68);rect(x,y-h,20,h,14);line(x+8,y-h,x+8,y-h-9,14)
  for i in range(x+3,x+18,5):
   for j in range(y-h+4,y-5,7):rect(i,j,2,3,pick([15,15,16,8,30]))
def floor(y,c,b):
 rect(0,y,427,240-y,b)
 t=0
 while y<240:
  h=6+t*3
  for i in range(-15,16):
   def xx(k,Y):return 213+k*(Y-105)*.54
   if (i+t)%2:poly([(xx(i,y),y),(xx(i+1,y),y),(xx(i+1,y+h),y+h),(xx(i,y+h),y+h)],c)
  t+=1;y+=h
def curtain(x,w):
 for i in range(x,x+w,13):
  rect(i,0,13,151,2);rect(i+2,0,8,150,4);rect(i+4,0,3,149,5);line(i+5,38,i+5,126,6)
  oval(i+6,149,6,3,4)
def neon(x,y,w,h,c):
 for i in range(3):d.rounded_rectangle((x+i,y+i,x+w-i,y+h-i),radius=6-i,outline=pal[[26,c,29][i]])
def clock(x,y):
 for r,c in [(17,0),(16,11),(14,9),(12,10)]:oval(x,y,r,r,c)
 for i in range(12):rect(x+round(10*cos(i*pi/6)),y+round(10*sin(i*pi/6)),1,1,2)
 line(x,y,x-9,y+2,0);line(x,y,x-2,y-7,0,2)
def cabinet(x,y,w,h):
 box(x,y,w,h,12,0,11)
 for i in range(x+4,x+w-21,24):
  box(i,y+4,22,h-9,13,1,11);rect(i+14,y+10,4,2,9)
def plank(y):
 rect(0,y,427,6,13);rect(0,y,427,2,8);rect(0,y+2,427,2,11)
def lantern(x,y):
 rect(x-2,0,4,y,0);oval(x,y+4,15,6,12);oval(x,y+6,13,4,8);oval(x,y+7,9,2,10)
def bottle(x,y,c):
 rect(x+2,y-17,3,8,c);rect(x,y-11,7,11,c);rect(x+1,y-8,5,5,9);rect(x+1,y-11,1,6,10);rect(x+2,y-17,3,2,11)
def reel(x,y,r):
 for v,c in [(r,0),(r-1,18),(r-3,16),(r-5,17)]:oval(x,y,v,v,c)
 for i in range(6):oval(x+int(.59*r*cos(i*pi/3)),y+int(.59*r*sin(i*pi/3)),r//5,r//5,0)
 oval(x,y,3,3,10)
def start(c):
 global im,d
 im=Image.new('RGB',(427,240),pal[c]);d=ImageDraw.Draw(im)
def save(name):
 assert len(im.getcolors())<=32
 im.resize((1281,720),Image.Resampling.NEAREST).crop((0,0,1280,720)).save('game/images/'+name+'.webp',lossless=True,method=6)

# Landmarks on the outer thirds leave the middle open for the couple.
def stars():
 for i in range(110):
  x,y=rand(427),rand(90)
  rect(x,y,1,1,pick([18,19,10,31]))
  if i%13==0:line(x-1,y,x+1,y,19);line(x,y-1,x,y+1,19)
def auto(x,y,c,a):
 oval(x,y+1,71,6,0)
 poly([(x-48,y-19),(x-27,y-40),(x+21,y-40),(x+52,y-19)],c)
 poly([(x-39,y-20),(x-24,y-37),(x+19,y-37),(x+43,y-20)],14)
 rect(x-4,y-37,3,17,a);line(x+12,y-36,x+1,y-21,16,3)
 box(x-67,y-22,134,19,c,0,a);rect(x-65,y-12,130,2,a);rect(x+59,y-19,8,6,10)
 for i in (-42,43):
  for r,b in [(10,0),(8,19),(6,1),(4,18)]:oval(x+i,y-5,r,r,b)
def tile(y,c,a):
 rect(0,y,427,240-y,c)
 for j in range(y,240,9):rect(0,j,427,1,a)
 for i in range(170):rect(rand(427),rand(y,240),rand(1,13),1,a)
def sign(x,y,w,t,b=28):
 box(x,y,w,24,1,0,17);neon(x+1,y+1,w-4,21,b);txt(x+w//2,y+12,t,12,10)
def stage_lights():
 for x in range(16,427,32):bulb(x,31)
def drive():
 start(14);stars();oval(286,53,20,20,9);oval(294,48,18,18,14)
 city(122);tile(121,15,14)
 for x in (25,154):rect(x,89,6,42,1)
 box(10,32,165,79,18,0,19);rect(16,38,153,66,16)
 oval(64,71,26,26,19);poly([(16,88),(43,61),(64,82),(90,52),(123,92),(151,57),(168,96),(168,103),(16,103)],15)
 for i in range(16,168,6):line(i,95,i,rand(78,97),14,3)
 rect(16,93,152,10,14);txt(94,69,'THE END',19,10)
 for x in (48,121,200,281,365):
  rect(x,112,2,36,17);box(x-6,108,14,15,16,0,18)
  for y in range(112,121,3):rect(x-3,y,7,1,1)
 sign(300,52,113,'STAR-LITE')
 auto(338,142,5,7);save('drive_in')
def garage():
 start(15)
 for y in range(22,145,7):
  for x in range(-12+y%2*10,427,21):rect(x,y,20,6,pick([16,15,16]))
 tile(139,14,16)
 for x in (40,192,334):lantern(x,33)
 box(139,50,150,86,20,0,22)
 for y in range(54,133,6):rect(142,y,144,1,23)
 for x in (20,127):rect(x,50,10,96,11);rect(x+2,50,3,96,8)
 auto(78,105,5,7);rect(12,111,140,5,8)
 for x in (34,109):rect(x,116,7,24,12)
 box(306,51,103,47,12,0,11)
 for x in range(316,403,14):
  oval(x,63,4,4,18);oval(x,63,2,2,12);rect(x-1,67,3,rand(10,23),18)
 box(299,100,119,42,4,0,6)
 for j in range(3):box(304,103+j*12,109,11,5,2,7);rect(340,106+j*12,37,2,10)
 for x in (174,250):
  for j in range(3):box(x-18,130-j*8,36,9,1,0,16)
 sign(157,51,113,"RUBY'S");save('motor_pool')
def diner():
 start(21);stars();city(112)
 for x in range(0,427,72):rect(x,14,5,96,23)
 rect(0,106,427,40,22);floor(140,18,15)
 for x in (32,137,270,391):lantern(x,40)
 for x in (7,303):
  for i in (x,x+85):
   box(i,82,31,60,5,1,7);box(i,121,36,19,4,1,6)
   for j in range(i+5,i+29,6):rect(j,88,2,28,6)
  rect(x+55,113,7,28,18);oval(x+58,140,18,3,18);box(x+22,108,72,8,19,1,10)
  for i in (x+40,x+66):box(i,98,11,10,19,1,10);rect(i,98,10,2,12)
 sign(149,31,131,'LINDEN  •  24 HRS')
 clock(213,80)
 for i in range(3):oval(363,106-i*3,14,2,11);oval(363,105-i*3,13,1,9)
 rect(360,95,6,4,10);save('breakfast')
def studio():
 start(1)
 for i in range(0,427,9):rect(i,0,6,138,2 if i%2 else 3)
 tile(141,13,2)
 box(117,33,191,78,14,1,11)
 for x in range(124,295,16):
  h=rand(18,52);rect(x,103-h,13,h,15)
  for y in range(105-h,99,6):rect(x+3,y,6,2,pick([17,8,30]))
 sign(162,32,102,'ON AIR')
 cabinet(0,122,427,23);plank(116)
 box(19,52,112,64,15,0,18)
 reel(50,81,24);reel(100,81,24)
 for x in range(33,122,12):rect(x,108,7,3,pick([24,6]))
 box(296,88,116,30,16,0,18)
 for x in range(302,406,8):
  rect(x,92,2,20,1);rect(x-1,rand(93,109),5,3,pick([7,19,24]))
 line(345,87,372,49,0,4);line(372,49,335,60,0,4)
 oval(333,66,8,12,0);oval(333,66,6,10,18)
 for y in range(61,74,3):rect(327,y,12,1,15)
 clock(237,83);save('wink')
def pier():
 start(17);stars()
 for y,c in [(65,27),(80,7),(92,8),(101,30),(117,16)]:rect(0,y,427,55,c)
 oval(211,91,24,21,9);rect(171,101,80,13,30)
 for i in range(240):rect(rand(427),rand(103,144),rand(3,17),1,pick([24,16,31,17]))
 tile(141,12,13)
 for x in range(0,427,22):rect(x,119,3,25,13)
 rect(0,119,427,4,11)
 for r,c in [(51,1),(49,10),(46,26),(44,28)]:
  d.ellipse((343-r,81-r,343+r,81+r),outline=pal[c])
 for i in range(12):
  x=343+round(47*cos(i*pi/6));y=81+round(47*sin(i*pi/6))
  line(343,81,x,y,19);box(x-7,y,15,10,5,1,9);bulb(x,y)
 line(319,145,343,81,1,5);line(368,145,343,81,1,5);oval(343,81,8,8,9)
 box(26,50,97,94,26,1,9);sign(22,37,104,'WIN A PRIZE')
 for i in range(6):
  x=36+15*i;rect(x,63,8,61,5 if i%2 else 10)
  oval(x+3,93,6,9,pick([28,23,6,8]))
 box(23,111,103,34,4,1,9)
 for i in range(32,123,13):bulb(i,119)
 save('midway')
def theatre():
 start(1);curtain(0,105);curtain(322,105)
 for i in range(76):rect(rand(110,316),rand(34,138),1,2,9)
 for i in range(6):oval(i*85,10,59,34,11);oval(i*85,6,59,34,4)
 tile(141,12,13);stage_lights()
 box(19,54,99,87,26,0,8);box(25,60,87,74,1,11,28)
 for x in (27,105):
  for y in range(65,131,12):bulb(x,y)
 for y in range(73,121,12):rect(38,y,61,2,17)
 box(300,119,110,24,26,0,9);rect(313,88,82,32,14);oval(354,88,50,8,17);oval(354,88,44,6,0)
 for x in (348,360):oval(x,73,5,17,10);oval(x,74,2,12,29)
 oval(354,87,13,10,10);oval(350,85,1,2,0);oval(358,85,1,2,0)
 sign(154,51,120,'VALENTINE');save('illusion')
def blooms(x,y,n):
 for i in range(n):
  a=x+rand(-26,27);b=y-rand(16,50);line(x,y,a,b,22,2)
  oval(a,b,5,4,pick([6,7,29,28,9,18]));oval(a,b,2,2,10)
 box(x-15,y-8,31,20,12,13,11)
def market():
 start(20);stars()
 for x in range(0,427,42):rect(x,0,3,140,22)
 tile(137,21,20)
 for x in (14,295):
  cabinet(x,111,117,36)
  for i in (x+28,x+83):blooms(i,102,18)
  for i in range(x-6,x+120,13):
   rect(i,26,13,23,10 if i%2 else 5);oval(i+6,48,6,6,9 if i%2 else 4)
  blooms(x+36,138,9);blooms(x+86,138,8)
 lantern(211,44);sign(151,73,123,'NIGHT MARKET')
 for x in (146,273):bottle(x,138,23)
 save('florist')
def roof():
 start(14);stars();oval(299,48,23,23,10);oval(292,42,21,21,14)
 city(140);tile(141,15,14)
 for x in range(0,427,17):rect(x,115,2,27,1)
 rect(0,113,427,3,1)
 for x in range(427):
  y=int(41+11*sin(x/51));rect(x,y,1,1,1)
  if x%15==0:bulb(x,y+3)
 for x in (43,100,335,389):blooms(x,133,12)
 box(12,100,116,6,11,1,9)
 for x in (21,113):rect(x,106,5,38,13)
 oval(73,96,25,4,19);box(60,82,26,15,4,1,29);rect(72,73,2,10,10);bulb(73,71)
 line(356,97,337,143,19,3);line(356,97,374,143,19,3);line(356,97,356,143,19,3)
 line(337,100,384,70,11,12);line(337,97,384,67,9,4);line(380,63,391,78,1,5)
 save('terrace')
for paint in (drive,garage,diner,studio,pier,theatre,market,roof):paint()
