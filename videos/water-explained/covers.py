import subprocess, os
S = "/tmp/claude-0/-home-user-Mi-proyecto-/bd192502-d037-5f3e-b8e2-7f0a1da04b82/scratchpad"
tpl = open(f"{S}/v2/cover/c.html").read()
V = {
 "rain": dict(clip="rain_roof", ss=2, tag="RAINWATER", head='Rain = <span class="hl">PURE</span>?', s1='☁️ from the <b>sky</b>', s2='🦠 <b>germs</b> &amp;<br><b>chemicals</b>', s3='from roof, gutters<br>&amp; tank 🏠', v="⚠ NOT AUTOMATICALLY SAFE", vs=62),
 "flood": dict(clip="flood_street", ss=3, tag="AFTER THE FLOOD", head='Is your <span class="hl">TAP</span> safe?', s1='🌊 flood <b>over</b>', s2='🚽 <b>sewage</b> &amp;<br><b>chemicals</b>', s3='🔥 boil <b>1 minute</b>', v="⚠ DON'T TRUST THE TAP", vs=70),
 "lab": dict(clip="micro", ss=3, tag="WATER LAB", head='Is it <span class="hl">SAFE</span>?', s1='🦠 <b>E. coli</b>: 0', s2='🧪 in any<br><b>100 mL</b> sample', s3='🧫 results in<br><b>~1 day</b>', v="🔬 TEST, DON'T GUESS", vs=72),
 "bottled": dict(clip="holding_bottle", ss=2, tag="BOTTLED · TAP · TREATED", head='What\'s in your <span class="hl">GLASS</span>?', s1='🔬 <b>240,000</b> / L', s2='🚰 tap: E. coli<br>limit <b>0</b>', s3='🔥 treated<br>at <b>home</b>', v="💧 WHICH IS SAFEST?", vs=72),
}
for n, c in V.items():
    D = f"{S}/{n}"; os.makedirs(f"{D}/cover", exist_ok=True)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(c["ss"]),"-i",f"{S}/broll2/{c['clip']}.mp4","-frames:v","1","-vf","scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920","-q:v","3",f"{D}/proj/assets/fr_cover.jpg"],check=True)
    h = tpl.replace("/v2/", f"/{n}/").replace("CLEAR ≠ CLEAN</span></span>", c["tag"]+"</span></span>")
    a = h.index('<div class="c" style="top:420px'); b = h.index("</div>", a)
    h = h[:a] + '<div class="c" style="top:420px;font-family:Cap;font-weight:900;font-size:82px;line-height:1">' + c["head"] + h[b:]
    h = h.replace("left:560px;top:830px", "left:560px;top:860px").replace("left:545px;top:1020px", "left:545px;top:1090px").replace(".pill{display:inline-flex", ".pill{white-space:nowrap;display:inline-flex")
    if n == "bottled": h = h.replace("font-size:40px;letter-spacing", "font-size:32px;letter-spacing").replace('style="top:420px;font-family:Cap;font-weight:900;font-size:82px', 'style="top:420px;font-family:Cap;font-weight:900;font-size:70px')
    h = h.replace('💧 <b>1.7 billion</b>', c["s1"]).replace('🦠 contaminated<br>with <b>faeces</b>', c["s2"]).replace('you can\'t <b>see</b>,<br>smell or taste it 👀', c["s3"])
    h = h.replace('<span class="v" style="background:#d64545;transform:rotate(-3deg)">⚠ CLEAR ≠ CLEAN</span>', f'<span class="v" style="background:#d64545;transform:rotate(-3deg);font-size:{c["vs"]}px">{c["v"]}</span>')
    open(f"{D}/cover/c.html","w").write(h)
    subprocess.run(["node", f"{S}/rc/cover/r.js", f"{D}/cover/c.html", f"{D}/portada.png"], check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{D}/portada.png","-q:v","3",f"{D}/portada.jpg"], check=True)
print("ok")
