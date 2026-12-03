#!/usr/bin/env python3
"""Genera el sitio estático de AquaCore en la carpeta sitio/.

Uso:  python3 herramientas/build_site.py
La portada se toma de propuesta-3/index.html; las demás páginas se definen aquí.
Las URLs coinciden con las del sitio anterior (Zyro) para no perder posicionamiento.
"""
import os, re, shutil, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'sitio')
SRC = open(os.path.join(ROOT, 'propuesta-3', 'index.html'), encoding='utf-8').read()
DOMAIN = 'https://www.aquacoreglobal.com'

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
DROP = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5S5 10.5 5 15a7 7 0 0014 0c0-4.5-7-12.5-7-12.5z"/></svg>'

NAV = [
    ('solutions', 'Solutions'),
    ('for-ngos', 'For NGOs'),
    ('for-governments', 'For Governments'),
    ('a-solvable-crisis', 'The Crisis'),
    ('technology', 'Technology'),
    ('compare', 'Compare'),
    ('partnership-programs', 'Partnerships'),
    ('q-and-a', 'Q&amp;A'),
]

# ---------------------------------------------------------------- CSS
css = SRC[SRC.index('<style>') + 7:SRC.index('</style>')]
css += r'''
/* ===== multi-page additions ===== */
.lang{display:flex;gap:2px;font-family:var(--mono);font-size:.72rem;margin-left:auto;margin-right:14px}
.lang a{padding:6px 8px;color:#aeb6b8;border:1px solid transparent}
.lang a.on{color:var(--cyan);border-color:var(--line)}
.lang a:hover{color:var(--white)}
@media (max-width:1080px){.lang{margin-right:6px}}
@media (max-width:1180px) and (min-width:1081px){.nav .btn{display:none}}
@media (min-width:1281px){.menu{gap:18px}}
@media (max-width:1280px) and (min-width:1081px){.menu{gap:16px}.menu a{font-size:.72rem}.nav .btn{padding:10px 14px;font-size:.75rem}}
.nav:not(.solid){background:linear-gradient(180deg,rgba(11,14,15,.75),rgba(11,14,15,0))}
.sec{padding:120px 0;position:relative}
.s-paper{background:var(--paper);color:var(--ink)}
.s-paper .tag{color:var(--muted-2)}
.s-paper .lede{color:#3c4447}
.s-paper .lede b{color:var(--ink)}
.s-dark2{background:var(--ink-2);border-block:1px solid var(--line)}
.s-cyan{background:var(--cyan);color:var(--ink)}
.s-cyan .tag{color:var(--ink)}.s-cyan .tag::before{background:var(--ink)}
.s-cyan .lede{color:#073a46}
.phero{min-height:80vh;min-height:80svh;display:flex;align-items:flex-end;padding:150px 0 90px;overflow:hidden}
.phero .ph{position:absolute;inset:0}
.phero .ph::before{content:"";position:absolute;inset:0;z-index:2;background:linear-gradient(90deg,rgba(11,14,15,.96) 0%,rgba(11,14,15,.85) 42%,rgba(11,14,15,.35) 72%,rgba(11,14,15,.1) 100%),linear-gradient(0deg,var(--ink) 0%,transparent 45%)}
.phero .wrap{position:relative;z-index:3}
.phero h1{font-stretch:62%;font-weight:900;text-transform:uppercase;font-size:clamp(3rem,8.4vw,7.6rem);line-height:.86;letter-spacing:-.01em;margin-top:18px;max-width:1050px}
.phero h1 .c{color:var(--cyan)}.phero h1 .r{color:var(--red)}
.phero .lede{margin-top:26px;font-size:1.18rem;max-width:660px}
.phero .ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}
.phero.short{min-height:auto;padding:170px 0 70px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.grid2>*{min-width:0}
.grid2.top{align-items:start}
.grid2 .ph{aspect-ratio:4/3}
.bigstats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);margin-top:50px}
.bigstats div{background:var(--ink);padding:30px 26px}
.bigstats b{display:block;font-stretch:66%;font-weight:900;font-size:clamp(2.4rem,4vw,3.4rem);line-height:.95;color:var(--cyan)}
.bigstats span{display:block;margin-top:10px;font-size:.92rem;color:#c5cccd}
.s-paper .bigstats{background:var(--line-d);border-color:var(--line-d)}
.s-paper .bigstats div{background:var(--paper)}
.s-paper .bigstats b{color:var(--ink)}
.s-paper .bigstats span{color:#4a5356}
.list-check{list-style:none;display:grid;gap:12px;margin-top:26px}
.list-check li{display:flex;gap:12px;font-size:1.02rem}
.list-check li::before{content:"✓";flex:none;width:24px;height:24px;display:grid;place-items:center;background:var(--cyan);color:var(--ink);font-weight:900;font-size:.8rem}
.s-paper .list-check li::before{background:var(--ink);color:var(--cyan)}
.steps4{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);margin-top:50px}
.steps4 div{background:var(--ink);padding:30px 26px}
.steps4 .k{font-stretch:62%;font-weight:900;font-size:3.4rem;line-height:.85;color:var(--cyan)}
.steps4 h3{font-stretch:78%;font-weight:850;text-transform:uppercase;font-size:1.25rem;margin:16px 0 8px}
.steps4 p{color:#aeb6b8;font-size:.92rem}
.s-paper .steps4{background:var(--line-d);border-color:var(--line-d)}
.s-paper .steps4 div{background:var(--paper)}
.s-paper .steps4 .k{color:var(--red)}
.s-paper .steps4 p{color:#4a5356}
.cards3{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border:1px solid var(--line);margin-top:50px}
.cards3>div{background:var(--ink);padding:32px 28px}
.cards3 .t{font-family:var(--mono);font-size:.72rem;text-transform:uppercase;letter-spacing:.06em;color:var(--cyan)}
.cards3 h3{font-stretch:72%;font-weight:850;text-transform:uppercase;font-size:1.7rem;line-height:1;margin:12px 0 14px}
.cards3 p{color:#c5cccd;font-size:.95rem}
.cards3 ul{list-style:none;margin-top:14px;display:grid;gap:8px}
.cards3 li{font-size:.92rem;color:#c5cccd;padding-left:18px;position:relative}
.cards3 li::before{content:"";position:absolute;left:0;top:.55em;width:8px;height:8px;background:var(--cyan)}
.cards3 .more{display:inline-flex;align-items:center;gap:8px;margin-top:18px;font-family:var(--mono);font-size:.75rem;text-transform:uppercase;color:var(--cyan)}
.cards3 .more svg{width:14px;height:14px}
.cards2{grid-template-columns:repeat(2,1fr)}
.cards4{grid-template-columns:repeat(4,1fr)}
.cta-band{padding:110px 0}
.cta-band .wrap{display:flex;justify-content:space-between;align-items:end;gap:40px;flex-wrap:wrap}
.cta-band .h2{margin:14px 0 0}
.cta-band .btns{display:flex;gap:12px;flex-wrap:wrap}
.video{position:relative;aspect-ratio:16/9;background:#000;cursor:pointer;overflow:hidden}
.video img{width:100%;height:100%;object-fit:cover;opacity:.75;transition:opacity .3s,transform .5s}
.video:hover img{opacity:.9;transform:scale(1.03)}
.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.video .play{position:absolute;inset:0;margin:auto;width:86px;height:86px;background:var(--cyan);color:var(--ink);display:grid;place-items:center;clip-path:polygon(0 0,100% 0,100% 75%,75% 100%,0 100%)}
.video .play svg{width:30px;height:30px;margin-left:4px}
.spec{border-top:2px solid var(--white)}
.spec div{display:grid;grid-template-columns:200px 1fr;gap:20px;padding:16px 0;border-bottom:1px solid var(--line)}
.spec b{font-family:var(--mono);font-size:.75rem;text-transform:uppercase;color:var(--muted);padding-top:3px}
.faq-tools{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:40px 0 20px}
.faq-tools button{padding:10px 14px;background:var(--ink-3);border:1px solid var(--line);cursor:pointer;font-family:var(--mono);font-size:.75rem;text-transform:uppercase;transition:all .2s}
.faq-tools button:hover,.faq-tools button.on{background:var(--cyan);color:var(--ink);border-color:var(--cyan)}
.faq-search{width:100%;font:inherit;background:var(--ink-3);border:1px solid var(--line);color:var(--white);padding:15px 16px;margin-bottom:10px}
.faq-search:focus{outline:0;border-color:var(--cyan)}
.qa .cat{display:block;font-family:var(--mono);font-size:.66rem;text-transform:uppercase;letter-spacing:.06em;color:var(--cyan);margin-bottom:6px;font-weight:400}
.qa[hidden]{display:none}
/* guides */
.guide{max-width:860px}
.gstrip{padding:70px 0}.gstrip .lede{margin-top:16px;font-size:1.2rem;max-width:820px}.gstrip a{color:var(--cyan);text-decoration:underline}
.guide h2{font-stretch:78%;font-weight:850;text-transform:uppercase;font-size:1.6rem;line-height:1.05;margin:48px 0 14px}
.guide h3{font-weight:700;font-size:1.15rem;margin:30px 0 8px;color:var(--white)}
.guide p,.guide li{color:#c5cccd;margin:10px 0;font-size:1.05rem}
.guide ul,.guide ol{padding-left:22px}
.guide a{color:var(--cyan);text-decoration:underline}
.guide .note{font-size:.85rem;color:var(--muted);margin-top:28px}
.guide .tbl{overflow-x:auto;margin:22px 0}
.guide table{width:100%;border-collapse:collapse;font-size:.95rem;min-width:540px}
.guide th,.guide td{border:1px solid var(--line);padding:12px 14px;text-align:left;vertical-align:top}
.guide th{font-family:var(--mono);font-size:.72rem;text-transform:uppercase;letter-spacing:.06em;color:var(--cyan);background:var(--ink-2)}
.guide td{color:#c5cccd;background:var(--ink)}.guide td:first-child{color:var(--white);font-weight:600;background:var(--ink-2)}
.guide .src{border-top:1px solid var(--line);margin-top:52px;padding-top:22px}
.guide .src h3{font-family:var(--mono);font-size:.72rem;text-transform:uppercase;letter-spacing:.08em;margin:0 0 10px}
.guide .src li{font-size:.85rem}
.legal{max-width:840px}
.legal h2{font-stretch:78%;font-weight:850;text-transform:uppercase;font-size:1.5rem;margin:44px 0 12px}
.legal p,.legal li{color:#c5cccd;margin:10px 0}
.legal ul{padding-left:20px}
.legal a{color:var(--cyan);text-decoration:underline}
.draft{font-family:var(--mono);font-size:.75rem;padding:12px 14px;border:1px dashed var(--amber);color:var(--amber);margin-bottom:30px}
.foot-cols{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:40px}
.foot-cols h4{font-family:var(--mono);font-size:.72rem;text-transform:uppercase;letter-spacing:.08em;color:var(--white);margin-bottom:14px;font-weight:600}
.foot-cols a.logo{display:flex;padding:0}
.foot-cols a,.foot-cols span{display:block;color:var(--muted);font-size:.92rem;padding:4px 0;transition:color .2s}
.foot-cols a:hover{color:var(--cyan)}
.sources{padding:60px 0 0;border-top:1px solid var(--line);margin-top:60px}
@media (max-width:1080px){
  .grid2,.foot-cols{grid-template-columns:1fr 1fr}
  .grid2{grid-template-columns:1fr;gap:40px}
  .bigstats,.steps4,.cards4{grid-template-columns:1fr 1fr}
  .cards3{grid-template-columns:1fr 1fr}
}
@media (max-width:620px){
  .sec,.cta-band{padding:90px 0}
  .phero{padding:120px 0 60px}
  .phero.short{padding:130px 0 50px}
  .bigstats,.steps4,.cards3,.cards4,.cards2,.foot-cols{grid-template-columns:1fr}
  .spec div{grid-template-columns:1fr;gap:4px}
}
'''

