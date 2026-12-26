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
start(16)
city(132)
rect(0,132,427,108,14)
for i in range(480):
 x=rand(427);y=rand(134,235);rect(x,y,rand(2,32),1,pick([15,16,1,30,17]))
for x in [163,198,231,256]:
 for y in range(151,234,2):rect(x+rand(-8,8),y,rand(2,17),1,pick([26,27,28,17,15]))
rect(96,0,231,149,2)
for y in range(0,146,6):
 for x in range(98+(y%12),308,17):rect(x,y,16,5,pick([3,3,13]))
for x in (136,213):
 box(x,81,76,68,0,0,11)
 for j in [x+4,x+38]:
  box(j,86,33,62,14,12,8);rect(j+4,90,24,37,15);line(j+5,117,j+25,95,16,3);rect(j+15,120,3,12,9)
for x in (105,304):box(x,76,14,72,5,1,11);rect(x+5,80,3,62,29)
box(83,34,260,47,1,0,11);neon(89,39,247,36,28)
txt(212,58,'S A L ’ S',30,27);txt(212,57,'S A L ’ S',27,29)
for i in range(88,342,9):bulb(i,80)
box(35,79,51,62,15,0,18);rect(43,86,35,20,1);txt(60,96,'FUSES',10,9)
for i in range(5):box(41+8*i,113,6,13,6,0,11)
line(57,79,57,69,0,3);line(57,69,82,69,0,3)
rect(367,78,4,78,0);box(346,56,47,31,30,0,25);txt(370,71,'BUS',15,10)
for i in range(170):
 x=rand(427);y=rand(32,178)
 if x<94 or x>330:line(x,y,x-2,y+4,31)
save('marquee')
lit=im.copy()
rect(100,43,224,29,1);txt(212,57,'   A    ’   ',27,29)
save('broken_sign')
im=lit;d=ImageDraw.Draw(im)
# The two lifts waiting at the curb.
clean=im.copy()
for kind in ('plymouth','night_bus'):
 im=clean.copy();d=ImageDraw.Draw(im)
 oval(207,178,171,11,0)
 if kind=='plymouth':
  poly([(102,140),(143,104),(253,104),(297,138)],21)
  poly([(115,136),(146,108),(248,108),(280,136)],14)
  rect(191,107,6,31,23);line(143,108,253,108,24)
  line(124,133,153,110,16,3);line(221,134,246,110,16,4)
  rect(47,137,322,33,21);rect(48,138,320,5,23);rect(55,149,310,2,24)
  for x in [135,203]:rect(x,144,13,2,25)
  rect(45,143,9,10,6);rect(357,144,12,8,10);rect(43,161,330,5,18)
 else:
  box(35,64,358,108,11,0,8);rect(39,119,350,12,4);rect(40,147,349,5,8)
  for x in range(42,302,37):
   box(x,79,35,40,15,1,9);rect(x+3,81,30,4,10);line(x+6,110,x+22,88,16,3)
  box(305,83,46,84,15,0,8);rect(327,85,2,78,0)
  box(352,81,36,50,16,0,9);box(285,65,104,17,1,13,8);txt(337,74,'6   LINDEN',10,9)
  bulb(385,142)
 for x in (99,276):
  for r,c in [(20,0),(16,19),(13,1),(9,18),(5,16),(2,10)]:oval(x,166,r,r,c)
 save(kind)
start(20)
for x in range(0,427,14):
 for y in range(0,149,8):rect(x,y,13,7,pick([21,21,22]))
floor(149,20,1)
for x in (20,120,305,373):lantern(x,45)
box(144,31,137,65,0,1,23);rect(150,38,125,47,15)
for i in range(10):bottle(155+i*12,84,pick([22,27,11,16]))
plank(92)
box(29,63,71,94,22,0,25);box(32,67,64,28,23,20,24);rect(37,102,6,24,25);rect(41,104,2,24,20)
box(53,111,33,23,4,1,10);txt(70,122,'+',21,10)
cabinet(120,130,180,42);box(114,119,193,14,23,0,25)
for x,h,c in [(169,31,8),(205,24,24),(238,18,9)]:
 box(x,119-h,23,h,c,20,25);rect(x+3,122-h,3,h-6,10)
 for y in range(115,121-h,-5):rect(x+16,y,5,1,20)
box(318,80,90,77,20,0,23)
for y in (103,127,151):
 for x in range(325,389,25):box(x,y-16,22,16,11,13,8);rect(x+6,y-11,9,4,10)
 rect(320,y,84,2,24)
clock(353,52)
save('pantry')
start(1)
for i in range(9):oval(214,45,159-i*8,114-i*5,[13,11,8,2,4,3,13,2,1][i])
for i in range(80):
 x=rand(110,317);y=rand(40,147)
 if (x-214)**2+(y-92)**2<7100:rect(x,y,1,2,9)
for x in (0,325):curtain(x,104)
for x in range(0,450,53):
 oval(x,7,44,38,11);oval(x,3,44,38,4);oval(x,0,41,35,5)
floor(152,13,2)
for y in [151,166,185]:plank(y)
for x in range(8,427,15):bulb(x,170)
oval(212,146,69,8,11);oval(212,145,62,7,8)
box(178,115,71,31,4,0,9);rect(172,110,84,7,6)
for i in range(5):box(181+13*i,97,12,14,10,1,8);txt(187+13*i,104,str(i+1),9,4)
box(33,96,62,54,12,0,11);box(28,87,72,17,13,0,8)
for x in [41,80]:rect(x,89,5,60,11);box(x-2,106,9,10,8,0,9)
rect(324,131,70,20,13);box(316,68,82,65,15,0,11);box(323,75,68,51,16,13,9)
for x in range(321,396,10):
 bulb(x,71);bulb(x,129)
