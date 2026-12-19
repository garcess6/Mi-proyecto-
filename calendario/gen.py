import calendar, json
P={ # day: list of (net, time, title, kind) kind: ok | plan
19:[("tt","10:00","Nurse Halima 🏥","ok"),("tt","14:00","Daniel: hirvió el agua 🔥","ok"),("ig","18:00","Daniel: hirvió el agua 🔥","ok")],
20:[("ig","10:00","Ranking 10 países 🌍","ok"),("tt","10:00","5 water myths 📝","ok"),("tt","14:00","Ranking 10 países 🌍","ok")],
21:[("ig","10:00","Drink it or don't 🚰","ok"),("tt","10:00","Del río al grifo 🏞️","ok"),("tt","14:00","Drink it or don't 🚰","ok")],
22:[("ig","10:00","Cómo funciona AquaCore 💧","ok"),("tt","10:00","4 formas de hacer el agua segura ☀️","ok"),("tt","14:00","Cómo funciona AquaCore 💧","ok")],
23:[("ig","10:00","África: 10 países 🌍","ok"),("tt","10:00","Después de la inundación 🌊","ok"),("tt","18:00","Dentro de un laboratorio 🔬","ok")],
24:[("off","","Nochebuena: no se publica 🎄","ok")],
25:[("off","","Navidad: no se publica 🎄","ok")],
26:[("ig","10:00","Tier list ⭐","ok"),("tt","10:00","Botella vs grifo 🧴","ok"),("tt","14:00","África: 10 países 🌍","ok")],
27:[("ig","10:00","Mitos del agua (vídeo 5)","plan"),("tt","10:00","Tier list ⭐","ok"),("tt","18:00","Musa, el mecánico 🔧","ok")],
28:[("tt","10:00","Water on trial ⚖️","ok"),("tt","18:00","Cólera 🦠","ok")],
29:[("ig","10:00","Cloro: sí / no (vídeo 6)","plan"),("tt","10:00","Mitos del agua (vídeo 5)","plan"),("tt","18:00","Water around the world 🌍","ok")],
30:[("tt","10:00","Cloro: sí / no (vídeo 6)","plan")],
}
cal=calendar.Calendar(0)
cells=""
for d in cal.itermonthdays(2026,12):
    if d==0: cells+='<div class="c empty"></div>'; continue
    items="".join(f'<div class="p {n} {k}"><b>{"IG" if n=="ig" else "TikTok" if n=="tt" else ""}</b> {t} <span>{ti}</span></div>' for n,t,ti,k in P.get(d,[]))
    cls="c today" if d==19 else "c past" if d<19 else "c"
    cells+=f'<div class="{cls}"><div class="d">{d}</div>{items}</div>'
html=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Calendario AquaCore · Diciembre 2026</title><style>
body{{font-family:-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#0b1620;color:#e8f6fb}}
h1{{margin:18px 16px 4px;font-size:22px}} h1 i{{color:#1fd3ff;font-style:normal}}
.leg{{margin:0 16px 12px;font-size:13px;display:flex;gap:12px;flex-wrap:wrap}}
.leg span{{padding:3px 8px;border-radius:8px}}
.g{{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;padding:0 12px 20px}}
.h{{text-align:center;font-size:12px;color:#7fa3b3;font-weight:700}}
.c{{background:#12222e;border-radius:10px;padding:6px;min-height:90px}} .empty{{background:none}}
.past{{opacity:.45}} .today{{outline:2px solid #1fd3ff}}
.d{{font-weight:800;font-size:14px;margin-bottom:4px}}
.p{{font-size:11px;border-radius:7px;padding:4px 5px;margin-bottom:4px;line-height:1.25}}
.p span{{display:block}}
.ig{{background:linear-gradient(135deg,#7b2ff7,#e1306c);}} .tt{{background:#000;border:1px solid #25f4ee}}
.off{{background:#33424d;color:#b9c7cf}} .plan{{border:2px dashed #1fd3ff;background:#0b1620}}
@media(max-width:700px){{.g{{grid-template-columns:1fr}} .h,.empty{{display:none}} .c{{min-height:0}} .p{{font-size:13px}}}}
</style></head><body>
<h1>Calendario <i>AquaCore</i> · Diciembre 2026</h1>
<div class="leg"><span class="ig">Instagram (1 al día)</span><span class="tt" style="border:1px solid #25f4ee">TikTok (máx. 2 al día)</span><span class="plan" style="border:2px dashed #1fd3ff">Propuesta (pendiente de grabar)</span><span class="off">Sin publicación</span></div>
<div class="g">{"".join(f'<div class="h">{x}</div>' for x in ["Lun","Mar","Mié","Jue","Vie","Sáb","Dom"])}{cells}</div>
</body></html>'''
open("calendario-diciembre.html","w").write(html)
