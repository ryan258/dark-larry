"""Render all four dates from the same cels and backdrops as Ren'Py."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from romance import LENGTHS

src=Path('game/images')
stage=Image.new('RGBA',(848,628),'#120918')
sheets=[]
font=ImageFont.load_default(size=16)
for i,(name,scene) in enumerate(zip(('RUBY','GLORIA','KIT','VESPER'),('motor_pool','wink','illusion','terrace'))):
    sheets.append(Image.open(src/f'duet_{i}.webp').convert('RGBA'))
    bg=Image.open(src/f'{scene}.webp').convert('RGBA').resize((768,432),Image.Resampling.NEAREST)
    bg.alpha_composite(Image.new('RGBA',bg.size,(16,8,24,112)))
    x,y=4+i%2*422,4+i//2*312
    stage.alpha_composite(bg.crop((176,44,592,350)),(x,y))
    pen=ImageDraw.Draw(stage)
    pen.rectangle((x,y,x+95,y+26),fill='#240f21')
    pen.text((x+12,y+3),name,font=font,fill='#ffdf8c')
def frame(n):
    canvas=stage.copy()
    u,v=n%12*128,n//12*96
    for i,sheet in enumerate(sheets):
        cel=sheet.crop((u,v,u+128,v+96)).resize((384,288),Image.Resampling.NEAREST)
        canvas.alpha_composite(cel,(20+i%2*422,22+i//2*312))
    return canvas.convert('RGB').quantize(240,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE)
frames=[frame(n) for n in range(sum(LENGTHS))]
times=[80,80,90]*(len(frames)//3)
times[-1]+=600
frames[0].save('docs/date-night.gif',save_all=True,append_images=frames[1:],duration=times,loop=0,disposal=1)
