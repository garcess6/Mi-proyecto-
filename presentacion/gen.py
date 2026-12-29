import json,sys
LOGO=open('logo.txt').read().strip()
order=json.load(open('project/deck.json'))['order']
def foot(i,src=''):
    return f'<div class="foot">{LOGO.replace("width=\"48\" height=\"48\"","width=\"32\" height=\"32\"").replace("class=\"word\"","class=\"word\" style=\"font-size:24px\"")}<p>{src}</p><p>{order.index(i)+1:02d}</p></div>'
S={}
S['problem']=f'''<section id="problem" style="padding:0">
<img src="/_blob/d7951fedb0d6fb9d91e458b7967a9ea1" alt="A rusted, broken handpump with an empty yellow jerrycan in a dry village" style="position:absolute;left:1180px;top:0;width:740px;height:1080px;object-fit:cover">
<div style="position:absolute;left:0;top:0;width:1180px;height:1080px;padding:128px 96px 160px 128px;box-sizing:border-box">
<p class="eyebrow">The problem</p>
<h2>1 in 4 people still can’t<br>trust their <span class="c">water.</span></h2>
<div class="stat rise"><p class="num">2.1B</p><p>people lack safely managed drinking water at home.</p></div>
<div class="stat rise d1"><p class="num">106M</p><p>people drink straight from untreated rivers, lakes and ponds.</p></div>
<div class="stat rise d2" style="border-bottom:none"><p class="num">1 in 4</p><p>handpumps in sub-Saharan Africa is broken at any given time.</p></div>
<p class="src" style="position:absolute;left:128px;bottom:64px;width:956px;margin:0">WHO/UNICEF JMP 2025 · Foster et al. 2020</p>
</div>
<aside>The gap is the last mile: wells take months and break, and water gets re-contaminated between the source and the cup. AquaCore reaches people now, protects water after the well, and keeps them safe when it breaks.</aside>
</section>'''
S['product']=f'''<section id="product" class="light" style="padding:0;background:#f0e6dc">
<img src="/_blob/9717f9120caca19a183707570901f730" alt="AquaCore Global box and tablet bottle with white tablets and a glass of bubbling water" style="position:absolute;left:600px;top:200px;width:1360px;height:765px;object-fit:cover">
<div style="position:absolute;left:0;top:0;width:1000px;height:1080px;padding:128px 64px 128px 128px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center">
<p class="eyebrow">What is AquaCore</p>
<h2>Chlorine dioxide.<br><span class="c">In a tablet.</span></h2>
<p class="lede" style="max-width:640px">A pre-measured, effervescent tablet that releases stabilized chlorine dioxide (ClO₂), the disinfectant used by municipal water plants and hospitals.</p>
<p style="margin-top:32px;max-width:600px">Our mission: safe water for families and communities where it’s needed most, without boiling and without buying bottled water.</p>
</div>
<aside>Keep it simple: same chemistry big water plants use, made portable. No dosing pumps, no electricity, no technical training. Packaging shown is a design render.</aside>
</section>'''
S['how']=f'''<section id="how" class="light foot-pad fill">
<p class="eyebrow">How it works</p>
<h2>Three steps. <span class="c">Nothing to measure.</span></h2>
<div class="cards" style="grid-template-columns:repeat(3,1fr);margin-top:16px">
<div class="card rise"><p class="num">01</p><h3>Fill 25 liters</h3><p>Any jerrycan, bucket or container.</p></div>
<div class="card rise d1"><p class="num">02</p><h3>Drop 1 tablet</h3><p>Pre-measured. Nothing to dose, mix or calculate.</p></div>
<div class="card rise d2"><p class="num">03</p><h3>Wait 30 minutes</h3><p>Bacteria eliminated in 20 minutes in independent lab tests.</p></div>
</div>
<p class="pill" style="margin-top:48px">1 tablet · 25 liters · 30 minutes</p>
{foot('how','AquaCore technical data · LANSPEX Niger 2017')}
<aside>This is the slide people remember. One tablet, 25 liters, 30 minutes.</aside>
</section>'''
S['specs']=f'''<section id="specs" style="padding:0">
<img src="/_blob/a445099bf347e5be1424c80aafb739ca" alt="A nurse in blue scrubs and gloves wipes a steel examination table in a clinic" style="position:absolute;left:1240px;top:0;width:680px;height:1080px;object-fit:cover;object-position:55% 50%">
<div style="position:absolute;left:0;top:0;width:1240px;height:1080px;padding:128px 80px 128px 128px;box-sizing:border-box">
<p class="eyebrow">Specifications</p>
<h2>The numbers <span class="c">that matter.</span></h2>
<table class="t">
<tr><th style="width:290px">Item</th><th>Detail</th></tr>
<tr><td class="b">Active agent</td><td>Stabilized chlorine dioxide (ClO₂), verified at 10.9% by LANSPEX (Niger)</td></tr>
<tr><td class="b">Dose</td><td>1 tablet (1 g) per 20–25 liters of drinking water</td></tr>
<tr><td class="b">Contact time</td><td>30 minutes</td></tr>
<tr><td class="b">Tested range</td><td>pH 5–10 · 20–40 °C</td></tr>
<tr><td class="b">Shelf life</td><td>2 years, then about 10% efficacy loss per year</td></tr>
<tr><td class="b">Storage</td><td>Cool, dry place, away from direct sunlight, sealed until use</td></tr>
<tr><td class="b">Supply</td><td>Bulk container supply to destination</td></tr>
</table>
<p class="src" style="margin-top:28px">Source: AquaCore technical data · LANSPEX Niger 2017</p>
</div>
<aside>Full technical sheet and safety data sheet available on request.</aside>
</section>'''
S['benefits']=f'''<section id="benefits" class="light foot-pad fill">
<p class="eyebrow">Why chlorine dioxide</p>
<h2>Strong on germs. <span class="c">Easy on people.</span></h2>
<div class="cards" style="grid-template-columns:repeat(3,1fr)">
<div class="card"><p class="k">Taste</p><h3>Minimal taste &amp; odor</h3><p>Chlorine taste is a documented reason families stop treating water.</p></div>
<div class="card"><p class="k">By-products</p><h3>No THMs</h3><p>ClO₂ doesn’t form chlorinated by-products such as THMs the way chlorine does.</p></div>
<div class="card"><p class="k">Range</p><h3>pH 5–10</h3><p>Effective across the range tested in independent labs.</p></div>
<div class="card"><p class="k">Wells</p><h3>Iron &amp; manganese</h3><p>Oxidizes iron and manganese found in many boreholes.</p></div>
<div class="card"><p class="k">Tanks &amp; pipes</p><h3>Biofilm control</h3><p>Penetrates biofilm in tanks, pipes and dosing systems.</p></div>
<div class="card"><p class="k">Logistics</p><h3>Light to ship</h3><p>Small tablets, 2-year shelf life, easy to pre-position.</p></div>
</div>
{foot('benefits','US EPA · EHP systematic review 2023 · AquaCore technical data')}
<aside>The taste point matters: in a 2023 systematic review, adoption of household chlorination ranged from 1.5% to 100%, and taste is one documented reason people quit.</aside>
</section>'''
S['labs']=f'''<section id="labs" class="foot-pad">
<p class="eyebrow">Independent testing</p>
<h2>Tested by national <span class="c">public-health labs.</span></h2>
<table class="t big">
<tr><th style="width:560px">Laboratory</th><th style="width:150px">Year</th><th>Result</th></tr>
<tr><td class="b">LANSPEX · National Public Health Lab, Niger</td><td>2017</td><td>99.9% kill of cholera, typhoid, Shigella, E. coli and Staph. aureus in 20 minutes, pH 5–9</td></tr>
<tr><td class="b">LANSPEX · Niger</td><td>2017</td><td>All germs from a contaminated well destroyed from 0.75 mg/L</td></tr>
<tr><td class="b">Centre Pasteur du Cameroun</td><td>2012</td><td>Real river and lake water: no bacterial growth after treatment</td></tr>
<tr><td class="b">LABOCEL · Central Veterinary Lab, Niger</td><td>2017</td><td>Surfaces, air and equipment: no contamination after disinfection</td></tr>
<tr><td class="b">LNSP · National Public Health Lab, Burkina Faso</td><td>2015</td><td>Quality control passed: active content verified</td></tr>
</table>
{foot('labs','Full reports available to partners on request')}
<aside>The Cameroon test was requested by the Ministry of Health. Offer the full reports to serious partners.</aside>
</section>'''