for y in range(81,129,10):bulb(320,y);bulb(394,y)
line(338,119,368,81,17,4);line(348,119,378,81,17,2)
save('wings')
start(13)
for i in range(0,428,7):rect(i,0,5,150,pick([2,3,12]))
floor(146,2,1)
box(93,35,239,113,1,0,11);rect(100,51,225,4,8)
for i in range(9):
 x=112+i*25;c=pick([12,14,16,4,21,13])
 if i in [3,6]:c=11
 line(x,50,x,62,9);line(x,61,x-12,71,8);line(x,61,x+12,71,8)
 poly([(x-12,70),(x-5,65),(x+6,65),(x+12,70),(x+14,116),(x+9,116),(x+8,135),(x-9,135),(x-10,116),(x-14,116)],c)
 poly([(x-6,65),(x,83),(x+5,65)],1);line(x,81,x,129,2);line(x-7,79,x-9,119,1)
 for y in range(86,118,9):rect(x+2,y,2,2,8)
 rect(x-4,42,9,8,9);txt(x,46,str(i+1),7,1)
for x in [52,372]:lantern(x,49)
cabinet(0,136,427,46);plank(132)
box(20,91,59,41,12,0,8)
for i in range(4):
 for j in range(3):box(23+13*i,94+12*j,12,11,13,0,11);rect(27+13*i,98+12*j,5,3,9)
save('lamp_taken')
oval(363,127,19,5,11);box(350,97,28,31,8,0,11);rect(355,101,18,20,10);rect(360,104,8,15,9);oval(363,95,15,4,12);line(354,96,364,80,8);line(364,80,374,96,8)
save('wardrobe')
start(14)
for i in range(7):
 x=5+i*60;box(x,29,56,92,16,0,17);rect(x+4,34,48,80,15)
city(114)
for x in range(0,427,60):rect(x,22,8,107,1);rect(x+3,26,2,97,27)
rect(0,114,427,20,1);neon(0,115,426,10,28)
floor(130,16,1)
for i in range(95):
 x=rand(424);y=rand(33,126);rect(x,y,2,1,pick([31,29,24]))
for x,c in [(105,17),(315,26)]:
 poly([(x,26),(x+10,26),(x+85 if x<210 else x-85,145),(x+17 if x<210 else x-17,145)],c)
rect(211,0,4,48,0);oval(213,65,25,25,1)
for x in range(-24,25,5):
 for y in range(-24,25,5):
  if x*x+y*y<540:rect(213+x,65+y,4,4,pick([16,30,31,24,10,17]))
oval(210,148,70,8,26);oval(210,148,66,6,27)
for x in [28,343]:
 box(x,88,57,51,15,0,17)
 for j in [14,41]:
  for r,c in [(12,0),(10,16),(8,1),(4,17)]:oval(x+j,119,r,r,c)
 rect(x+5,94,46,5,0)
 for j in range(6):rect(x+7+j*5,95,3,3,28)
clock(371,60)
save('ballroom')
start(1)
for x in range(0,427,9):rect(x,0,5,151,14)
floor(152,14,0)
box(98,32,227,85,16,0,18);rect(104,38,215,73,15)
for x in range(107,320,28):
 for y in (43,94):box(x,y,18,12,14,0,17)
rect(106,61,209,26,14)
poly([(233,101),(402,45),(402,146)],16)
for i in range(88):rect(rand(259,390),rand(85,108),1,1,18)
cabinet(0,137,427,42);plank(133)
box(15,61,73,72,14,0,17)
for y in range(65,130,13):
 box(19,y,65,12,15,1,18);rect(42,y+4,18,4,19)
box(161,82,82,50,15,0,18);box(236,89,22,21,14,0,17);rect(255,87,5,24,10)
reel(174,65,23);reel(222,65,23)
for x in range(171,199,4):rect(x,97,2,23,0)
oval(220,110,9,9,0);oval(220,110,6,6,11)
box(314,88,94,45,1,0,18)
for j in range(3):
 for i in range(3):box(322+17*i,93+12*j,14,10,pick([6,27,23]),0,19)
for x in [379,388,397]:rect(x,93,3,32,16);rect(x-2,rand(94,120),7,5,10)
save('booth_up')
# A Kodachrome frame, held long enough to read.
start(0)
rect(26,9,375,222,30)
for x in (6,407):
 for y in range(13,236,24):rect(x,y,14,12,9)
for i in range(75):rect(rand(32,385),rand(16,108),1,1,31)
rect(26,134,375,97,20)
for x in (45,74,345,375):
 rect(x-4,76,9,91,13)
 for i in range(25):oval(x+rand(-17,17),rand(45,109),rand(6,16),rand(6,15),pick([20,21,22]))
rect(93,74,239,87,12)
for y in range(76,161,5):rect(94,y,236,1,11)
poly([(76,77),(134,26),(283,26),(348,77)],13)
for y in range(31,76,4):line(135-(y-31),y,283+(y-31),y,2)
for x in (113,259):
 box(x,89,51,49,8,13,9);rect(x+24,90,3,46,13);rect(x,114,50,3,13)
box(188,79,47,80,2,1,9);box(195,89,33,29,11,1,8);bulb(228,127)
for x in (173,246):rect(x,76,6,85,9)
rect(169,74,87,5,10);box(235,87,13,18,13,1,8);txt(242,96,'6',13,10)
for i in range(4):rect(165-i*6,157+i*6,95+i*12,5,11)
for x in list(range(31,144,10))+list(range(284,400,10)):
 rect(x,141,7,47,9);poly([(x,141),(x+3,135),(x+6,141)],9)
for x in [26,282]:rect(x,158,119,4,11)
for i in range(130):rect(rand(27,400),rand(10,229),1,1,pick([19,13]))
save('linden')
