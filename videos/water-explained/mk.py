#!/usr/bin/env python3
"""Make an episode's build.py from the approved Clear≠Clean generator + <dir>/cfg.py (dict C)."""
import json, os, re, sys
S = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(S, sys.argv[1])
ns = {}; exec(open(os.path.join(D, "cfg.py")).read(), ns); C = ns["C"]
s = open(os.path.join(S, "v2", "build.py")).read()

def r(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:100], s.count(a)); s = s.replace(a, b)

open(os.path.join(D, "lines.txt"), "w").write("\n".join(C["lines"]) + "\n")
a = s.index("SECTIONS = ["); b = s.index("]\n\n# ---------- schedule") + 1
s = s[:a] + "SECTIONS = " + C["sections"].strip() + s[b:]
r('HOOK_SRC = [("glass_pour", 1)]', "HOOK_SRC = " + repr(C["hook_src"]))
a = s.index("SEC_SRC = ["); b = s.index("\n", a)
s = s[:a] + "SEC_SRC = " + repr(C["sec_src"]) + s[b:]
r('CREDIT = "Pexels · Gizem Gökce"', f'CREDIT = "{C["credit"]}"')
r("<title>Clear Not Clean</title>", f"<title>{C['title']}</title>")
r("WATER EXPLAINED · <b>CLEAR ≠ CLEAN</b>", f"WATER EXPLAINED · <b>{C['tag']}</b>")
r('<span class="verdict" style="background:${{RED}};font-size:92px">CLEAN? 💧</span>', f'<span class="verdict" style="background:${{{{RED}}}};font-size:92px">{C["stamp"]}</span>')
r('add("hov", title("ht", ["", "1.7 BILLION", "people"]));', f'add("hov", title("ht", {json.dumps(C["hook_title"], ensure_ascii=False)}));')
r('<span class="sticker" style="font-size:44px">💧 <b id="hvn">0</b></span>', f'<span class="sticker" style="font-size:44px">{C["hl"]}</span>')
r('<span class="sticker" style="font-size:40px;background:${{YEL}}">🦠 <b>faecal</b> contamination</span>', f'<span class="sticker" style="font-size:40px;background:${{{{YEL}}}}">{C["hv"]}</span>')
r('<div class="who">WHO · 2022</div><div class="q">“Water like this can look perfectly clean.”</div>', f'<div class="who">{C["hq_who"]}</div><div class="q">“{C["hq"]}”</div>')
a = s.index("      {{ const o = {{ v: 0 }}"); b = s.index("\n", a)
s = s[:a] + C.get("counter", "") + s[b:]
r('margin-top:6px;transform:rotate(-3deg)">FACTS</div>', f'margin-top:6px;transform:rotate(-3deg)">{C.get("splash_word", "FACTS")}</div>')
r('<span class="sticker" style="font-size:46px">clear <b>≠ clean</b></span>', f'<span class="sticker" style="font-size:46px">{C["splash"]}</span>')
r('const SC = [["Looks clean", "✓", GREEN], ["Is clean", "?", RED], ["Tested for E. coli", "🧪", BLUE], ["Treated at home", "✓", GREEN]];', "const SC = " + C["sc"] + ";")
r('<span class="verdict" style="background:${{RED}};font-size:50px;text-decoration:line-through">CLEAR = CLEAN</span>', f'<span class="verdict" style="background:${{{{RED}}}};font-size:{C.get("ca_size", 50)}px;text-decoration:line-through">{C["ca"]}</span>')
r('<span class="verdict" style="background:${{GREEN}};font-size:44px">TEST · PROTECT · TREAT 💧</span>', f'<span class="verdict" style="background:${{{{GREEN}}}};font-size:{C.get("cw_size", 44)}px">{C["cw"]}</span>')
if "ctip" in C:
    r('<span class="sticker" style="font-size:38px">share it with <b>someone</b> 📲</span>', f'<span class="sticker" style="font-size:38px">{C["ctip"]}</span>')
wa, wb, wc = C["words"]
r('slam("#ca", W(5, "clear") - 0.1, -3);', f'slam("#ca", W(5, "{wa}") - 0.1, -3);')
r('slam("#cw", W(5, "test") - 0.1, 2);', f'slam("#cw", W(5, "{wb}") - 0.1, 2);')
r('pop("#ctip", W(5, "treat") + 0.4, {{ rotation: -2 }});', f'pop("#ctip", W(5, "{wc}") + 0.4, {{{{ rotation: -2 }}}});')
r('gPoint(420, 990, W(5, "clear"));', f'gPoint(420, 990, W(5, "{wa}"));')
r('gPoint(420, 1115, W(5, "test"));', f'gPoint(420, 1115, W(5, "{wb}"));')
r('WATER EXPLAINED: <span style="color:${{BLUE}}">CLEAR ≠ CLEAN</span>', f'WATER EXPLAINED: <span style="color:${{{{BLUE}}}}">{C["tag"]}</span>')
r('Has <span style="color:${{BLUE}}">your</span> water ever been tested? 💬', C["question"].replace("<span>", '<span style="color:${{BLUE}}">'))
r("Footage: Pexels (Gizem Gökce, Thirty Story, Bahri Gün, Nikolay Sobolev, Kelly, Najim Kurfi, Kashif Shah, Mikhail Nilov, Pavel Danilyuk) · Source: WHO drinking-water fact sheet", C["credits"])
a = s.index("      const KEY = /^("); b = s.index("\n", a)
s = s[:a] + "      const KEY = /^(" + C["key"] + ")$/i;" + s[b:]
r('json.dump({"id": "clear-not-clean"', f'json.dump({{"id": "{sys.argv[1]}"')
open(os.path.join(D, "build.py"), "w").write(s)
print("ok", sys.argv[1])
