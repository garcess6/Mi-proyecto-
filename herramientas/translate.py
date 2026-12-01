#!/usr/bin/env python3
"""Crea las versiones traducidas del sitio (sitio/fr/, sitio/es/) a partir de las páginas en inglés.

Las traducciones están en herramientas/<idioma>/*.json (inglés -> idioma).
Se ejecuta automáticamente al final de build_site.py.
Si un texto no tiene traducción, queda en inglés y se lista en pantalla.
"""
import os, re, json, glob, html
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
DOMAIN = 'https://www.aquacoreglobal.com'
ATTRS = ('placeholder', 'aria-label', 'alt', 'data-alt', 'title')
# Text that is correct in both languages (names, numbers, sources)
KEEP = re.compile(r'^(📷 Image.*|AquaCore.*|.*@.*|[A-Z]{2,}[ A-Za-z0-9·.,&/–-]*|.*\d{4}.*|Niger|Ghana|Giardia|Shigella|E\. coli|Vibrio cholerae|Salmonella typhi|Staphylococcus aureus|Cryptosporidium|Biofilm|Healthcare|Aquaculture|Agriculture|Solution|Menu|Contact|Cookies|Budget|Sources|Evidence Action|Katadyn Micropur.*|LifeStraw.*|PATH|Embrace Relief|charity: water.*|P&G Purifier of Water|GEMS Kenya, PLOS NTD|Akvopedia: PUR|Danville, CA 94526|252 Valley Creek Ln.*|Engineering for Change: Aquatabs|Helvetas / Swiss Cooperation|Burkina Faso · UEMOA|pH .*|\W*\d.*)$')


LANGS = ('fr', 'es')


def load(lang):
    d = {}
    for f in sorted(glob.glob(os.path.join(HERE, lang, '*.json'))):
        d.update(json.load(open(f, encoding='utf-8')))
    return d


class Rewriter(HTMLParser):
    def __init__(self, tr, missing, lang):
        super().__init__(convert_charrefs=True)
        self.tr, self.missing, self.lang, self.out, self.raw = tr, missing, lang, [], 0

    def t(self, text):
        core = text.strip()
        if core in self.tr:
            lead = text[:len(text) - len(text.lstrip())]
            trail = text[len(text.rstrip()):]
            fr = self.tr[core]
            if fr[:1] in '.,':
                lead = ''  # no space before a period or comma
            return lead + fr + trail
        if not core or not re.search('[A-Za-z]{2}', core):
            return text
        if not KEEP.match(core):
            self.missing.add(core)
        return text

    def fix_url(self, k, v):
        if k in ('href', 'src', 'data-src', 'action') and v:
            if v.startswith('/thank-you/'):
                return '/' + self.lang + v
            if not re.match(r'^(https?:|mailto:|tel:|#|/|data:)', v) and 'assets/' in v:
                return '../' + v
        return v

    def tag(self, tag, attrs, close):
        d = dict(attrs)
        changed = False
        new = []
        for k, v in attrs:
            nv = v
            if v is not None:
                if k in ATTRS:
                    nv = self.t(v)
                if tag == 'meta' and k == 'content' and (d.get('name') == 'description' or d.get('property') in ('og:title', 'og:description')):
                    nv = self.t(v)
                if tag == 'meta' and k == 'content' and d.get('property') == 'og:url':
                    nv = v.replace(DOMAIN + '/', DOMAIN + '/' + self.lang + '/', 1)
                if tag == 'link' and k == 'href' and d.get('rel') == 'canonical':
                    nv = v.replace(DOMAIN + '/', DOMAIN + '/' + self.lang + '/', 1)
                if tag == 'html' and k == 'lang':
                    nv = self.lang
                nv = self.fix_url(k, nv)
            changed |= nv != v
            new.append((k, nv))
        if not changed:
            self.out.append(self.get_starttag_text())
        else:
            a = ''.join(f' {k}' if v is None else f' {k}="{html.escape(v, quote=True)}"' for k, v in new)
            self.out.append(f'<{tag}{a}{" /" if close else ""}>')

    def handle_starttag(self, tag, attrs):
        self.tag(tag, attrs, False)
        if tag in ('script', 'style'):
            self.raw += 1

    def handle_startendtag(self, tag, attrs):
        self.tag(tag, attrs, True)

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.raw -= 1
        self.out.append(f'</{tag}>')

    def handle_data(self, data):
        if self.raw:
            self.out.append(data)
        else:
            self.out.append(html.escape(self.t(data), quote=False))

    def handle_comment(self, data):
        self.out.append(f'<!--{data}-->')

    def handle_decl(self, decl):
        self.out.append(f'<!{decl}>')


def build(out_dir, lang='fr'):
    tr = load(lang)
    missing = set()
    skip = tuple(os.path.join(out_dir, l) for l in LANGS)
    dst_root = os.path.join(out_dir, lang)
    count = 0
    for dp, dirs, files in os.walk(out_dir):
        if dp.startswith(skip):
            continue
        for f in files:
            if not f.endswith('.html') or f == '404.html':
                continue
            src_path = os.path.join(dp, f)
            rel = os.path.relpath(src_path, out_dir)
            src = open(src_path, encoding='utf-8').read()
            title = re.search('<title>(.*?)</title>', src).group(1)
            r = Rewriter(tr, missing, lang)
            r.feed(src)
            r.close()
            res = ''.join(r.out)
            # page title
            res = res.replace(f'<title>{html.escape(title, quote=False)}</title>', f'<title>{html.escape(tr.get(title, title), quote=False)}</title>', 1)
            # language switcher: mark this language as active
            def sw(m):
                block = m.group(0).replace(' class="on"', '')
                return block.replace(f' hreflang="{lang}">', f' class="on" hreflang="{lang}">', 1)
            res = re.sub(r'<div class="lang"[^>]*>.*?</div>', sw, res, count=1, flags=re.S)
            # English-only structured data is dropped on translated pages
            res = re.sub(r'<script type="application/ld\+json">.*?</script>', '', res, flags=re.S)
            dst = os.path.join(dst_root, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            open(dst, 'w', encoding='utf-8').write(res)
            count += 1
    print(f'Built {count} {lang} pages into {dst_root}')
    if missing:
        print(f'{len(missing)} texts without {lang} translation (left in English):')
        for m in sorted(missing):
            print('  -', m[:110])


if __name__ == '__main__':
    for l in LANGS:
        build(os.path.join(os.path.dirname(HERE), 'sitio'), l)