# ---------------------------------------------------------------- JS
JS = r'''
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const LG=document.documentElement.lang,FR=LG==='fr',ES=LG==='es',LOC=FR?'fr-FR':ES?'es-ES':'en-US';
const L=(en,fr,es)=>FR?fr:ES?es:en;
/* images */
$$('.ph[data-src]').forEach(f=>{const i=new Image();i.alt=f.dataset.alt||'';i.decoding='async';i.onload=()=>{f.prepend(i);f.classList.add('has-img')};i.src=f.dataset.src});
/* nav */
const nav=$('#nav');
addEventListener('scroll',()=>{nav&&nav.classList.toggle('solid',scrollY>40)},{passive:true});
$('#burger')&&($('#burger').onclick=()=>$('#menu').classList.toggle('open'));
/* reveal + counters */
const fmt=(v,d)=>d?v.toLocaleString(LOC,{minimumFractionDigits:d,maximumFractionDigits:d}):Math.round(v).toLocaleString(LOC);
function count(el){const e=+el.dataset.n,d=+(el.dataset.d||0),t0=performance.now();(function f(n){const p=Math.min((n-t0)/1500,1);el.textContent=fmt(e*(1-Math.pow(1-p,4)),d);if(p<1)requestAnimationFrame(f)})(t0)}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;t.classList.add('in');t.querySelectorAll('[data-n]').forEach(count);if(t.id==='race')t.classList.add('go');io.unobserve(t)}),{threshold:.15});
$$('.rv,.statbar').forEach(el=>io.observe(el));
/* budget calculator */
const bud=$('#bud'),mon=$('#mon');
if(bud&&mon){
  const TPP=5; /* tablets per person per month: 125 L / 25 L */
  const d1=x=>x.toLocaleString(LOC,{minimumFractionDigits:1,maximumFractionDigits:1});
  const short=n=>n>=1e9?d1(n/1e9)+L('B',' Md',' mil M'):n>=1e6?d1(n/1e6)+L('M',' M',' M'):n>=1e4?Math.round(n/1e3)+L('K',' k',' mil'):Math.round(n).toLocaleString(LOC);
  const fit=()=>{bud.style.width=Math.max(1.3,bud.value.length*.88+.35)+'ch'};
  const calc=()=>{const t=+bud.value.replace(/[^0-9]/g,'')||0,m=+mon.value,tabs=t*1e6;
    $('#monOut').textContent=m+L(m>1?' months':' month',' mois',m>1?' meses':' mes');
    $('#oPeople').textContent=Math.floor(tabs/(TPP*m)).toLocaleString(LOC);
    $('#oTabs').textContent=short(tabs);$('#oLit').textContent=short(tabs*25);
    $$('#quick button').forEach(x=>x.classList.toggle('on',+x.dataset.v===t));
    const w=$('#budMin');if(w){w.hidden=!(t>0&&t<8);w.textContent=L('Below the minimum order of 8 tonnes. Contact us to discuss your options.','En dessous de la commande minimale de 8 tonnes. Contactez-nous pour étudier vos options.','Por debajo del pedido mínimo de 8 toneladas. Contáctenos para estudiar sus opciones.')}
    fit()};
  bud.addEventListener('input',()=>{bud.value=bud.value.replace(/[^0-9]/g,'').slice(0,5);calc()});
  mon.oninput=calc;$$('#quick button').forEach(x=>x.onclick=()=>{bud.value=x.dataset.v;calc()});calc();
}
/* accordion */
$$('.qa button').forEach(b=>b.onclick=()=>{const q=b.parentElement,o=q.classList.contains('open');q.parentElement.querySelectorAll('.qa').forEach(x=>x.classList.remove('open'));if(!o)q.classList.add('open')});
/* faq filters */
const fq=$('#faqSearch');
if(fq){let cat='All';const apply=()=>{const t=fq.value.trim().toLowerCase();$$('#faqList .qa').forEach(q=>{q.hidden=!((cat==='All'||q.dataset.cat===cat)&&(!t||q.textContent.toLowerCase().includes(t)))})};
  $$('#faqCats button').forEach(b=>b.onclick=()=>{cat=b.dataset.c;$$('#faqCats button').forEach(x=>x.classList.toggle('on',x===b));apply()});fq.oninput=apply}
/* video */
$$('.video[data-yt]').forEach(v=>v.onclick=()=>{v.innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${v.dataset.yt}?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="AquaCore technology video"></iframe>`;v.onclick=null});
/* inquiry form -> Netlify Forms (arrives by email, no mail app needed) */
const form=$('#form');
if(form)form.addEventListener('submit',async e=>{
  e.preventDefault();
  const s=$('#sent'),btn=form.querySelector('button[type=submit]');
  if(btn){btn.disabled=true;btn.style.opacity=.6}
  try{
    const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(form)).toString()});
    if(!r.ok)throw new Error(r.status);
    form.reset();
    if(s){s.textContent=L('✓ Thank you — your inquiry has been sent. Our team will reply within 2 business days.','✓ Merci — votre demande a bien été envoyée. Notre équipe vous répondra sous 2 jours ouvrés.','✓ Gracias — su solicitud ha sido enviada. Nuestro equipo le responderá en un plazo de 2 días hábiles.');s.style.display='block'}
  }catch(err){
    if(s){s.innerHTML=L('Sorry, something went wrong. Please email us at ','Désolé, une erreur est survenue. Écrivez-nous à ','Lo sentimos, se ha producido un error. Escríbanos a ')+'<a href="mailto:info@aquacoreglobal.com" style="text-decoration:underline">info@aquacoreglobal.com</a>.';s.style.display='block'}
  }finally{if(btn){btn.disabled=false;btn.style.opacity=1}}
});
$$('.yr').forEach(y=>y.textContent=new Date().getFullYear());
'''

# ---------------------------------------------------------------- templates
import hashlib
VER = hashlib.md5((css + JS).encode()).hexdigest()[:8]

# ---------------------------------------------------------------- structured data (schema.org)
import json
CRUMB = {slug: html.unescape(label) for slug, label in NAV}
CRUMB['partnership-inquiry'] = 'Partnership inquiry'
CRUMB['guides'] = 'Guides'
CRUMB['projects'] = 'Projects'

def ld(path, R):
    """JSON-LD for Google: Organization + WebSite on the home page, breadcrumbs on section pages.
    translate.py adapts URLs and names for /fr/ and /es/."""
    if path == '' and R != '/':  # home page (not the 404)
        data = {'@context': 'https://schema.org', '@graph': [
            {'@type': 'Organization', '@id': DOMAIN + '/#organization',
             'name': 'AquaCore Global Technologies LLC', 'alternateName': 'AquaCore',
             'url': DOMAIN + '/', 'logo': DOMAIN + '/assets/logo.png',
             'sameAs': ['https://www.instagram.com/aquacoreglobal/', 'https://www.tiktok.com/@aquacoreglobal'], 'image': DOMAIN + '/assets/img/01-hero.jpg',
             'description': 'Chlorine dioxide water treatment tablets for NGOs and governments. 1 tablet treats 25 liters in 30 minutes.',
             'email': 'info@aquacoreglobal.com', 'telephone': '+1-786-913-1919',
             'address': {'@type': 'PostalAddress', 'addressLocality': 'Danville', 'addressRegion': 'CA', 'addressCountry': 'US'},
             'contactPoint': {'@type': 'ContactPoint', 'contactType': 'sales', 'email': 'info@aquacoreglobal.com',
                              'telephone': '+1-786-913-1919', 'availableLanguage': ['English', 'French', 'Spanish']}},
            {'@type': 'WebSite', '@id': DOMAIN + '/#website', 'url': DOMAIN + '/', 'name': 'AquaCore',
             'inLanguage': 'en', 'publisher': {'@id': DOMAIN + '/#organization'}},
        ]}
    elif path in ARTICLE_BY_SLUG:
        g = ARTICLE_BY_SLUG[path]
        url = DOMAIN + '/' + path + '/'
        crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': DOMAIN + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': PARENT_LABEL[g['parent']], 'item': DOMAIN + '/' + g['parent'] + '/'},
            {'@type': 'ListItem', 'position': 3, 'name': g['label'], 'item': url},
        ]}
        art = {'@context': 'https://schema.org', '@type': 'Article', 'headline': g['title'], 'description': g['desc'],
               'url': url, 'mainEntityOfPage': url, 'inLanguage': 'en', 'image': DOMAIN + '/assets/img/' + g.get('img', '01-hero.jpg'),
               'datePublished': '2026-12-02', 'dateModified': '2026-12-02',
               'author': {'@type': 'Organization', 'name': 'AquaCore Global Technologies LLC', 'url': DOMAIN + '/'},
               'publisher': {'@type': 'Organization', 'name': 'AquaCore Global Technologies LLC', 'logo': {'@type': 'ImageObject', 'url': DOMAIN + '/assets/logo.png'}}}
        return ''.join('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>\n' for d in (crumbs, art))
    elif path in CRUMB:
        data = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': DOMAIN + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': CRUMB[path], 'item': DOMAIN + '/' + path + '/'},
        ]}
    else:
        return ''
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>\n'

def head(title, desc, path, R):
    url = DOMAIN + '/' + (path + '/' if path else '')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="fr" href="{DOMAIN}/fr/{path + "/" if path else ""}">
<link rel="alternate" hreflang="es" href="{DOMAIN}/es/{path + "/" if path else ""}">
<link rel="alternate" hreflang="x-default" href="{url}">
{'<meta name="robots" content="noindex">' if path == 'thank-you' else ''}
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/img/01-hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..900&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/style.css?v={VER}">
{ld(path, R)}</head>
<body>
'''

def header(active, R):
    items = ''.join(
        f'<li><a href="{R}{slug}/"{" class=\"on\"" if slug == active else ""}>{label}</a></li>'
        for slug, label in NAV)
    return f'''<header class="nav" id="nav">
  <div class="wrap">
    <a href="{R or './'}" class="logo" aria-label="AquaCore home"><i>{DROP}</i>AquaCore</a>
    <ul class="menu" id="menu">{items}</ul>
    <div class="lang" data-slug="{active}"><a href="/{active + "/" if active else ""}" class="on" hreflang="en">EN</a><a href="/fr/{active + "/" if active else ""}" hreflang="fr">FR</a><a href="/es/{active + "/" if active else ""}" hreflang="es">ES</a></div>
    <a href="{R}partnership-inquiry/" class="btn btn-cyan">Partner with us</a>
    <button class="burger" id="burger" aria-label="Menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button>
  </div>
</header>
'''

def footer(R, extra=''):
    cols = ''.join(f'<a href="{R}{s}/">{l}</a>' for s, l in NAV)
    return f'''<footer>
  <div class="wrap">
    <div class="foot-cols">
      <div>
        <a href="{R or './'}" class="logo"><i>{DROP}</i>AquaCore</a>
        <p style="color:var(--muted);margin-top:14px;max-width:320px;font-size:.92rem">AquaCore Global Technologies LLC. Chlorine dioxide water treatment for NGOs, governments and public programs.</p>
      </div>
      <div><h4>Explore</h4>{cols}<a href="{R}guides/">Guides</a><a href="{R}projects/">Projects</a></div>
      <div><h4>Contact</h4><a href="mailto:info@aquacoreglobal.com">info@aquacoreglobal.com</a><a href="tel:+17869131919">+1 (786) 913-1919</a><span>Danville, California<br>USA</span></div>
      <div><h4>Company</h4><a href="{R}partnership-inquiry/">Partnership inquiry</a><a href="{R}terms-and-conditions/">Terms &amp; conditions</a><a href="{R}privacy-policy/">Privacy policy</a></div>
    </div>
    {extra}
    <div class="foot-b"><span>© <span class="yr"></span> AquaCore Global Technologies LLC</span><span>Aligned with UN SDG 6 · Clean water &amp; sanitation</span></div>
  </div>
