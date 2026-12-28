# python3 zona.py entrada.jpg salida.jpg  -> superpone la zona segura de Reels/TikTok (1080x1920)
import sys
from PIL import Image, ImageDraw
im=Image.open(sys.argv[1]).convert('RGB').resize((1080,1920)); o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o)
R=(230,40,40,110)
d.rectangle([0,0,1080,160],fill=R)            # cabecera (Reels / cámara)
d.rectangle([0,1500,1080,1920],fill=R)        # descripción, usuario, audio
d.rectangle([930,760,1080,1500],fill=R)       # botones (like, comentar, compartir)
d.line([0,576,1080,576],fill=(60,220,90,255),width=6)  # línea de los ojos (~30 %)
im=Image.alpha_composite(im.convert('RGBA'),o).convert('RGB'); im.save(sys.argv[2],quality=88)