S['results']=f"""<section id="results" class="light foot-pad">
<p class="eyebrow">Before and after</p>
<h2>Real water. <span class="c">Real lab reports.</span></h2>
<div class="cards" style="grid-template-columns:repeat(3,1fr)">
<div class="card" style="padding:44px"><p class="k">Spain · 2021</p><h3>Universidad Católica de Valencia</h3><p>Coliform bacteria in untreated water:</p><p class="num" style="font-size:72px;margin:16px 0 8px">22 → 0</p><p class="small">NMP/100 mL after 1 tablet (4 ppm). Result at the potability level required in Europe.</p></div>
<div class="card"><p class="k">Spain · 2021</p><h3>Gamaser · ENAC-accredited lab</h3><p>Surface water tested before and after treatment:</p><p class="num" style="font-size:72px;margin:16px 0 8px">0</p><p class="small">total coliforms and E. coli in the treated sample (UNE-EN ISO 9308-2).</p></div>
<div class="card"><p class="k">Ecuador · 2021</p><h3>Hospital lab, Lago Agrio</h3><p>Tap water: bacteria present, boiling advised.</p><p class="num" style="font-size:72px;margin:16px 0 8px">Negative</p><p class="small">for bacteria after treatment with AquaCore.</p></div>
</div>
{foot('results','Signed lab reports available on request')}
<aside>These are AquaCore’s own before and after reports. Keep copies ready to send.</aside>
</section>"""
S['field']=f"""<section id="field" style="padding:0">
<img src="/_blob/3bac3a3e27224cd7c7310992b7ad1639" alt="A field worker tests a water sample next to a community tap with two villagers" style="position:absolute;left:0;top:0;width:820px;height:1080px;object-fit:cover">
<div style="position:absolute;left:820px;top:0;width:1100px;height:1080px;padding:128px 128px 160px 96px;box-sizing:border-box">
<p class="eyebrow">In the field</p>
<h2>Used in programs<br><span class="c">since 2015.</span></h2>
<table class="t">
<tr><td class="b" style="width:300px">Niger · 2018</td><td>Islamic Relief flood response, Gaya: 291 households in 7 villages</td></tr>
<tr><td class="b">Niger · 2019</td><td>Helvetas / Swiss Cooperation, Kalgo: 10,000 tablets for jerrycan disinfection</td></tr>
<tr><td class="b">Niger</td><td>Community programs in Dosso: 65 villages and a maternity ward</td></tr>
<tr><td class="b">Senegal</td><td>With national hygiene services and women’s groups</td></tr>
</table>
<p class="small" style="margin-top:32px">Previously authorized in <b>Niger, Burkina Faso, Senegal and Ghana.</b></p>
</div>
<aside>Projects ran with the same chlorine dioxide formulation AquaCore supplies today, distributed in Niger through our local partner at the time.</aside>
</section>"""
S['sectors']=f"""<section id="sectors" class="foot-pad fill">
<p class="eyebrow">Solutions by sector</p>
<h2>One tablet. <span class="c">Every critical sector.</span></h2>
<div class="cards" style="grid-template-columns:repeat(3,1fr)">
<div class="card"><svg aria-label="Water drop icon" viewBox="0 0 24 24" width="56" height="56" fill="none" stroke="#1fd3ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5S12.5 5.5 12 3c-.5 2.5-2 4.9-4 6.5S5 13 5 15a7 7 0 0 0 7 7z"/></svg><h3 style="margin-top:16px">Drinking water</h3><p>Rural, national and household programs.</p></div>
<div class="card"><svg aria-label="Health cross icon" viewBox="0 0 24 24" width="56" height="56" fill="none" stroke="#1fd3ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M12 8v8M8 12h8"/></svg><h3 style="margin-top:16px">Health facilities</h3><p>Water tanks, surfaces and equipment.</p></div>
<div class="card"><svg aria-label="Alert icon" viewBox="0 0 24 24" width="56" height="56" fill="none" stroke="#1fd3ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 2 20h20L12 3z"/><path d="M12 10v4M12 17h.01"/></svg><h3 style="margin-top:16px">Emergencies</h3><p>Floods, displacement and outbreaks.</p></div>
<div class="card"><svg aria-label="Leaf icon" viewBox="0 0 24 24" width="56" height="56" fill="none" stroke="#1fd3ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20A7 7 0 0 1 4 13c0-5 4-9 16-9 0 12-4 16-9 16z"/><path d="M4 20c4-6 8-9 12-11"/></svg><h3 style="margin-top:16px">Agriculture</h3><p>Irrigation, greenhouses and produce washing.</p></div>
<div class="card"><svg aria-label="Fish icon" viewBox="0 0 24 24" width="56" height="56" fill="none" stroke="#1fd3ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12c3-5 9-7 14-4l5-3v14l-5-3c-5 3-11 1-14-4z"/><circle cx="8" cy="11" r="1"/></svg><h3 style="margin-top:16px">Aquaculture</h3><p>Ponds, hatcheries and recirculating systems.</p></div>
<div class="card"><svg aria-label="Factory icon" viewBox="0 0 24 24" width="56" height="56" fill="none" stroke="#1fd3ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 20V10l6 4V10l6 4V6h8v14H2z"/><path d="M6 17h2M11 17h2M16 17h2"/></svg><h3 style="margin-top:16px">Food &amp; livestock</h3><p>Processing areas, troughs and animal housing.</p></div>
</div>
{foot('sectors','')}
<aside>Same active ingredient everywhere; only the dose changes. Next slide has the dosage guide.</aside>
</section>"""