</footer>
<script src="{R}assets/main.js?v={VER}"></script>
</body>
</html>
'''

ILLUSTRATIVE = {'06-flood.jpg'}  # generated images that could be mistaken for project photos

def phero(R, img, tag, h1, lede, ctas='', alt=''):
    cap = '<figcaption>Illustrative image</figcaption>' if img in ILLUSTRATIVE else ''
    imgfig = f'<figure class="ph" data-src="{R}assets/img/{img}" data-alt="{alt}">{cap}</figure>' if img else ''
    cls = 'phero' if img else 'phero short'
    return f'''<section class="{cls}">
  {imgfig}
  <div class="wrap">
    <span class="tag rv">{tag}</span>
    <h1 class="rv">{h1}</h1>
    <p class="lede rv d1">{lede}</p>
    {f'<div class="ctas rv d2">{ctas}</div>' if ctas else ''}
  </div>
</section>
'''

def btn(R, href, label, kind='cyan'):
    return f'<a href="{R}{href}" class="btn btn-{kind}">{label} {ARROW}</a>'

def cta_band(R, h, sub='Tell us where, how many people and what water you are dealing with.'):
    return f'''<section class="cta-band s-cyan">
  <div class="wrap">
    <div><span class="tag rv">Next step</span><h2 class="h2 rv">{h}</h2><p class="lede rv d1">{sub}</p></div>
    <div class="btns rv d2">{btn(R, 'partnership-inquiry/', 'Start a partnership', 'ink')}</div>
  </div>
</section>
'''

LABS = '''<div class="labs rv">
  <div class="lab"><span class="org">Centre Pasteur du Cameroun · 2012</span><b>Real river &amp; lake water → zero bacterial growth.</b><p>Requested by the Ministry of Health. Heavily contaminated water with Salmonella showed no culture after treatment; Vibrio cholerae added to well water was not recovered.</p></div>
  <div class="lab"><span class="org">LANSPEX · National Public Health Lab, Niger · 2017</span><b>99.9% kill of cholera, typhoid, Shigella, E. coli &amp; Staph.</b><p>20 minutes of contact, pH 5 to 9, at 30–40 °C. Active content verified at 10.9% chlorine dioxide.</p></div>
  <div class="lab"><span class="org">LANSPEX · Niger · 2017</span><b>All germs from a contaminated well destroyed from 0.75 mg/L.</b><p>Bacteria, yeasts and molds — 20 minutes, 20–40 °C, pH 5 to 10.</p></div>
  <div class="lab"><span class="org">LABOCEL · Central Veterinary Lab, Niger · 2017</span><b>Surfaces, air &amp; equipment: no contamination.</b><p>No bacterial, fungal or viral contamination observed on cell cultures after disinfection.</p></div>
  <div class="lab"><span class="org">LNSP · National Public Health Lab, Burkina Faso · 2015</span><b>Quality control passed.</b><p>Independent verification of active content.</p></div>
  <p class="fine">Full reports available to partners on request.</p>
</div>'''

FIELD = '''<div class="deploy">
  <div><span>Niger · 2018</span><b><a href="../niger-flood-response-gaya-2018/">Islamic Relief flood response →</a></b><p>291 households, supervised by the departmental Directorate of Hydraulics &amp; Sanitation.</p></div>
  <div><span>Niger · 2019</span><b><a href="../helvetas-kalgo-niger-2019/">Helvetas / Swiss Cooperation →</a></b><p>10,000 tablets distributed in the Dosso region.</p></div>
  <div><span>Senegal</span><b>Community programs</b><p>With national hygiene services, women's groups and neighborhood delegates.</p></div>
</div>
<div class="approvals"><span class="lbl">Previously authorized in</span><i>Niger</i><i>Burkina Faso</i><i>Senegal</i><i>Ghana</i></div>'''

BUDGET = SRC[SRC.index('<!-- BUDGET -->'):SRC.index('<!-- HOW -->')].replace('href="partnership-inquiry/"', 'href="../partnership-inquiry/"')
H2H = SRC[SRC.index('<!-- VS AQUATABS -->'):SRC.index('<!-- LANDSCAPE -->')]
BLIND = SRC[SRC.index('<!-- BLIND SPOT -->'):SRC.index('<!-- VS AQUATABS -->')]
COMPARE = SRC[SRC.index('<!-- LANDSCAPE -->'):SRC.index('<!-- BUDGET -->')]

def steps4(items):
    return '<div class="steps4">' + ''.join(
        f'<div class="rv{" d"+str(i) if i else ""}"><span class="k">0{i+1}</span><h3>{h}</h3><p>{p}</p></div>'
        for i, (h, p) in enumerate(items)) + '</div>'

def cards(items, cls='cards3'):
    out = f'<div class="cards3 {cls}">'
    for i, it in enumerate(items):
        t, h, p = it[0], it[1], it[2]
        lis = ''.join(f'<li>{x}</li>' for x in (it[3] if len(it) > 3 else []))
        more = f'<a class="more" href="{it[4][0]}">{it[4][1]} {ARROW}</a>' if len(it) > 4 else ''
        out += f'<div class="rv{" d"+str(i%3) if i%3 else ""}"><span class="t">{t}</span><h3>{h}</h3><p>{p}</p>{"<ul>"+lis+"</ul>" if lis else ""}{more}</div>'
    return out + '</div>'

# ---------------------------------------------------------------- pages
pages = {}

# HOME --------------------------------------------------------------
main = SRC[SRC.index('<main id="top">'):SRC.index('</main>') + 7]
main = main.replace('data-src="img/', 'data-src="assets/img/')
# keyword line above the slogan (for Google)
main = main.replace('<h1 class="rv">Safe water<br>', '<span class="tag rv">Chlorine dioxide water purification tablets</span>\n    <h1 class="rv">Safe water<br>', 1)
main = main.replace('href="#cta"', 'href="partnership-inquiry/"')
main = main.replace('<b>Islamic Relief flood response</b>', '<b><a href="niger-flood-response-gaya-2018/">Islamic Relief flood response →</a></b>', 1)
main = main.replace('<b>Helvetas / Swiss Cooperation</b>', '<b><a href="helvetas-kalgo-niger-2019/">Helvetas / Swiss Cooperation →</a></b>', 1)
# link "who" cards to sub pages
main = main.replace('<span class="t">International NGOs</span>', '<span class="t"><a href="for-ngos/">International NGOs →</a></span>')
main = main.replace('<span class="t">Governments</span>', '<span class="t"><a href="for-governments/">Governments →</a></span>')
for t in ['Emergency response', 'Health systems', 'Agriculture', 'Aquaculture']:
    main = main.replace(f'<span class="t">{t}</span>', f'<span class="t"><a href="solutions/">{t} →</a></span>')
main = main.replace('<a href="#cta" class="btn btn-ink rv d3">', '<a href="partnership-inquiry/" class="btn btn-ink rv d3">')
refs = SRC[SRC.index('<ol class="refs">'):SRC.index('</ol>') + 5]
pages[''] = dict(
    title='AquaCore Global | Water Purification Tablets Manufacturer – Chlorine Dioxide',
    desc='Chlorine dioxide water purification tablets for NGOs and governments. 1 tablet = 25 L of safe water in 30 minutes. Lab-tested, field-proven in West Africa. Bulk orders from 8 tonnes.',
    body=main,
    extra=f'<div class="sources"><h4 style="font-family:var(--mono);font-size:.72rem;text-transform:uppercase;letter-spacing:.08em;margin-bottom:14px">Sources</h4>{refs}</div>')

# FOR NGOS -----------------------------------------------------------
def ngos(R):
    return phero(R, '06-flood.jpg', 'Water purification tablets for NGOs &amp; WASH programs',
        'Impact your donors<br>can <span class="c">measure.</span>',
        'Safe drinking water from <b>≈ €0.50 per person per month</b> in total program cost, deployable in days, with a cost-per-beneficiary you can put in a proposal. Built for donor-funded WASH programs and country-level deployment.',
        btn(R, 'partnership-inquiry/', 'Schedule a technical discussion') + f'<a href="#evidence" class="btn btn-ghost">See the evidence</a>',
        'Mother and son carrying jerrycans through floodwater') + f'''
<section class="sec s-paper">
  <div class="wrap">
    <span class="tag red rv">The operational reality</span>
    <h2 class="h2 rv">More people.<br><span class="r">Less money.</span><br>Full accountability.</h2>
    <p class="lede rv d1">Humanitarian WASH was only 37% funded in 2024, with a further drop of around 50% estimated for 2025. NGOs are asked to show impact, cost transparency and donor accountability — in regions where infrastructure is broken or missing.</p>
    <div class="pains">
      <div class="pain rv"><div class="n">37%</div><h3>Funded.</h3><p>Every euro now has to reach more people, faster.</p></div>
      <div class="pain rv d1"><div class="n">1 in 4</div><h3>Handpumps broken.</h3><p>Infrastructure alone can't guarantee safe water today.</p></div>
      <div class="pain rv d2"><div class="n">#2</div><h3>Cause of severe infant diarrhea.</h3><p>Cryptosporidium — tolerant to chlorine — in African study sites.</p></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <span class="tag rv">Predictable cost-per-beneficiary</span>
    <h2 class="h2 rv">One number for<br>every <span class="c">proposal.</span></h2>
    <p class="lede rv d1">Tablets needed = people × liters per person ÷ 25 — 5 tablets per person per month at 125 L. Indicative program cost, including product, transport and distribution. Quotation on request.</p>
    <div class="bigstats">
      <div class="rv"><b>€0.50</b><span>per person / month</span></div>
      <div class="rv d1"><b>€6</b><span>per person / year</span></div>
      <div class="rv d2"><b>€6K</b><span>per 1,000 people / year</span></div>
      <div class="rv d3"><b>4–6</b><span>tablets per person / month (100–150 L)</span></div>
    </div>
  </div>
</section>
{BUDGET.replace('class="budget"','class="budget s-dark2"')}
<section class="sec" id="evidence">
  <div class="wrap">
    <span class="tag rv">Validated for field conditions</span>
    <h2 class="h2 rv">Evidence your<br><span class="c">technical team</span> will accept.</h2>
    <div class="ev-grid">{LABS}<div class="field rv d1">{FIELD}</div></div>
  </div>
</section>
<section class="sec s-paper">
  <div class="wrap">
    <span class="tag rv">Structured for large-scale implementation</span>
    <h2 class="h2 rv">Aligned with<br>WASH frameworks.</h2>
    <div class="grid2 top">
      <ul class="list-check rv"><li>Suitable for donor-funded programs and donor reporting</li><li>Country-level supply and regional rollout</li><li>Institutional coordination with ministries and hygiene services</li><li>Field integration with community sensitization</li><li>No infrastructure, power or technical expertise needed</li></ul>
      <ul class="list-check rv d1"><li>Bulk container supply + logistics to destination</li><li>You manage last-mile distribution and sensitization</li><li>Full technical documentation and lab reports</li><li>2-year shelf life — pre-position for emergencies</li><li>Aligned with UN Sustainable Development Goal 6</li></ul>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <span class="tag rv">Partnership &amp; implementation pathway</span>
    <h2 class="h2 rv">From review<br>to <span class="c">regional scale.</span></h2>
    {steps4([('Technical review','Lab documentation, water sources and program objectives.'),('Feasibility','Volumes, logistics and cost-per-beneficiary modeling for donors.'),('Pilot deployment','Field activation with your own water testing.'),('Regional scaling','Country-level supply, regional rollout, reporting.')])}
  </div>
</section>
''' + guide_strip(R, 'cholera-water-treatment', 'Planning a cholera or flood response?', 'Read the guide: water purification tablets for cholera outbreaks') + cta_band(R, 'Ready to explore<br>a water access program?')

# FOR GOVERNMENTS ----------------------------------------------------
def govs(R):
    return phero(R, '02-broken-pump.jpg', 'Bulk water purification tablets for governments',
        'A budget line<br>you can <span class="c">plan around.</span>',
        'Strengthen safe water access in regions where centralized treatment is limited, broken or years away — with predictable costs and a formulation already used in public and NGO programs in West Africa.',
        btn(R, 'partnership-inquiry/', 'Request an institutional proposal') + f'<a href="#approvals" class="btn btn-ghost">See the evidence</a>',
        'Broken village handpump with an empty jerrycan') + f'''
