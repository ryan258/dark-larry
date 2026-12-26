"""Draw the full-body cast on an integer grid. Pillow is only used for authoring."""
from PIL import Image, ImageDraw


W,H=56,80
ink='211021'
gold=['632910','ad4210','de8421','ffce52']
teal=['104239','18736b','31ada5','94efd6']
hair=['421808','732908','b55218','ef9439']
skin=['943929','c67352','ffb584','ffdebd']
white='fff7de'
grey=['392939','635263','948494','decede']
red=['520829','841839','c63952','ff8494']
violet=['180829','29184a','4a316b','84529c']
def c(col):
 return tuple(round(round(v*31/255)*255/31) for v in bytes.fromhex(col))+(255,)
def r(x,y,w,h,col):d.rectangle((x,y,x+w-1,y+h-1),c(col))
def p(points,col):d.polygon(points,c(col))
def o(x,y,a,b,col):d.ellipse((x-a,y-b,x+a,y+b),c(col))
def l(pts,col,n=1):d.line(pts,c(col),width=n,joint='curve')
def limb(a,b,girth,pal,dim=0):
 x,y=a;u,v=b
 for w,col in [(girth+2,ink),(girth,pal[1-dim]),(girth-2,pal[2-dim])]:
  l([(x,y),(u,v)],col,w)
  for i,j in [a,b]:o(i,j,w//2,w//2,col)
 l([(x+2,y),(u+2,v)],pal[3-dim])
def head(x,y,role,back=False):
 h=grey if role in ('sal','first') else violet if role=='vesper' else hair
 if role=='vesper':
  o(x-1,y+1,12,16,ink);o(x-1,y+1,11,15,h[1])
  for i in (-11,10):o(x+i,y+9,4,7,h[1])
 o(x,y,10,12,ink);o(x,y,9,11,skin[1])
 o(x+2,y+1,8,10,skin[2])
 if role=='first':o(x+1,y+6,8,6,skin[1])
 o(x-7,y+1,3,3,skin[1]);o(x-7,y,2,2,skin[2])
 # High swept quiff or side part.
 lift=0 if role in ('first','sal') else 3
 o(x-2,y-6,10,8+lift,ink);o(x-2,y-6,9,7+lift,h[0])
 o(x+3,y-9,9,5+lift,ink);o(x+3,y-9,8,4+lift,h[1])
 o(x-4,y-8,6,4+lift,h[1])
 l([(x-9,y-6),(x-5,y-11-lift),(x+1,y-13-lift),(x+8,y-12-lift)],h[2],2)
 l([(x-6,y-10-lift),(x-1,y-12-lift),(x+3,y-12-lift)],h[3])
 if role in ("hero","spot","host"):
  l([(x-7,y-5),(x-3,y-9),(x+6,y-10)],h[0],2)
  l([(x-7,y-9),(x-2,y-13),(x+7,y-14)],h[2],2)
 if back:
  o(x,y-1,10,10,h[0]);o(x,y-3,10,8,h[1]);return
 p([(x-4,y-3),(x,y-7),(x+8,y-7),(x+10,y),(x+6,y+7),(x-3,y+4)],skin[2])
 r(x-6,y-4,2,7,h[0])
 for i in (0,7):
  r(x+i-2,y-4,4,1,h[0]);r(x+i-2,y-2,4,3,white);r(x+i,y-2,2,3,ink)
 l([(x+4,y),(x+6,y+3),(x+3,y+3)],skin[1])
 if role=='sal':
  p([(x-2,y+6),(x+1,y+4),(x+7,y+4),(x+10,y+7),(x+4,y+6)],h[0])
 elif role=='vesper':
  r(x+1,y+5,6,2,red[2]);r(x+3,y+7,3,1,red[1]);r(x-8,y+4,2,3,gold[3])
  p([(x-9,y-2),(x-5,y-10),(x+6,y-10),(x+11,y+2),(x+4,y-2),(x-2,y-7)],h[1])
 elif role=='first':
  r(x,y+6,6,1,ink);r(x-2,y+2,3,1,skin[1])
 else:
  p([(x-2,y+4),(x+8,y+5),(x+5,y+9),(x+1,y+9)],ink)
  r(x,y+5,7,2,white);r(x+7,y+4,2,1,white)
def draw(role='hero',frame=None,pose='idle'):
 global d
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
 moving=frame is not None
 f=frame or 0
 bob=[1,2,1,0,1,2,1,0][f] if moving else 0
 x=26; y=31+bob; back=pose=='back'
 suit={'sal':red,'vesper':violet,'first':grey}.get(role,gold)
 trousers=grey if role=='sal' else suit
 # Stance positions advance six pixels per frame. The recovering heel clears the floor.
 for side in (-1,1):
  k=(f+(4 if side<0 else 0))%8
  dx=[12,6,0,-6,-12,-10,-3,6][k] if moving else side*5
  lift=[0,0,0,0,0,4,6,3][k] if moving else 0
  foot=x+dx,75-lift
  knee=x+dx//2+([1,2,2,2,1,5,8,6][k] if moving else 0),62+bob-lift//2
  hip=x+side*(2 if moving else 4),50+bob
  dim=int(side<0)
  limb(hip,knee,7,trousers,dim)
  limb(knee,(foot[0],foot[1]-3),7,trousers,dim)
  a,b=foot
  r(a-4,b-5,9,5,trousers[1-dim]);r(a-3,b-5,7,4,trousers[2-dim])
  o(a+2,b+1,6,2,ink);r(a-4,b,8,4,ink);r(a+2,b,5,1,grey[2])
  if role=='vesper':r(a-3,b-9,6,9,skin[2])
 if role=='vesper':
  p([(x-6,45),(x+7,45),(x+11,67),(x-12,67)],violet[1])
  l([(x-11,66),(x+10,66)],violet[2],2)
 def arm(side):
  swing=[-10,-6,0,6,10,6,0,-6][f]*-side if moving else 0
  a=x+side*8,y+2
  elbow=x+side*11+swing//2,y+10
  hand=x+side*10+swing,y+18-abs(swing)//3
  if pose=='reach' and side==1:elbow,hand=(x+15,y+8),(x+24,y+3)
  if role in ('sal','host','vesper','first') and side==1:hand=(x+16,y+6)
  sleeve=skin if role=='vesper' else grey if role=='sal' else suit
  limb(a,elbow,6,sleeve);limb(elbow,hand,5,sleeve)
  o(a[0],a[1],3,3,sleeve[2])
  q,z=hand
  o(q,z,3,3,ink);o(q,z,2,2,skin[2]);r(q+1,z-1,2,2,skin[3])
  if side==1:
   if role=='vesper':
    r(q,z-8,1,9,white);p([(q-6,z-12),(q+6,z-12),(q,z-6)],white);r(q-3,z-11,7,2,red[3])
   if role=='sal':
    r(q-4,z-11,9,10,grey[2]);r(q-3,z-10,2,7,white);r(q-4,z-11,9,1,white)
   if role=='host':
    r(q-8,z-4,21,2,grey[2]);r(q-7,z-5,19,1,white)
    for j in (-4,4):r(q+j,z-12,1,7,white);r(q+j-2,z-14,5,4,gold[3])
   if role=='first':
    o(q,z-6,6,5,gold[0]);o(q,z-6,3,3,ink);r(q-3,z-10,2,2,white)
 arm(1)
 p([(x-11,y+1),(x-3,y-4),(x+5,y-4),(x+11,y+1),(x+9,y+21),(x-10,y+21)],ink)
 r(x-9,y,18,20,suit[1]);r(x-6,y,14,19,suit[2])
 if suit==gold:
  for i in range(-7,9,5):r(x+i,y+2,1,17,suit[1])
  for j in range(4,20,5):r(x-8,y+j,17,1,suit[1])
 if not back:
  p([(x-9,y),(x+8,y),(x+3,y+14)],suit[3])
  p([(x-6,y-3),(x+8,y-3),(x+3,y+11)],white if role=='sal' else teal[1] if role!='vesper' else violet[1])
  for j in (11,15,18):r(x+3,y+j,2,1,gold[3])
  if role=='sal':r(x-2,y,9,3,ink)
 head(x+int(pose=='reach')*2,y-13,role,back)
 arm(-1)
 return im
frames=[draw(frame=i) for i in range(8)]+[draw(),draw(pose='reach'),draw(pose='back')]
frames.extend(draw(role) for role in ['sal','vesper','first','host','spot'])
atlas=Image.new('RGBA',(W*8,H*2))
for i,frame in enumerate(frames):atlas.paste(frame,(i%8*W,i//8*H))
atlas.resize((atlas.width*3,atlas.height*3),Image.Resampling.NEAREST).save('game/images/cast.webp',lossless=True)