S['dosage']=f"""<section id="dosage" class="light foot-pad">
<p class="eyebrow">Dosage guide</p>
<h2>Same tablet. <span class="c">The dose changes.</span></h2>
<table class="t">
<tr><th>Application</th><th style="width:330px">1 tablet (1 g) per</th><th style="width:360px">Contact time</th></tr>
<tr><td class="b">Drinking water in jerrycans</td><td>20–25 liters</td><td>30 minutes</td></tr>
<tr><td class="b">Wells, boreholes and storage tanks</td><td>100 liters*</td><td>30 minutes</td></tr>
<tr><td class="b">Fruit and vegetable washing</td><td>20 liters</td><td>5 minutes</td></tr>
<tr><td class="b">Food-processing surfaces, dishes, trucks, cold rooms</td><td>4 liters</td><td>20 minutes, no rinsing</td></tr>
<tr><td class="b">Hospital and high-risk hard surfaces, after cleaning</td><td>2 liters</td><td>20 minutes, no rinsing</td></tr>
<tr><td class="b">Animal housing: disinfection and odor control</td><td>2 liters</td><td>20 minutes, no rinsing</td></tr>
<tr><td class="b">Biofilm shock treatment in pipes and tanks</td><td>2 liters</td><td>Depends on system capacity</td></tr>
</table>
<p class="src" style="margin-top:20px">* Adjusted to a water analysis. 1 g in 1 liter = 100 ppm solution.</p>
{foot('dosage','AquaCore technical data')}
<aside>Agricultural and aquaculture dosages are provided separately, adapted to each crop, species and facility.</aside>
</section>"""
S['aquaculture']=f"""<section id="aquaculture" style="padding:0">
<img src="/_blob/65ddb08dc2b8f22242d9e7bf6ee694be" alt="Aerial view of fish farming ponds with walkways and fish visible in the water" style="position:absolute;left:1240px;top:0;width:680px;height:1080px;object-fit:cover;object-position:30% 50%">
<div style="position:absolute;left:0;top:0;width:1240px;height:1080px;padding:128px 80px 128px 128px;box-sizing:border-box">
<p class="eyebrow">Aquaculture</p>
<h2>Cleaner water <span class="c">from egg to harvest.</span></h2>
<p class="lede" style="font-size:28px;max-width:960px">Disinfect incoming water, control biofilm in recirculation lines and keep pond water consistent at every stage.</p>
<p style="margin-top:24px"><b>Start-up:</b> disinfect ponds at 4 ppm (40 g per m³) for 15 days, or 20 ppm (200 g per m³) for 72 hours.</p>
<p style="margin-top:12px"><b>Equipment:</b> not corrosive to pipes, dosing pumps or inline instruments.</p>
<table class="t" style="margin-top:36px">
<tr><th>Stage</th><th>Invertebrates</th><th>Vertebrates</th></tr>
<tr><td class="b">Egg incubation</td><td>0.01 g/m³</td><td>0.02 g/m³</td></tr>
<tr><td class="b">Breeding and fry</td><td>0.02 g/m³</td><td>0.05 g/m³</td></tr>
<tr><td class="b">Grow-out</td><td>0.05 g/m³</td><td>0.08 g/m³</td></tr>
</table>
<p class="src" style="margin-top:28px">AquaCore technical data. The dose is adjusted to the species, the facility and the water supplied.</p>
</div>
<aside>Always recommend a preliminary assessment before quoting an aquaculture program. Photo: SINAL Multimédia / Pexels.</aside>
</section>"""