<section class="sec s-paper">
  <div class="wrap">
    <span class="tag red rv">Infrastructure-limited regions</span>
    <h2 class="h2 rv">Pipes take years.<br><span class="r">People need water now.</span></h2>
    <p class="lede rv d1">Rural networks and boreholes are essential — but they take time to build, require maintenance budgets, and roughly one in four handpumps in sub-Saharan Africa is non-functional at any point in time.</p>
    <div class="pains">
      <div class="pain rv"><div class="n">Months</div><h3>To site, permit and drill a borehole.</h3><p>And $3.5K–15K+ per well before maintenance.</p></div>
      <div class="pain rv d1"><div class="n">1 in 4</div><h3>Handpumps non-functional.</h3><p>~175,000 water points in sub-Saharan Africa.</p></div>
      <div class="pain rv d2"><div class="n">30 min</div><h3>To safe water with AquaCore.</h3><p>Deployable region by region while infrastructure is built.</p></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <span class="tag rv">Designed for regional &amp; national programs</span>
    <h2 class="h2 rv">Built to plug into<br><span class="c">public systems.</span></h2>
    {cards([('Regional implementation','Region by region','Phased rollout aligned with administrative regions and health districts.'),('Public infrastructure','Complement, not replace','Protects water from collection to consumption and covers outages.'),('Operational continuity','Supply you can count on','Container-level supply, 2-year shelf life, simple storage.'),('Institutional coordination','Ministries &amp; services','Works with water, health and hygiene authorities and local delegates.'),('Public health','Outbreak response','Lab-proven 99.9% elimination of cholera and typhoid bacteria.'),('Budget','Transparent planning','Predictable cost per beneficiary. Full quotation on request.')])}
  </div>
</section>
<section class="sec s-dark2" id="approvals">
  <div class="wrap">
    <span class="tag rv">Regulatory &amp; public-health frameworks</span>
    <h2 class="h2 rv">Tested.<br><span class="c">Used by your peers.</span></h2>
    <p class="lede rv d1">Tested by national public-health laboratories and used in public and NGO programs in West Africa. The formulation was previously authorized by health authorities in Niger, Burkina Faso, Senegal and Ghana (2014–2024) through local distribution partners. Current registration status by country on request.</p>
    <div class="ev-grid">{LABS}<div class="field rv d1">{FIELD}</div></div>
  </div>
</section>
{BUDGET}
<section class="sec">
  <div class="wrap">
    <span class="tag rv">Institutional program implementation</span>
    <h2 class="h2 rv">Four steps to<br><span class="c">national scale.</span></h2>
    {steps4([('Institutional review','Technical review with your water and health authorities.'),('Feasibility &amp; volumes','Population, water sources, logistics and budget structuring.'),('Pilot deployment','Site assessment, field activation and monitoring.'),('Program scaling','Regional and national rollout with reporting.')])}
  </div>
</section>
''' + cta_band(R, 'Explore a regional<br>water access program.')

# SOLUTIONS ----------------------------------------------------------
def solutions(R):
    return phero(R, '05-clinic.jpg', 'Solutions by sector',
        'One tablet.<br><span class="c">Every critical sector.</span>',
        'Chlorine dioxide is the disinfectant trusted by municipal water plants and hospitals. AquaCore puts it in a tablet for drinking water, health facilities, agriculture, aquaculture and emergency response.',
        btn(R, 'partnership-inquiry/', 'Discuss your sector'), 'Nurse pouring water in a rural clinic') + f'''
<section class="sec">
  <div class="wrap">
    <span class="tag rv">Sectors</span>
    <h2 class="h2 rv">Where AquaCore<br><span class="c">works.</span></h2>
    {cards([
      ('Public drinking water','Rural &amp; national programs','Decentralized potable water for rural, infrastructure-limited and emergency settings.',['High-volume distribution','Predictable cost per beneficiary','No infrastructure required'],(f'{R}for-ngos/','For NGOs')),
      ('Healthcare &amp; hospitals','Clinics &amp; health systems','Water, reservoir and surface disinfection for clinics and public-health programs.',['Validated reservoir disinfection protocol','Surface and air disinfection','99.9% cholera kill in lab tests']),
      ('Emergency response','Floods, conflict, outbreaks','Safe water in days, not months, when infrastructure fails.',['Used in Islamic Relief flood response (Niger, 2018)','Pre-position: 2-year shelf life','Light to ship and store']),
      ('Agriculture &amp; irrigation','Food production','Water quality and biosecurity for irrigation, greenhouses and agri-processing.',['Pathogen mitigation','Irrigation-compatible','Simple to use in rural areas']),
      ('Aquaculture','Fish farms &amp; hatcheries','Biofilm control and water treatment for ponds, hatcheries and recirculating systems.',['Consistent water quality','Disease risk mitigation','Structured dosage']),
      ('Governments','National programs','Predictable public budget planning and region-by-region deployment.',['Field-proven in West Africa','Institutional coordination','Regional to national scale'],(f'{R}for-governments/','For governments')),
    ])}
  </div>
</section>
<section class="sec s-paper">
  <div class="wrap grid2">
    <div>
      <span class="tag rv">Broad-spectrum disinfection</span>
      <h2 class="h2 rv">Lab-proven against<br>the bacteria that<br><span class="r">kill.</span></h2>
      <p class="lede rv d1">Independent national laboratories recorded 99.9% elimination of <b>Vibrio cholerae</b> (cholera), <b>Salmonella typhi</b> (typhoid), <b>Shigella</b>, <b>E. coli</b> and <b>Staphylococcus aureus</b> — plus yeasts and molds — in 20 minutes, from pH 5 to 10.</p>
      <div style="margin-top:30px" class="rv d2">{btn(R,'technology/','How the technology works','ink')}</div>
    </div>
    <div class="bigstats rv d1" style="grid-template-columns:1fr 1fr;margin-top:0">
      <div><b>99.9%</b><span>cholera &amp; typhoid bacteria eliminated</span></div>
      <div><b>20 min</b><span>contact time in lab tests</span></div>
      <div><b>pH 5–10</b><span>effective range tested</span></div>
      <div><b>25 L</b><span>treated per tablet</span></div>
    </div>
  </div>
</section>
''' + guide_strip(R, 'turbid-water-treatment', 'Working with river, pond or flood water?', 'Read the guide: treating turbid water') + cta_band(R, 'Looking to implement a<br>sector-specific program?')

# TECHNOLOGY ---------------------------------------------------------
def technology(R):
    how = SRC[SRC.index('<!-- HOW -->'):SRC.index('<!-- WHO -->')].replace('data-src="img/', f'data-src="{R}assets/img/')
    return phero(R, '03-tablet-jerrycan.jpg', 'Chlorine dioxide water purification tablets',
        'Chlorine dioxide.<br><span class="c">In a tablet.</span>',
        'A controlled-dose, effervescent tablet that releases stabilized chlorine dioxide (ClO₂) — the disinfectant used by municipal water plants and hospitals. No equipment, no power, no technical expertise.',
        btn(R, 'partnership-inquiry/', 'Request technical documentation'), 'Hand dropping a tablet into a jerrycan') + how + BLIND.replace('href="#r6"', f'href="{R}#r6"') + f'''
<section class="sec">
  <div class="wrap grid2">
    <div>
      <span class="tag rv">See it in action</span>
      <h2 class="h2 rv">Watch the<br><span class="c">technology.</span></h2>
      <p class="lede rv d1">A short demonstration of AquaCore water treatment.</p>
    </div>
    <div class="video rv d1" data-yt="hj0uabCkn54" role="button" aria-label="Play video"><img src="https://i.ytimg.com/vi/hj0uabCkn54/hqdefault.jpg" alt="AquaCore technology video" loading="lazy"><span class="play"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4l13 8-13 8z"/></svg></span></div>
  </div>
</section>
<section class="sec s-dark2">
  <div class="wrap grid2 top">
    <div>
      <span class="tag rv">Specifications</span>
      <h2 class="h2 rv">The numbers<br>that matter.</h2>
    </div>
    <div class="spec rv d1">
      <div><b>Active agent</b><span>Stabilized chlorine dioxide (ClO₂) — verified at 10.9% by LANSPEX, Niger</span></div>
      <div><b>Dose</b><span>1 tablet per 25 liters</span></div>
      <div><b>Contact time</b><span>30 minutes; up to 4 hours for parasites</span></div>
      <div><b>Tested range</b><span>pH 5–10, 20–40 °C</span></div>
      <div><b>By-products</b><span>Chlorine dioxide does not form chlorinated by-products such as THMs the way chlorine does</span></div>
      <div><b>Taste</b><span>Minimal taste and odor</span></div>
      <div><b>Shelf life</b><span>2 years, then ~10% efficacy loss per year</span></div>
      <div><b>Storage</b><span>Cool, dry place, away from direct sunlight, sealed until use</span></div>
      <div><b>Supply</b><span>Bulk container supply to destination</span></div>
    </div>
  </div>
</section>
<section class="sec" id="evidence">
  <div class="wrap">
    <span class="tag rv">Independent testing</span>
    <h2 class="h2 rv">Tested by national<br><span class="c">public-health labs.</span></h2>
    <div class="ev-grid">{LABS}<div class="field rv d1">{FIELD}</div></div>
  </div>
</section>
''' + guide_strip(R, 'chlorine-vs-chlorine-dioxide', 'Not sure whether you need chlorine or chlorine dioxide?', 'Read the guide: chlorine vs chlorine dioxide tablets') + cta_band(R, 'Get the full<br>lab documentation.')

# CRISIS -------------------------------------------------------------
def crisis(R):
    return phero(R, '01-hero.jpg', 'A solvable crisis',
        'Every day,<br>thousands die from<br><span class="r">unsafe water.</span>',
        'More than 1,400 people die every day in Africa from unsafe drinking water, poor sanitation and preventable waterborne disease. <b>The solution already exists.</b>',
        btn(R, 'solutions/', 'Help provide safe water') + f'<a href="{R}technology/" class="btn btn-ghost">See how it works</a>',
        'Woman carrying jerrycans near a river at sunset') + f'''
<section class="sec s-paper">
  <div class="wrap">
    <span class="tag red rv">The reality</span>
    <h2 class="h2 rv">It's not a technology<br>problem. It's a<br><span class="r">distribution problem.</span></h2>
    <p class="lede rv d1">Families across Africa still rely on unsafe water. Contaminated sources carry cholera, typhoid, dysentery and severe diarrheal disease — and children are among the most vulnerable.</p>
    <div class="pains">
      <div class="pain rv"><div class="n">1,400+</div><h3>Deaths every day in Africa.</h3><p>From unsafe water, poor sanitation and waterborne disease.</p></div>
      <div class="pain rv d1"><div class="n">2.1B</div><h3>People without safely managed water.</h3><p>1 in 4 people worldwide (WHO/UNICEF JMP 2025).</p></div>
      <div class="pain rv d2"><div class="n">106M</div><h3>Drink untreated surface water.</h3><p>Straight from rivers, lakes and ponds.</p></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap grid2">
    <div>
      <span class="tag rv">This crisis is solvable</span>
      <h2 class="h2 rv">Clean water doesn't need<br><span class="c">billion-dollar</span><br>infrastructure everywhere.</h2>
      <p class="lede rv d1">One tablet treats up to 25 liters of water. Simple, scalable purification gives immediate protection — in remote communities and in emergencies.</p>
    </div>
    <div class="bigstats rv d1" style="grid-template-columns:1fr 1fr;margin-top:0">
      <div><b>1 → 25 L</b><span>one tablet, one jerrycan</span></div>
      <div><b>30 min</b><span>to safe drinking water</span></div>
      <div><b>5</b><span>tablets per person per month</span></div>
      <div><b>133K</b><span>people protected for a year by one 8-tonne order</span></div>
    </div>
  </div>
