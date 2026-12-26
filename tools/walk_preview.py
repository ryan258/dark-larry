"""Render a looping movement study from the game's atlas and stage set."""
from PIL import Image, ImageDraw
stage = Image.open('game/images/wings.webp').convert('RGBA')
atlas = Image.open('game/images/cast.webp')
frames, delays = [], []

def sample(x, direction, pose, delay):
    scene = stage.copy()
    for n, center, floor, face in [(12,408,471,1),(pose,x,495,direction)]:
        left, top = n%8*168,n//8*240
        sprite = atlas.crop((left,top,left+168,top+240))
        if face == -1:
            sprite = sprite.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        shadow = Image.new('RGBA',(96,15))
        ImageDraw.Draw(shadow).ellipse((0,0,95,14),fill=(16,8,24,150))
        scene.alpha_composite(shadow,(center-48,floor-10))
        scene.alpha_composite(sprite,(center-84,floor-240))
    frames.append(scene.crop((240,120,1200,558)).resize((640,292),Image.Resampling.NEAREST))
    delays.append(delay)

sample(984,-1,8,360)
for i in range(24):
    sample(984-18*i,-1,i%8,60 if i%2 else 50)
sample(552,-1,8,850)
for i in range(24):
    sample(552+18*i,1,i%8,60 if i%2 else 50)
sample(984,1,9,250)
sample(984,1,8,350)
frames[0].save('docs/walk-cycle.gif',save_all=True,append_images=frames[1:],duration=delays,loop=0,disposal=1)