S['agriculture']=f"""<section id="agriculture" class="light" style="padding:0">
<img src="/_blob/4060ba0014849bf1fcc044fbe5331773" alt="Rows of pepper plants with drip irrigation lines inside a greenhouse" style="position:absolute;left:1240px;top:0;width:680px;height:1080px;object-fit:cover;object-position:40% 50%">
<div style="position:absolute;left:0;top:0;width:1240px;height:1080px;padding:128px 80px 128px 128px;box-sizing:border-box;display:flex;flex-direction:column">
<p class="eyebrow">Agriculture</p>
<h2>Biosecurity for <span class="c">food production.</span></h2>
<div class="cards" style="grid-template-columns:repeat(2,1fr);flex:1">
<div class="card"><p class="k">Irrigation</p><h3>Lines, filters and tanks</h3><p>Controls algae and biofilm that clog systems and carry pathogens.</p></div>
<div class="card"><p class="k">Greenhouses</p><h3>Walls, roofs and floors</h3><p>Applied by spraying or fogging between crop cycles.</p></div>
<div class="card"><p class="k">Post-harvest</p><h3>Produce washing</h3><p>1 tablet per 20 liters, 5 minutes, to help extend shelf life.</p></div>
<div class="card"><p class="k">Storage</p><h3>Silos, crates and equipment</h3><p>Disinfection of storage chambers, containers and machinery.</p></div>
</div>
<p class="src" style="margin-top:28px">Agricultural dosages provided separately</p>
</div>
<aside>One product for many tasks; only the dose changes. Mention it doesn’t leave chlorinated by-products. Photo: MiM Fathi / Pexels.</aside>
</section>"""