</section>
<section class="sec s-dark2">
  <div class="wrap">
    <span class="tag rv">Why AquaCore is different</span>
    <h2 class="h2 rv">Proven where<br><span class="c">it matters.</span></h2>
    <div class="ev-grid">{LABS}<div class="field rv d1">{FIELD}</div></div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <span class="tag rv">Data &amp; references</span>
    <ul class="list-check rv" style="max-width:760px">
      <li><a href="https://www.who.int/data/gho/data/themes/water-sanitation-and-hygiene" target="_blank" rel="noopener">WHO — Water, sanitation and hygiene data</a></li>
      <li><a href="https://www.who.int/news/item/26-08-2025-1-in-4-people-globally-still-lack-access-to-safe-drinking-water---who--unicef" target="_blank" rel="noopener">WHO/UNICEF JMP 2025 — 1 in 4 people lack safe drinking water</a></li>
      <li><a href="https://www.unicef.org/wash" target="_blank" rel="noopener">UNICEF — WASH</a></li>
      <li><a href="https://www.unwater.org" target="_blank" rel="noopener">UN Water</a></li>
    </ul>
  </div>
</section>
''' + cta_band(R, 'Help provide<br>safe water.')

# PARTNERSHIP PROGRAMS ------------------------------------------------
def partnerships(R):
    return phero(R, '04-field-worker.jpg', 'Partnership programs',
        'Partnerships to<br><span class="c">expand water access.</span>',
        'We work with governments, NGOs, development institutions and private partners. AquaCore supplies the product and logistics to destination — you lead last-mile distribution.',
        btn(R, 'partnership-inquiry/', 'Start a partnership discussion'), 'Field technician testing water with community members') + f'''
<section class="sec">
  <div class="wrap">
    <span class="tag rv">Partnership models</span>
    <h2 class="h2 rv">Four ways to<br><span class="c">work together.</span></h2>
    {cards([('Government partnerships','Public authorities','Regional and national water access programs integrated with public systems.',[],(f'{R}for-governments/','For governments')),('NGO &amp; humanitarian','Implementing partners','Donor-funded programs with clear cost-per-beneficiary.',[],(f'{R}for-ngos/','For NGOs')),('Institutional &amp; development agencies','Development finance','Programs aligned with SDG 6 and public-health targets.'),('Distribution &amp; implementation','Local partners','Logistics and last-mile delivery partners in-country.')], 'cards4')}
  </div>
</section>
<section class="sec s-paper">
  <div class="wrap">
    <span class="tag rv">How we work with you</span>
    <h2 class="h2 rv">Clear roles.<br>Built for scale.</h2>
    <div class="grid2 top">
      <div class="rv"><h3 style="font-stretch:78%;font-weight:850;text-transform:uppercase;font-size:1.5rem">AquaCore provides</h3><ul class="list-check"><li>Bulk container supply</li><li>Logistics to destination</li><li>Full technical documentation &amp; lab reports</li><li>Program design support &amp; monitoring frameworks</li><li>Deployment training</li></ul></div>
      <div class="rv d1"><h3 style="font-stretch:78%;font-weight:850;text-transform:uppercase;font-size:1.5rem">Your organization provides</h3><ul class="list-check"><li>In-country distribution network</li><li>Community sensitization</li><li>Last-mile delivery</li><li>Field monitoring &amp; reporting</li></ul><p class="lede" style="margin-top:20px;font-size:.95rem">Minimum order: 8 tonnes — 8 million 1-gram tablets, about 200 million liters of safe water. We do not engage in retail or small-lot distribution.</p></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <span class="tag rv">Partnership process</span>
    <h2 class="h2 rv">From evaluation<br>to <span class="c">scale.</span></h2>
    {steps4([('Technical evaluation','Lab documentation and water-source review.'),('Feasibility &amp; structuring','Volumes, logistics, budget and roles.'),('Pilot deployment','Field activation with your own testing.'),('Regional scaling','Rollout with cost-per-beneficiary reporting.')])}
  </div>
</section>
<section class="sec s-dark2">
  <div class="wrap">
    <span class="tag rv">Who we work with</span>
    <h2 class="h2 rv">Trusted in<br><span class="c">the field.</span></h2>
    <div class="ev-grid"><div class="rv"><ul class="list-check"><li>Development banks</li><li>Public health agencies</li><li>International NGOs</li><li>Government agencies</li><li>Regional water authorities</li><li>Private investors &amp; commercial partners</li></ul></div><div class="field rv d1">{FIELD}</div></div>
  </div>
</section>
''' + cta_band(R, 'Explore partnership<br>opportunities.')

# COMPARE -------------------------------------------------------------
def compare(R):
    return phero(R, '03-tablet-jerrycan.jpg', 'Aquatabs alternative',
        'Chlorine is cheap.<br><span class="r">Not always enough.</span>',
        'How AquaCore compares with chlorine tablets like Aquatabs — and with every other way to get safe water to people: wells, sachets, dispensers, filters and trucking.',
        btn(R, 'partnership-inquiry/', 'Request a side-by-side field test') + '<a href="#compare" class="btn btn-ghost">See all options</a>', 'Tablet dropped into a jerrycan') + H2H.replace('href="partnership-inquiry/"', f'href="{R}partnership-inquiry/"') + COMPARE + compare_extra(R) + cta_band(R, 'Test AquaCore<br>against what you use today.', 'We will run a side-by-side field test with your own water and your own lab.')

# PARTNERSHIP INQUIRY -------------------------------------------------
def inquiry(R):
    cta = SRC[SRC.index('<!-- CTA -->'):SRC.index('</main>')]
    cta = cta.replace('class="cta"', 'class="cta" style="padding-top:170px"')
    cta = cta.replace('<h2 class="h2 rv">Stop waiting<br>for the well.</h2>', '<h1 class="h2 rv">Start a partnership<br>conversation.</h1>')
    return cta

# Q&A ------------------------------------------------------------------
FAQ = [
 ('Product','What is AquaCore?','A high-efficiency water purification tablet that uses stabilized chlorine dioxide (ClO₂) to disinfect water at scale. Each tablet treats up to 25 liters.'),
 ('Product','How is AquaCore different from chlorine tablets?','Chlorine tablets (NaDCC) are a good tool for clear water and bacteria. AquaCore uses chlorine dioxide, which stays effective across a wider range of water conditions, does not form chlorinated by-products such as THMs the way chlorine does, and leaves minimal taste — a common reason people stop using chlorine.'),
 ('Product','What is chlorine dioxide and why is it better?','Chlorine dioxide is an advanced disinfectant used in municipal water treatment, hospitals and emergency response. It is recognized by the US EPA as a treatment for Cryptosporidium, a parasite that is highly tolerant to chlorine.'),
 ('Effectiveness','What has AquaCore been tested against?','National public-health laboratories in Niger, Cameroon and Burkina Faso recorded 99.9% elimination of Vibrio cholerae (cholera), Salmonella typhi (typhoid), Shigella, E. coli and Staphylococcus aureus, plus yeasts and molds, in 20 minutes from pH 5 to 10. Full reports are available to partners on request.'),
 ('Effectiveness','Does it work in dirty or cloudy water?','It has been tested on heavily contaminated river and lake water (Centre Pasteur du Cameroun, 2012). For very turbid or heavily contaminated sources, simple pre-filtration through cloth or settling is recommended.'),
 ('Effectiveness','How long does it take to purify water?','Bacteria were eliminated within 20 minutes in lab tests; we recommend 30 minutes before drinking. For maximum protection against parasites, allow up to 4 hours.'),
 ('Usage','How do I use AquaCore?','Add 1 tablet to 25 liters of water, let it dissolve, wait the recommended contact time — and the water is ready to drink.'),
 ('Usage','Does the water taste like chlorine?','No. AquaCore produces minimal taste and odor.'),
 ('Usage','Is it safe for daily use?','Yes. Chlorine dioxide is widely used in regulated drinking-water systems and is considered safe when used as directed.'),
 ('Cost','How much does it cost per person?','About €0.50 per person per month — €6 per person per year — as an indicative program cost, including product, transport and distribution. Quotations depend on volume, destination and logistics.'),
 ('Cost','How does it compare on price?','Bulk chlorine tablets cost less per liter, and are a good choice for clear water without parasite risk. Compared with other chlorine dioxide tablets, which typically treat 1 liter each, AquaCore treats 25 liters per tablet and costs up to 99% less per liter.'),
 ('Cost','Why does this matter for NGOs and large deployments?','Budget predictability, transport volume, storage and speed of deployment — more people protected with the same resources, with a simple cost-per-beneficiary for donor reporting.'),
 ('Logistics','Is AquaCore suitable for emergency response?','Yes. It has been used in flood response in Niger (Islamic Relief, 2018) and is designed for disaster relief, humanitarian missions and remote communities.'),
 ('Logistics','How is AquaCore supplied?','We work with implementing organizations on a bulk container supply model, with logistics to destination, from a minimum order of 8 tonnes (8 million tablets, enough for ~133,000 people for a year). You manage in-country distribution and last-mile delivery.'),
 ('Storage','What is the shelf life?','2 years, with about 10% loss of efficacy each additional year. Store in a cool, dry place.'),
 ('Storage','How should AquaCore be stored?','In a cool, dry place, away from direct sunlight, kept sealed until use.'),
 ('Safety','Is AquaCore safe for children?','Yes, when used according to instructions.'),
 ('Safety','Does it leave harmful chemicals in the water?','Chlorine dioxide does not form chlorinated by-products such as THMs the way chlorine does, and produces minimal by-products when used as directed.'),
 ('Approvals','Is AquaCore registered in my country?','The formulation was previously authorized by health authorities in Niger, Burkina Faso, Senegal and Ghana (2014–2024) through local distribution partners. Registration requirements differ by country: ask us for the current status in yours.'),
]
def qa(R):
    cats = ['All'] + list(dict.fromkeys(c for c, _, _ in FAQ))
    btns = ''.join(f'<button data-c="{c}"{" class=\"on\"" if c=="All" else ""}>{c}</button>' for c in cats)
    items = ''.join(f'<div class="qa{" open" if i==0 else ""}" data-cat="{c}"><button><span><span class="cat">{c}</span>{q}</span><i>+</i></button><div class="a"><div><p>{a}</p></div></div></div>' for i, (c, q, a) in enumerate(FAQ))
    ld = ',\n'.join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' % (__import__('json').dumps(q), __import__('json').dumps(a)) for _, q, a in FAQ)
    return phero(R, None, 'Questions &amp; answers', 'Ask us the<br><span class="r">hard</span> ones.', 'Everything procurement, technical and program teams ask us — answered with data.') + f'''
<section class="sec" style="padding-top:20px">
  <div class="wrap">
    <input class="faq-search" id="faqSearch" type="search" placeholder="Search questions — e.g. cholera, taste, shelf life" aria-label="Search questions">
    <div class="faq-tools" id="faqCats">{btns}</div>
    <div id="faqList">{items}</div>
  </div>
</section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{ld}]}}</script>
''' + cta_band(R, "Can't find<br>your answer?", 'Our technical team will reply directly.')

# LEGAL ----------------------------------------------------------------
DRAFT = '<p class="draft">Draft adapted from the previous website. Please review with legal counsel before publishing.</p>'
def terms(R):
    return phero(R, None, 'Legal', 'Terms &amp;<br>conditions', 'Rules for the use of aquacoreglobal.com. Last updated: November 2026.') + f'''
