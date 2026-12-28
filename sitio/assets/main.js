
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
/* inquiry form -> FormSubmit (arrives by email at info@aquacoreglobal.com, works on any host) */
const form=$('#form');
if(form)form.addEventListener('submit',async e=>{
  e.preventDefault();
  const s=$('#sent'),btn=form.querySelector('button[type=submit]');
  if(btn){btn.disabled=true;btn.style.opacity=.6}
  try{
    const fd=new FormData(form);if(fd.get('_honey'))return;
    const r=await fetch('https://formsubmit.co/ajax/info@aquacoreglobal.com',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(Object.fromEntries(fd))});
    if(!r.ok)throw new Error(r.status);
    const j=await r.json().catch(()=>({}));if(j.success===false||j.success==='false')throw new Error(j.message||'formsubmit');
    form.reset();
    if(s){s.textContent=L('✓ Thank you — your inquiry has been sent. Our team will reply within 2 business days.','✓ Merci — votre demande a bien été envoyée. Notre équipe vous répondra sous 2 jours ouvrés.','✓ Gracias — su solicitud ha sido enviada. Nuestro equipo le responderá en un plazo de 2 días hábiles.');s.style.display='block'}
  }catch(err){
    if(s){s.innerHTML=L('Sorry, something went wrong. Please email us at ','Désolé, une erreur est survenue. Écrivez-nous à ','Lo sentimos, se ha producido un error. Escríbanos a ')+'<a href="mailto:info@aquacoreglobal.com" style="text-decoration:underline">info@aquacoreglobal.com</a>.';s.style.display='block'}
  }finally{if(btn){btn.disabled=false;btn.style.opacity=1}}
});
$$('.yr').forEach(y=>y.textContent=new Date().getFullYear());
