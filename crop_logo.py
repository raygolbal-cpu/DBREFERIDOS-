from pathlib import Path
from PIL import Image

src=Path(__file__).parent.parent/'upload'/'pacifica_logo_azul(2).png'
out=Path(__file__).parent/'assets'/'img'/'pacifica_logo.png'
img=Image.open(src).convert('RGBA')
box=img.getchannel('A').getbbox()
img.crop(box).save(out)
print('Logo recortado:', img.crop(box).size)