<section class="sec" style="padding-top:20px"><div class="wrap legal">{DRAFT}
<p>Welcome to aquacoreglobal.com, operated by AquaCore Global Technologies LLC ("AquaCore", "we", "us"). By accessing this website you accept these terms and conditions. Do not continue to use the website if you do not agree with them.</p>
<h2>Cookies</h2><p>This website uses only the technical storage needed for it to work. Embedded third-party services, such as Google Fonts and YouTube videos, may set their own cookies when you use them.</p>
<h2>License</h2><p>Unless otherwise stated, AquaCore and/or its licensors own the intellectual property rights for all material on this website. All rights are reserved. You may view and print pages for your own personal or organizational use, subject to these terms. You must not republish, sell, rent, sub-license, reproduce or redistribute content from this website without our written permission.</p>
<h2>Hyperlinking to our content</h2><p>Government agencies, search engines, news organizations and online directories may link to our website without prior approval, as long as the link is not misleading and does not imply sponsorship or endorsement. Other organizations may request approval by email to info@aquacoreglobal.com. Use of the AquaCore logo or other artwork for linking requires a trademark license agreement.</p>
<h2>Content liability</h2><p>We are not responsible for content that appears on websites that link to ours.</p>
<h2>Reservation of rights</h2><p>We may ask you to remove any link to our website and may amend these terms at any time. By continuing to link to our website, you agree to be bound by these terms.</p>
<h2>Accuracy of information</h2><p>We aim to keep the information on this website accurate and up to date, but we do not guarantee its completeness or accuracy. Product performance data refers to the specific laboratory tests cited; results in the field depend on water quality, dosage and contact time. Technical documentation is available on request.</p>
<h2>Disclaimer</h2><p>To the maximum extent permitted by applicable law, we exclude all representations, warranties and conditions relating to this website and its use. Nothing in this disclaimer limits or excludes our liability for death or personal injury, or for fraud or fraudulent misrepresentation, or any liability that may not be excluded under applicable law. As long as the website and its information are provided free of charge, we will not be liable for any loss or damage of any nature.</p>
<h2>Contact</h2><p>AquaCore Global Technologies LLC · Danville, California, USA · <a href="mailto:info@aquacoreglobal.com">info@aquacoreglobal.com</a> · +1 (786) 913-1919</p>
</div></section>'''

def privacy(R):
    return phero(R, None, 'Legal', 'Privacy<br>policy', 'How we handle personal information. Last updated: November 2026.') + f'''