S['partner']=f"""<section id="partner" style="padding:0">
<img src="/_blob/429c8ab6c212e3258d1387ba8c327a50" alt="A woman and a young man wade through flood water carrying yellow jerrycans past village houses" style="position:absolute;left:1100px;top:0;width:820px;height:1080px;object-fit:cover">
<div style="position:absolute;left:0;top:0;width:1100px;height:1080px;padding:128px 96px 128px 128px;box-sizing:border-box">
<p class="eyebrow">Why partners choose AquaCore</p>
<h2>Built for the <span class="c">last mile.</span></h2>
<table class="t big">
<tr><td class="b" style="width:380px">No infrastructure</td><td>No pumps, power or trained operators</td></tr>
<tr><td class="b">Predictable cost</td><td>Easy to budget per person and per month</td></tr>
<tr><td class="b">Ready for emergencies</td><td>2-year shelf life to pre-position stock</td></tr>
<tr><td class="b">Light logistics</td><td>Bulk container supply to destination</td></tr>
<tr><td class="b">Backed by evidence</td><td>Lab reports and field programs in West Africa</td></tr>
<tr><td class="b">Support on site</td><td>Demonstrations and pilot programs</td></tr>
</table>
</div>
<aside>Position AquaCore as a complement to wells and infrastructure: it reaches people before the well exists, protects water after it, and keeps them safe when it breaks.</aside>
</section>"""
S['sdg']=f"""<section id="sdg" class="cyan">
<p class="eyebrow">UN Sustainable Development Goal 6</p>
<h1 style="font-size:120px;margin-top:80px">Safe water shouldn’t<br>depend on where<br>you’re born.</h1>
<p class="lede" style="margin-top:56px;font-size:32px">AquaCore supports SDG 6, clean water and sanitation for all: practical, affordable treatment that reaches families today.</p>
<aside>Close the evidence part on the mission. Then move to how we work together.</aside>
</section>"""
S['pilot']=f"""<section id="pilot" class="foot-pad fill">
<p class="eyebrow">Working together</p>
<h2>From first call <span class="c">to national scale.</span></h2>
<div class="cards" style="grid-template-columns:repeat(3,1fr)">
<div class="card rise"><p class="num">01</p><h3>Tell us your context</h3><p>Where, how many people, and what water they use today.</p></div>
<div class="card rise d1"><p class="num">02</p><h3>Pilot on site</h3><p>Demonstration and a pilot with your team and local authorities, with lab checks.</p></div>
<div class="card rise d2"><p class="num">03</p><h3>Scale up</h3><p>Region-by-region rollout with bulk supply and planned budgets.</p></div>
</div>
<p class="lede" style="margin-top:48px">Lab reports, technical sheet and safety data sheet available on request.</p>
{foot('pilot','')}
<aside>The ask: agree on a pilot. Collect location, number of people and water source.</aside>
</section>"""
S['contact']=f"""<section id="contact" style="padding:0">
<img src="/_blob/b5ec0922d2e1b9c2cd9ba01f23649800" alt="A nurse pours water from a yellow jerrycan into a white bucket in a clinic" style="position:absolute;left:1100px;top:0;width:820px;height:1080px;object-fit:cover">
<div style="position:absolute;left:0;top:0;width:1100px;height:1080px;padding:128px 96px 128px 128px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between">
{LOGO}
<div>
<p class="eyebrow">Contact</p>
<h2>Let’s bring <span class="c">safe water</span><br>to your region.</h2>
<p style="font-size:40px;color:#f2f0e9;font-weight:800;font-stretch:80%;text-transform:uppercase;margin-bottom:20px">Vicente Garcés</p>
<p>info@aquacoreglobal.com</p>
<p>+1 (786) 913-1919</p>
<p>aquacoreglobal.com · YouTube: AquaCore Tests</p>
</div>
<p class="src">AquaCore Global Technologies LLC · Danville, California, USA</p>
</div>
<aside>Thank them and offer the full lab reports and the technical sheet.</aside>
</section>"""

for k in sys.argv[1:]:
    open(f'project/slides/{k}.html','w').write(S[k])
