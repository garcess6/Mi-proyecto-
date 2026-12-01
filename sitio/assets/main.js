
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const FR=document.documentElement.lang==='fr',LOC=FR?'fr-FR':'en-US';
/* images */
$$('.ph[data-src]').forEach(f=>{const i=new Image();i.alt=f.dataset.alt||'';i.decoding='async';i.onload=()=>{f.prepend(i);f.classList.add('has-img')};i.src=f.dataset.src});
/* nav */
const nav=$('#nav');
addEventListener('scroll',()=>{nav&&nav.classList.toggle('solid',scrollY>40)},{passive:true});
$('#burger')&&($('#burger').onclick=()=>$('#menu').classList.toggle('open'));
/* reveal + counters */
const fmt=(v,d)=>d?v.toFixed(d):Math.round(v).toLocaleString(LOC);
function count(el){const e=+el.dataset.n,d=+(el.dataset.d||0),t0=performance.now();(function f(n){const p=Math.min((n-t0)/1500,1);el.textContent=fmt(e*(1-Math.pow(1-p,4)),d);if(p<1)requestAnimationFrame(f)})(t0)}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;t.classList.add('in');t.querySelectorAll('[data-n]').forEach(count);if(t.id==='race')t.classList.add('go');io.unobserve(t)}),{threshold:.15});
$$('.rv,.statbar').forEach(el=>io.observe(el));
/* budget calculator */
const bud=$('#bud'),mon=$('#mon');
if(bud&&mon){
  const TAB=0.10,PERP=0.50;
  const d1=x=>x.toLocaleString(LOC,{minimumFractionDigits:1,maximumFractionDigits:1});
  const short=n=>n>=1e9?d1(n/1e9)+(FR?' Md':'B'):n>=1e6?d1(n/1e6)+(FR?' M':'M'):n>=1e4?Math.round(n/1e3)+(FR?' k':'K'):Math.round(n).toLocaleString(LOC);
  const calc=()=>{const b=+bud.value.replace(/[^0-9]/g,'')||0,m=+mon.value;
    $('#monOut').textContent=m+(FR?' mois':(m>1?' months':' month'));
    const tabs=Math.floor(b/TAB);$('#oPeople').textContent=Math.floor(b/(PERP*m)).toLocaleString(LOC);
    $('#oTabs').textContent=short(tabs);$('#oLit').textContent=short(tabs*25);
    $$('#quick button').forEach(x=>x.classList.toggle('on',+x.dataset.v===b));
    const w=$('#budMin');if(w){w.hidden=!(b>0&&b<800000);w.textContent=FR?'En dessous de la commande minimale de 8 tonnes (≈ 800 000 €). Contactez-nous pour étudier vos options.':'Below the minimum order of 8 tonnes (≈ €800,000). Contact us to discuss your options.'}};
  bud.addEventListener('input',()=>{const n=bud.value.replace(/[^0-9]/g,'').slice(0,10);bud.value=n?(+n).toLocaleString(LOC):'';calc()});
  mon.oninput=calc;$$('#quick button').forEach(x=>x.onclick=()=>{bud.value=(+x.dataset.v).toLocaleString(LOC);calc()});calc();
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
    if(s){s.textContent=FR?'✓ Merci — votre demande a bien été envoyée. Notre équipe vous répondra sous 2 jours ouvrés.':'✓ Thank you — your inquiry has been sent. Our team will reply within 2 business days.';s.style.display='block'}
  }catch(err){
    if(s){s.innerHTML=(FR?'Désolé, une erreur est survenue. Écrivez-nous à ':'Sorry, something went wrong. Please email us at ')+'<a href="mailto:info@aquacoreglobal.com" style="text-decoration:underline">info@aquacoreglobal.com</a>.';s.style.display='block'}
  }finally{if(btn){btn.disabled=false;btn.style.opacity=1}}
});
$$('.yr').forEach(y=>y.textContent=new Date().getFullYear());