<section class="sec" style="padding-top:20px"><div class="wrap legal">{DRAFT}
<p>AquaCore Global Technologies LLC ("AquaCore", "we", "us") is the data controller for aquacoreglobal.com. We respect your privacy and process as little personal data as possible.</p>
<h2>Information we collect</h2><p>This website does not use tracking or advertising cookies. Our hosting provider may automatically record technical information such as IP address, browser type and pages visited in server logs, used for security and to keep the service running.</p><p>When you contact us — through the partnership inquiry form, by email or by phone — we receive the information you choose to share, such as your name, email, phone, organization, country and message. Form submissions are processed and stored by our hosting provider, Netlify, and forwarded to our email.</p>
<h2>Why we process your data</h2><ul><li>To answer your inquiry and prepare proposals or technical documentation</li><li>To manage our relationship with partners and clients</li><li>To send you our newsletter, only if you ask to receive it</li><li>To keep the website secure and comply with legal obligations</li></ul>
<h2>Third-party services</h2><p>Pages load fonts from Google Fonts, and the technology page can play a YouTube video when you click it. These providers may receive your IP address and process data under their own privacy policies.</p>
<h2>Your rights</h2><p>Depending on where you live, including in the European Union, you may have the right to access, correct, delete, restrict or object to the processing of your personal data, and to data portability. To exercise these rights, email <a href="mailto:info@aquacoreglobal.com">info@aquacoreglobal.com</a>. Your data may be processed outside your country, including in the United States.</p>
<h2>Data retention &amp; security</h2><p>We keep inquiry data only as long as needed for the purposes above and apply reasonable administrative, technical and physical safeguards. No transmission over the internet can be guaranteed to be fully secure.</p>
<h2>Legal disclosure</h2><p>We may disclose information when required by law, or to protect our rights, your safety or the safety of others.</p>
<h2>Contact</h2><p>AquaCore Global Technologies LLC · Danville, California, USA · <a href="mailto:info@aquacoreglobal.com">info@aquacoreglobal.com</a></p>
</div></section>'''

# GUIDES ---------------------------------------------------------------
SRC_GEMS = ('GEMS study: Cryptosporidium burden', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4878811/')
SRC_EPA_CRYPTO = ('US EPA 40 CFR 141.720 (chlorine dioxide and Cryptosporidium)', 'https://www.ecfr.gov/current/title-40/chapter-I/subchapter-D/part-141/subpart-W/subject-group-ECFRab1f1d1909bbf32/section-141.720')
SRC_EPA_DBP = ('US EPA disinfection by-products rules', 'https://www.epa.gov/dwreginfo/stage-1-and-stage-2-disinfectants-and-disinfection-byproducts-rules')
SRC_MSF = ('MSF medical guidelines: supply of safe water', 'https://medicalguidelines.msf.org/en/node/832')
SRC_EHP = ('Chlorine adoption review, EHP 2023', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9885856')
SRC_UNICEF = ('UNICEF Supply: NaDCC tablets', 'https://supply.unicef.org/s1588360.html')
SRC_WHO_CHOLERA = ('WHO fact sheet: cholera', 'https://www.who.int/news-room/fact-sheets/detail/cholera')
SRC_PUR = ('Akvopedia: PUR flocculant-disinfectant', 'https://Akvopedia.org/wiki/PUR_-_Flocculant/Disinfectant')
SRC_LABS = 'AquaCore lab reports: Centre Pasteur du Cameroun 2012; LANSPEX Niger 2017; LABOCEL Niger 2017; LNSP Burkina Faso 2015 (available on request)'

def article(blocks):
    out = ''
    for b in blocks:
        k = b[0]
        if k == 'h2': out += f'<h2>{b[1]}</h2>'
        elif k == 'h3': out += f'<h3>{b[1]}</h3>'
        elif k == 'p': out += f'<p>{b[1]}</p>'
        elif k == 'note': out += f'<p class="note">{b[1]}</p>'
        elif k in ('ul', 'ol'): out += f'<{k}>' + ''.join(f'<li>{x}</li>' for x in b[1]) + f'</{k}>'
        elif k == 'table':
            out += '<div class="tbl"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in b[1]) + '</tr></thead><tbody>'
            out += ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in b[2]) + '</tbody></table></div>'
        elif k == 'src':
            out += '<div class="src"><h3>Sources</h3><ol>' + ''.join(
                f'<li><a href="{u}" target="_blank" rel="noopener">{l}</a></li>' if u else f'<li>{l}</li>'
                for l, u in [(x, None) if isinstance(x, str) else x for x in b[1]]) + '</ol></div>'
    return f'<section class="sec" style="padding-top:20px"><div class="wrap guide">{out}</div></section>'

GUIDES = [
 dict(slug='chlorine-vs-chlorine-dioxide', label='Chlorine vs chlorine dioxide', img='03-tablet-jerrycan.jpg', alt='Tablet dropped into a jerrycan',
  title='Chlorine vs Chlorine Dioxide Tablets (NaDCC vs ClO₂) | AquaCore Global',
  desc='Chlorine (NaDCC) or chlorine dioxide (ClO₂) water purification tablets? What each one does well, where chlorine falls short, and how to choose for your WASH program.',
  tag='Guide · Water purification tablets', h1='Chlorine or<br><span class="c">chlorine dioxide?</span>',
  lede='Both are water purification tablets, but they do not do the same job. A practical guide to NaDCC and ClO₂ tablets for WASH program and procurement teams.',
  card='What each type of tablet does well, where chlorine falls short and how to choose.',
  blocks=[
  ('h2', 'Two different disinfectants'),
  ('p', 'Most water purification tablets used in humanitarian programs, including Aquatabs and UNICEF’s generic tablets, contain sodium dichloroisocyanurate (NaDCC). In water, NaDCC releases free chlorine, the same disinfectant used in most piped water systems.'),
  ('p', 'Chlorine dioxide (ClO₂) is a different molecule. It is used by municipal water plants and hospitals, and it attacks microorganisms through a different chemical route than chlorine. AquaCore tablets release stabilized chlorine dioxide in a controlled dose: 1 tablet treats 25 liters.'),
  ('h2', 'What chlorine tablets do well'),
  ('ul', ['They are cheap: bulk chlorine tablets cost less per liter than any chlorine dioxide tablet.',
          'They are proven: decades of use, and the default in many WASH contracts.',
          'They kill most bacteria and viruses in clear water.',
          'They leave a residual that protects stored water for a limited time.']),
  ('h2', 'Where chlorine falls short'),
  ('ul', ['Cryptosporidium: this parasite is highly tolerant to chlorine. In the GEMS study it was the leading pathogen associated with death in toddlers aged 12–23 months.',
          'Turbid water: chlorination guidelines assume clear water, below 5 NTU. Particles shield microbes and use up the chlorine.',
          'By-products: chlorine reacts with organic matter and forms trihalomethanes (THMs), which drinking-water rules limit.',
          'Taste: the chlorine taste is a documented reason why families stop treating their water.']),
  ('h2', 'What chlorine dioxide changes'),
  ('ul', ['Cryptosporidium: chlorine dioxide is a recognized treatment under US EPA rules. Inactivation depends on dose and contact time, so allow up to 4 hours.',
          'It does not form THMs with organic matter.',
          'Minimal taste and odor, which helps families keep using it.',
          'It oxidizes iron and manganese, a common problem in boreholes.',
          'In lab tests, AquaCore eliminated 99.9% of Vibrio cholerae, Salmonella typhi, Shigella and E. coli in 20 minutes, from pH 5 to 10.']),
  ('h2', 'Side by side'),
  ('table', ['Criterion', 'Chlorine tablets (NaDCC)', 'Chlorine dioxide (AquaCore)'], [
      ['Bacteria and viruses', 'Yes', 'Yes'],
      ['Cryptosporidium', 'No: highly tolerant', 'Yes, with up to 4 h contact time'],
      ['Turbid water', 'Clear water only (&lt;5 NTU)', 'Tested on contaminated river and lake water'],
      ['Chlorinated by-products (THMs)', 'Forms THMs', 'Does not form THMs'],
      ['Taste', 'Chlorine taste', 'Minimal'],
      ['Liters per tablet', '1–200 L, depending on strength', '25 L'],
      ['Price per liter', 'Lower in bulk', 'Higher than bulk chlorine']]),
  ('h2', 'How to choose'),
  ('p', 'You do not have to pick one for everything. Many programs keep chlorine for clear water and use chlorine dioxide where chlorine falls short:'),
  ('ul', ['Turbid rivers, ponds and flood water', 'Areas with Cryptosporidium risk, especially for infants and toddlers',
          'Water stored for days in jerrycans', 'Boreholes with iron and manganese', 'Communities that refuse chlorinated water']),
  ('p', 'The best test is your own water. We run side-by-side field tests against the tablets you use today, with your own laboratory.'),
  ('note', 'Aquatabs is a registered trademark of its owner; AquaCore is not affiliated with it. Comparison based on public information as of December 2026.'),
  ('src', [SRC_UNICEF, SRC_GEMS, SRC_MSF, SRC_EPA_DBP, SRC_EHP, SRC_EPA_CRYPTO, SRC_LABS]),
 ]),
 dict(slug='cholera-water-treatment', label='Cholera outbreaks', img='06-flood.jpg', alt='Mother and son carrying jerrycans through floodwater',
  title='Water Purification Tablets for Cholera Outbreaks | AquaCore Global',
  desc='How household water treatment tablets fit into a cholera response: what to look for, how to use them in flood and turbid water, and lab results against Vibrio cholerae.',
  tag='Guide · Emergency response', h1='Cholera spreads<br>through <span class="r">water.</span>',
  lede='Treating drinking water at home is one of the fastest ways to protect families while longer-term water and sanitation work goes on. What to look for in a water purification tablet for a cholera response.',
  card='What to look for in a tablet, how to use it during an outbreak and how to plan supply.',
  blocks=[
  ('h2', 'Why water treatment matters in a cholera outbreak'),
  ('p', 'Cholera is an acute diarrhoeal infection caused by consuming food or water contaminated with the bacterium Vibrio cholerae. WHO describes access to safe water, basic sanitation and hygiene as essential to preventing and controlling it.'),
  ('p', 'Repairing water systems and building latrines takes time. Household water treatment can start within days: families treat the water they collect, in the containers they already use.'),
  ('p', 'It is one part of a response that also includes sanitation, hygiene promotion, oral rehydration and case management, not a replacement for them.'),
  ('h2', 'What to look for in a tablet'),
  ('ul', ['Proven against Vibrio cholerae, with lab reports you can share with health authorities.',
          'Works in the water people actually drink during outbreaks, which is often turbid flood, river or pond water.',
          'A taste people accept, so they keep treating their water after the first days.',
          'Protection for water stored in jerrycans.',
          'Simple dosing that can be explained in one sentence.',
          'Compact logistics: fewer pallets to move into affected areas.']),
  ('h2', 'How AquaCore meets these needs'),
  ('ul', ['National public-health laboratories in Niger, Cameroon and Burkina Faso recorded 99.9% elimination of Vibrio cholerae in 20 minutes, from pH 5 to 10.',
          'Tested on heavily contaminated river and lake water (Centre Pasteur du Cameroun, 2012).',
          'Minimal taste and odor.',
          'Residual protection for up to 4 days, and up to 1 month in sealed storage (manufacturer data).',
          '1 tablet treats 25 liters: an 8-tonne order protects about 133,000 people for a year.',
          'Used in flood response in Niger (Islamic Relief, 2018).',
          'The formulation was previously authorized by health authorities in Niger, Burkina Faso, Senegal and Ghana (2014–2024) through local distribution partners.']),
  ('h2', 'How to use it during an outbreak'),
  ('ol', ['If the water is cloudy, let it settle and pour it through a clean cloth.',
          'Add 1 tablet to 25 liters of water in a clean container.',
          'Wait 30 minutes before drinking.',
          'Keep the container covered and take water out with a clean cup or a tap.',
          'Combine with handwashing with soap and safe sanitation.']),
  ('h2', 'Planning supply'),
  ('p', 'We supply implementing organizations in bulk, from a minimum order of 8 tonnes (8 million tablets), with logistics to destination. Lead times depend on country, volume and logistics, so contact us before the rainy season if your area is at risk.'),
  ('src', [SRC_WHO_CHOLERA, SRC_MSF, SRC_LABS]),
 ]),
 dict(slug='turbid-water-treatment', label='Turbid water', img='01-hero.jpg', alt='Woman carrying a jerrycan on her head',
  title='Treating Turbid Water: Why Chlorine Tablets Fall Short | AquaCore Global',
  desc='Cloudy river, pond and flood water defeats many chlorine tablets. How turbidity affects disinfection, how to pre-treat water and when to use chlorine dioxide tablets.',
  tag='Guide · Turbid water', h1='Cloudy water<br>hides <span class="r">pathogens.</span>',
  lede='In many places, the water people drink comes from rivers, ponds and flooded wells. A practical guide to treating turbid water at household level.',
  card='How turbidity affects disinfection, how to pre-treat water and when to use chlorine dioxide.',
  blocks=[
  ('h2', 'What turbidity is'),
  ('p', 'Turbidity is the cloudiness of water caused by suspended particles: clay, silt, organic matter and microorganisms. It is measured in NTU (nephelometric turbidity units). Clear drinking water is usually below 1 NTU, while river water after heavy rain can reach hundreds.'),
  ('h2', 'Why it is a problem for chlorine'),
  ('ul', ['Particles shield bacteria and parasites from the disinfectant.',
          'Organic matter uses up chlorine before it can act, so the dose that works in clear water may not be enough.',
          'Chlorine reacts with that organic matter and forms by-products such as trihalomethanes (THMs).',
          'Treatment guidelines therefore recommend chlorination for clear water, below 5 NTU.']),
  ('h2', 'Step 1: reduce the turbidity'),
  ('ul', ['Settle: leave the water to stand for a few hours and pour off the clearer water on top.',
          'Filter: pour it through a clean, folded cotton cloth.',
          'Flocculant-disinfectant sachets combine both steps, but they need stirring, a second container and more time.']),
  ('h2', 'Step 2: disinfect'),
  ('p', 'Chlorine dioxide reacts with fewer of the compounds found in natural water than chlorine does: it does not react with ammonia and it does not form THMs with organic matter, so more of the dose stays available for disinfection.'),
  ('p', 'AquaCore has been tested on heavily contaminated river and lake water (Centre Pasteur du Cameroun, 2012). For very turbid or heavily contaminated sources, we still recommend settling or cloth filtration first.'),
  ('ol', ['Settle the water or filter it through a cloth.',
          'Add 1 tablet to 25 liters.',
          'Wait 30 minutes, or up to 4 hours where parasites such as Cryptosporidium are a risk.',
          'Store the water covered.']),
  ('h2', 'Where this matters most'),
  ('ul', ['Flood response, when wells and latrines are flooded',
          'Communities that rely on rivers, ponds and open wells',
          'Rainy seasons, when turbidity and diarrhoeal disease often rise together']),
  ('src', [SRC_MSF, SRC_EPA_DBP, SRC_PUR, SRC_LABS]),
 ]),
]
GUIDE_BY_SLUG = {g['slug']: g for g in GUIDES}

# PROJECTS -------------------------------------------------------------
PRODUCT_NOTE = 'Product note: the tablets used were the same chlorine dioxide formulation that AquaCore supplies today, distributed in Niger at the time through our local partner.'
PROJECTS = [
 dict(slug='niger-flood-response-gaya-2018', label='Flood response, Gaya (Niger)',
  title='Flood Response in Gaya, Niger (2018): Household Water Treatment | AquaCore Global',
  desc='After floods in the Gaya department of Niger, Islamic Relief combined family latrines with household water treatment using chlorine dioxide tablets in 7 villages of Tanda commune.',
  tag='Project · Niger · 2018', h1='After the flood,<br><span class="c">safe water first.</span>',
  lede='In early 2018, Islamic Relief Niger supported flood-affected families in the commune of Tanda, Gaya department, with family latrines, handwashing devices and household water treatment.',
  card='291 households in 7 villages: latrines, handwashing and household water treatment after the floods.',
  blocks=[
  ('table', ['Key facts', 'Details'], [
      ['Where', 'Commune of Tanda, Gaya department, Dosso region, Niger'],
      ['When', '7 January – 10 February 2018'],
      ['Implementing partner', 'Islamic Relief Niger'],
      ['Technical supervision', 'Departmental Directorate of Hydraulics and Sanitation (DDH/A), Gaya'],
      ['Villages', 'Albarkaizé, Bantali, Tounga Goumbi, Lahiran Karé, L’été, Korwa and Gueyyi'],
      ['Result', '291 households with family latrines, handwashing devices and treated drinking water']]),
  ('h2', 'The situation'),
  ('p', 'Floods in the Gaya department hit the villages of Tanda commune, along the Niger River. One village, Bantali, had to move to a new resettlement site. Islamic Relief Niger responded with food kits, sanitation and water treatment for the affected households.'),
  ('h2', 'What was done'),
  ('ul', ['Family latrines were built in 7 villages, with priority for Bantali, where every household received one.',
          'At each visit, teams ran awareness sessions with a demonstration of the water treatment tablets: dosing, storage and jerrycan disinfection.',
          'The departmental water service took water samples to check pH and conductivity.',
          'The commune, the departmental water service and Islamic Relief jointly supervised the work.']),
  ('h2', 'Results'),
  ('p', 'According to the departmental water service’s report, the project gave 291 households adequate family latrines and handwashing devices, and access to quality drinking water through the water treatment tablets provided.'),
  ('p', 'The report recommends continuing latrine construction, building modern water points across the flood-affected area and keeping up hygiene awareness for riverside communities.'),
  ('h2', 'What it shows'),
  ('ul', ['Household water treatment can be added to a flood response alongside sanitation, without new infrastructure.',
          'Local technical services can supervise distribution and train families during routine visits.']),
  ('note', PRODUCT_NOTE),
  ('src', ['Activity report, Departmental Directorate of Hydraulics and Sanitation, Gaya (February 2018). Available to partners on request.']),
 ]),
 dict(slug='helvetas-kalgo-niger-2019', label='Jerrycan disinfection, Kalgo (Niger)',
  title='Jerrycan Disinfection with Helvetas in Kalgo, Niger (2019) | AquaCore Global',
  desc='Helvetas Niger and the Swiss-funded PHRASEA program piloted chlorine dioxide tablets to disinfect the jerrycans used to carry and store drinking water in Kalgo, Dosso region.',
  tag='Project · Niger · 2019', h1='Clean water,<br><span class="c">clean jerrycans.</span>',
  lede='Piped water can be safe at the tap and contaminated by the time it is drunk. In 2019, Helvetas Niger piloted chlorine dioxide tablets to disinfect the jerrycans families use to carry and store water.',
  card='10,000 tablets handed over to disinfect water jerrycans in a Swiss-funded rural water program.',
  blocks=[
  ('table', ['Key facts', 'Details'], [
      ['Where', 'Kalgo village, Dosso region, Niger'],
      ['When', 'Launched on 26 June 2019'],
      ['Implementing partner', 'Helvetas Niger'],
      ['Program', 'PHRASEA rural water and sanitation program, funded by Swiss Cooperation'],
      ['Scale', '10,000 tablets handed over to the village chief for distribution to households'],
      ['Dose', '1 tablet (1 g) per 25-liter jerrycan']]),
  ('h2', 'The problem'),
  ('p', 'PHRASEA builds piped water systems for rural communities in the Dosso and Maradi regions. The water is safe when it leaves the tap, but it can be re-contaminated during transport and storage.'),
  ('p', 'A 2019 AKVO survey cited by Helvetas found that 25-liter jerrycans make up 85% of the containers used to carry and store drinking water. They are often dirty and coated with algae, which makes them hard to clean.'),
  ('h2', 'What was done'),
  ('ul', ['Before the operation, a baseline survey of households was carried out on the AKVO platform, to measure its effects later.',
          'A launch ceremony in Kalgo presented the tablets to municipalities, public water and health services, teachers and village communities, and explained how to use them.',
          '10,000 tablets were handed over to the village chief for free distribution to households, paid for by PHRASEA.']),
  ('h2', 'Next steps planned'),
  ('p', 'Helvetas announced that it would help local governments set up a sales channel for the tablets through pharmaceutical depots, health centers and private sellers, making them available in villages and creating income for local vendors.'),
  ('h2', 'What it shows'),
  ('ul', ['Water safety does not end at the tap: disinfecting storage containers protects the investment in piped water.',
          'The dose of 1 tablet per 25 liters matches the standard jerrycan, which keeps instructions simple.']),
  ('note', PRODUCT_NOTE),
  ('src', ['Helvetas Niger, press article on the jerrycan disinfection operation in Kalgo, Niamey, 26 June 2019. Available to partners on request.']),
 ]),
 dict(slug='dosso-community-programs-niger', label='Community programs, Dosso (Niger)',
  title='Community Water Treatment Programs in Dosso, Niger (2015–2019) | AquaCore Global',
  desc='An NGO supplying 65 villages in Kargui Bangou, a municipal agreement in Koygolo and hygiene work in a maternity ward in Dosso: community use of chlorine dioxide tablets in Niger.',
  tag='Project · Niger · 2015–2019', h1='Village by village.<br><span class="c">Commune by commune.</span>',
  lede='In the Dosso region of Niger, local NGOs, municipalities and health centers used chlorine dioxide tablets for drinking water and hygiene over several years.',
  card='65 villages in Kargui Bangou, a municipal agreement in Koygolo and a maternity ward in Dosso.',
  blocks=[
  ('h2', 'Kargui Bangou: 65 villages supplied (2018)'),
  ('p', 'The Nigerien NGO Tchigabban Fourteguey du Niger (TFN) supplied water treatment tablets to 65 villages in the commune of Kargui Bangou to treat household drinking water. In its October 2018 activity report, the NGO planned to increase its order to cover more of the commune’s population and to run awareness campaigns on well hygiene.'),
  ('h2', 'Koygolo: an agreement with the commune (2019)'),
  ('p', 'In November 2019, the rural commune of Koygolo, in the Boboye department, signed an agreement on drinking-water and jerrycan treatment with our local partner. After a test phase led by the deputy mayor, the mayor asked for the program to be extended to all the villages of the commune.'),
  ('h2', 'Tondobon maternity, Dosso: hygiene in a health facility (2015)'),
  ('p', 'With the NGO RESOP, the tablets were used to disinfect the maternity ward’s surfaces, equipment and latrines, and health workers were trained to disinfect water and storage jerrycans. The maternity staff reported a better understanding of hospital hygiene and no more odors from the treated latrines.'),
  ('h2', 'What it shows'),
  ('ul', ['Local NGOs and municipalities can run household water treatment with their own teams.',
          'Demand grows after a first test: both the NGO and the commune asked to scale up.',
          'The same tablets serve drinking water, storage containers and hygiene in health facilities.']),
  ('note', PRODUCT_NOTE),
  ('src', ['Activity report, NGO Tchigabban Fourteguey du Niger (TFN), Niamey, 15 October 2018.',
           'Summary report, rural commune of Koygolo, 18 November 2019.',
           'Health report, Tondobon maternity, Dosso (NGO RESOP), December 2015.',
           'All documents available to partners on request.']),
 ]),
]
for _p in PROJECTS: _p['parent'] = 'projects'
for _g in GUIDES: _g['parent'] = 'guides'
ARTICLE_BY_SLUG = {a['slug']: a for a in GUIDES + PROJECTS}
PARENT_LABEL = {'guides': 'Guides', 'projects': 'Projects'}

def project_cards(R, items=None):
    return cards([('Project', p['label'], p['card'], [], (f'{R}{p["slug"]}/', 'Read the project')) for p in (items or PROJECTS)])

def project_page(p):
    def fn(R):
        return phero(R, None, p['tag'], p['h1'], p['lede'],
                     btn(R, 'partnership-inquiry/', 'Plan a pilot in your area')) + article(p['blocks']) + f'''
