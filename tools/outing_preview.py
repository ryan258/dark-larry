"""Build a silent contact sheet from the actual in-game date loops."""
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parents[1]
shots = [(0,0,1), (1,1,2), (2,1,1), (3,3,1)]
sheets = [Image.open(root/'game/images'/('outing_%d_%d_%d.webp' % shot)).convert('RGB') for shot in shots]
frames = []
for n in range(48):
    panel = Image.new('RGB', (512,216))
    x,y = n%8*256,n//8*108
    for i,sheet in enumerate(sheets):
        panel.paste(sheet.crop((x,y,x+256,y+108)), (i%2*256,i//2*108))
    frames.append(panel.quantize(256).resize((1024,432), Image.Resampling.NEAREST))
frames[0].save(root/'docs/dates-in-motion.gif',save_all=True,append_images=frames[1:],
               duration=[80,80,90]*16,loop=0)