<section class="sec s-dark2"><div class="wrap"><span class="tag rv">More projects</span>{project_cards(R, [o for o in PROJECTS if o is not p])}</div></section>
''' + cta_band(R, 'Planning a<br>similar program?', 'Tell us where, how many people and what water you are dealing with.')
    return fn

def projects_hub(R):
    return phero(R, None, 'Projects', 'In the field<br><span class="c">since 2015.</span>',
                 'Projects run by NGOs, development programs and local governments in Niger with the same chlorine dioxide formulation that AquaCore supplies today.') + f'''
<section class="sec" style="padding-top:20px"><div class="wrap">{project_cards(R)}<p class="fine" style="margin-top:22px;color:var(--muted)">{PRODUCT_NOTE}</p></div></section>
''' + cta_band(R, 'Planning a<br>similar program?', 'Tell us where, how many people and what water you are dealing with.')


def guide_strip(R, slug, lead, label):
    return f'<section class="sec s-dark2 gstrip"><div class="wrap"><span class="tag rv">Guide</span><p class="lede rv d1">{lead} <a href="{R}{slug}/">{label} →</a></p></div></section>'

def guide_cards(R):
    return cards([('Guide', g['label'], g['card'], [], (f'{R}{g["slug"]}/', 'Read the guide')) for g in GUIDES])

def guide_page(g):
    def fn(R):
        return phero(R, g['img'], g['tag'], g['h1'], g['lede'],
                     btn(R, 'partnership-inquiry/', 'Request a side-by-side field test'), g['alt']) + article(g['blocks']) + f'''
<section class="sec s-dark2"><div class="wrap"><span class="tag rv">More guides</span>{cards([('Guide', o['label'], o['card'], [], (f'{R}{o["slug"]}/', 'Read the guide')) for o in GUIDES if o is not g])}</div></section>
''' + cta_band(R, 'Test AquaCore<br>on your own water.', 'We will run a side-by-side field test with your own water and your own lab.')
    return fn

def guides_hub(R):
    return phero(R, None, 'Guides', 'Guides for<br><span class="c">WASH teams.</span>',
                 'Practical answers on water purification tablets, written for program, technical and procurement teams.') + f'''
<section class="sec" style="padding-top:20px"><div class="wrap">{guide_cards(R)}</div></section>
''' + cta_band(R, 'Have a question<br>we have not covered?', 'Our technical team will reply directly.')

COMPARE_FAQ = [
 ('Is AquaCore an alternative to Aquatabs?', 'Yes, for the situations where chlorine falls short. Aquatabs are chlorine (NaDCC) tablets. AquaCore tablets use chlorine dioxide, a recognized treatment for Cryptosporidium that does not form THMs and has minimal taste. Each AquaCore tablet treats 25 liters.'),
 ('Should we replace Aquatabs completely?', 'Not necessarily. Chlorine tablets cost less per liter and work well for clear water without parasite risk. Many programs keep chlorine for clear water and use AquaCore for turbid water, Cryptosporidium risk, water stored for days and communities that refuse the chlorine taste.'),
 ('Can we test AquaCore against the tablets we use today?', 'Yes. We run side-by-side field tests with your own water and your own laboratory, before any bulk order.'),
]

def compare_extra(R):
    qa_html = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in COMPARE_FAQ)
    ldq = ','.join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' % (json.dumps(q, ensure_ascii=False), json.dumps(a, ensure_ascii=False)) for q, a in COMPARE_FAQ)
    return f'''
<section class="sec"><div class="wrap guide"><span class="tag rv">Aquatabs alternative</span><h2>Common questions</h2>{qa_html}</div></section>
<section class="sec s-dark2"><div class="wrap"><span class="tag rv">Guides</span>{guide_cards(R)}</div></section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{ldq}]}}</script>
'''

SUB = [
 ('for-ngos', ngos, 'Water Purification Tablets for NGOs & WASH Programs | AquaCore Global', 'Water purification tablets for donor-funded WASH programs: ≈ €0.50 per person per month in total program cost. Chlorine dioxide, lab-tested, field-proven in West Africa.'),
 ('for-governments', govs, 'Bulk Water Purification Tablets for Governments | AquaCore Global', 'Bulk chlorine dioxide water purification tablets for national and regional water programs. Field-proven in West Africa, with a predictable cost per beneficiary.'),
 ('solutions', solutions, 'Water Treatment Solutions by Sector | AquaCore', 'Chlorine dioxide water treatment for public drinking water, healthcare, emergency response, agriculture and aquaculture.'),
 ('technology', technology, 'Chlorine Dioxide Water Purification Tablets: How They Work | AquaCore Global', 'How AquaCore chlorine dioxide water purification tablets work: 1 tablet treats 25 L in 30 minutes, even in turbid water. Specifications and independent lab results.'),
 ('a-solvable-crisis', crisis, 'A Solvable Crisis: Safe Drinking Water in Africa | AquaCore', 'More than 1,400 people die every day in Africa from unsafe water. Simple, scalable purification can change that.'),
 ('compare', compare, 'Aquatabs Alternative? AquaCore vs Aquatabs Compared | AquaCore Global', 'Looking for an Aquatabs alternative? An honest comparison of chlorine (NaDCC) tablets like Aquatabs with AquaCore chlorine dioxide tablets, plus wells, sachets, dispensers and filters.'),
 ('guides', guides_hub, 'Water Treatment Guides for NGOs & WASH Programs | AquaCore Global', 'Practical guides on water purification tablets: chlorine vs chlorine dioxide, cholera outbreaks and turbid water. Written for WASH program and procurement teams.'),
 ('partnership-programs', partnerships, 'Partnership Programs for Safe Water Access | AquaCore', 'Partner with AquaCore: governments, NGOs, development agencies and distribution partners. Bulk supply, logistics and technical support.'),
 ('partnership-inquiry', inquiry, 'Partnership Inquiry | AquaCore', 'Start a partnership conversation with AquaCore Global Technologies.'),
 ('q-and-a', qa, 'Questions & Answers | AquaCore', 'Answers on AquaCore chlorine dioxide tablets: effectiveness, cost, usage, storage, safety and approvals.'),
 ('thank-you', lambda R: phero(R, None, 'Inquiry received', 'Thank<br><span class="c">you.</span>', 'Your inquiry has been sent. Our team will reply within 2 business days.', btn(R, '', 'Back to home page')), 'Thank you | AquaCore', 'Your inquiry has been sent.'),
 ('terms-and-conditions', terms, 'Terms and Conditions | AquaCore', 'Terms and conditions for aquacoreglobal.com.'),
 ('privacy-policy', privacy, 'Privacy Policy | AquaCore', 'Privacy policy for aquacoreglobal.com.'),
]
SUB += [(g['slug'], guide_page(g), g['title'], g['desc']) for g in GUIDES]
SUB += [('projects', projects_hub, 'Field Projects: Water Treatment in Niger | AquaCore Global', 'Field projects with chlorine dioxide water treatment tablets in Niger: flood response with Islamic Relief, jerrycan disinfection with Helvetas and community programs in Dosso.')]
SUB += [(p['slug'], project_page(p), p['title'], p['desc']) for p in PROJECTS]

# ---------------------------------------------------------------- write
if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, 'assets', 'img'))
open(os.path.join(OUT, 'assets', 'style.css'), 'w', encoding='utf-8').write(css)
open(os.path.join(OUT, 'assets', 'main.js'), 'w', encoding='utf-8').write(JS)
shutil.copy(os.path.join(ROOT, 'herramientas', 'logo.png'), os.path.join(OUT, 'assets', 'logo.png'))
open(os.path.join(OUT, 'assets', 'favicon.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#1fd3ff"/><path d="M16 5S8 14 8 19a8 8 0 0016 0c0-5-8-14-8-14z" fill="#0b0e0f"/></svg>')
from PIL import Image
for f in os.listdir(os.path.join(ROOT, 'propuesta-3', 'img')):
    if f.endswith('.jpg'):
        shutil.copy(os.path.join(ROOT, 'propuesta-3', 'img', f), os.path.join(OUT, 'assets', 'img', f))
        # lighter WebP copy for the pages (~40% smaller); the .jpg stays for social previews
        Image.open(os.path.join(ROOT, 'propuesta-3', 'img', f)).save(os.path.join(OUT, 'assets', 'img', f[:-4] + '.webp'), 'WEBP', quality=78, method=6)

home = pages['']
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(
    head(home['title'], home['desc'], '', '') + header('', '') + home['body'] + footer('', home['extra']))

for slug, fn, title, desc in SUB:
    R = '../'
    d = os.path.join(OUT, slug); os.makedirs(d)
    body = '<main>' + fn(R) + '</main>'
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(head(title, desc, slug, R) + header(slug, R) + body + footer(R))

# 404
open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(
    head('Page not found | AquaCore', 'Page not found.', '', '/') + header('', '/') +
    '<main>' + phero('/', None, 'Error 404', 'This page<br><span class="r">dried up.</span>', 'The page you are looking for does not exist. Try the home page.', btn('/', '', 'Go to home page')) + '</main>' + footer('/'))

open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
urls = [''] + [s for s, *_ in SUB if s != 'thank-you']
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{DOMAIN}/{u + "/" if u else ""}</loc></url>\n  <url><loc>{DOMAIN}/fr/{u + "/" if u else ""}</loc></url>\n  <url><loc>{DOMAIN}/es/{u + "/" if u else ""}</loc></url>\n' for u in urls) + '</urlset>\n')
# Netlify config: security headers + cache for assets
open(os.path.join(OUT, '_headers'), 'w').write('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n/assets/img/*\n  Cache-Control: public, max-age=604800\n')
print('Built', 1 + len(SUB), 'pages into', OUT)

# pages load the WebP images
for _dp, _ds, _fs in os.walk(OUT):
    for _f in _fs:
        if _f.endswith('.html'):
            _p = os.path.join(_dp, _f); _t = open(_p, encoding='utf-8').read()
            _n = re.sub(r'(data-src="[^"]+)\.jpg"', r'\1.webp"', _t)
            if _n != _t: open(_p, 'w', encoding='utf-8').write(_n)

# Translated versions (sitio/fr/, sitio/es/)
import importlib.util as _u
_spec = _u.spec_from_file_location('translate', os.path.join(ROOT, 'herramientas', 'translate.py'))
_m = _u.module_from_spec(_spec); _spec.loader.exec_module(_m)
for _l in _m.LANGS:
    _m.build(OUT, _l)
