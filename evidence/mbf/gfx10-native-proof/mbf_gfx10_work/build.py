from pathlib import Path
import re,json,hashlib
P=Path(__file__).resolve().parent; root=P.parent
src=(root/'Multiversal_MBF_03D_Tester.html').read_text(); sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
assert sha(src)=='ed35cf7af62be6e3fb7434225dfb872db955abaf6e4b47da6de64618d0347fcb'
# Hand-authored emblems: shared dark field, individual silhouettes and consistent stroke vocabulary.
kits={
'Mercenary':('#FF9AA9','Timed contracts • protection and response',['escort','security','response']),
'Exploration':('#C1ADFF','Expeditions • surveys and discovery',['survey','recon','expedition']),
'Magic':('#D5B1FF','Enchantments • runes and arcane commissions',['enchanter','rune','sanctum']),
'Science':('#81E3F4','Experiments • applied and theoretical research',['laboratory','institute','observatory']),
'Criminal':('#F3A6CD','Fictional assignments • heat and mandatory cooldown',['shadow_market','shadow_network','syndicate']),
'Paranormal':('#BDB5FF','Anomaly investigations • reserve and stabilization',['anomaly_station','anomaly_vault','rift_center'])}
paths={
'escort':'M48 17L72 27V48Q69 66 48 78Q27 66 24 48V27Z M48 33V61 M38 43L48 33L58 43 M33 59L48 68L63 59',
'security':'M23 73V31L48 18L73 31V73Z M32 32V45H64V32 M40 73V55H56V73 M20 73H76 M32 49H64',
'response':'M48 19L74 34V62L48 77L22 62V34Z M41 30H55V41H66V55H55V66H41V55H30V41H41Z',
'survey':'M22 27L42 20L57 29L74 22V68L57 75L42 66L22 73Z M42 20V66 M57 29V75 M30 55L37 41L50 48L65 34',
'recon':'M21 51Q48 20 75 51Q48 81 21 51Z M48 38A13 13 0 1 0 48 64A13 13 0 1 0 48 38 M48 18V27 M48 75V82 M15 51H22 M74 51H81',
'expedition':'M48 16L65 43L64 64L48 75L32 64L31 43Z M48 16V75 M31 43L21 65L32 64 M65 43L75 65L64 64 M42 78L48 87L54 78 M42 43H54',
'enchanter':'M25 64L62 27L69 34L32 71Z M57 22L66 13L75 22L66 31Z M25 27V43 M17 35H33 M66 52V70 M57 61H75',
'rune':'M48 18L72 32V64L48 78L24 64V32Z M48 30V66 M48 32L62 43L48 54L34 43Z M34 60L48 48L62 60',
'sanctum':'M20 73H76 M25 68V38L48 20L71 38V68 M34 68V44H43V68 M53 68V44H62V68 M48 12V24 M42 18H54 M44 68V55H52V68',
'laboratory':'M36 20H60 M40 20V40L24 68Q22 75 32 75H64Q74 75 72 68L56 40V20 M33 54H63 M43 62H49 M52 68H58',
'institute':'M20 72H76 M25 68V35L48 22L71 35V68 M30 40H66 M34 46V64 M48 46V64 M62 46V64 M43 31H53 M22 72H74',
'observatory':'M20 70H76 M29 69V55Q29 36 48 36Q67 36 67 55V69 M48 36L64 20L77 33L61 49 M60 25L72 37 M25 55H67 M43 69V59H53V69',
'shadow_market':'M21 36L28 22H68L75 36V44H21Z M28 44V72H68V44 M36 50V63H60V50 M48 22V44 M21 72H75 M39 57H57',
'shadow_network':'M48 23L25 44L35 72H61L71 44Z M48 23V48 M25 44L48 48L71 44 M35 72L48 48L61 72 M43 43H53V53H43Z',
'syndicate':'M24 74V35L35 27V17H61V27L72 35V74Z M34 39H42V47H34Z M54 39H62V47H54Z M34 55H42V63H34Z M54 55H62V63H54Z M44 74V62H52V74 M20 74H76',
'anomaly_station':'M22 69V34H74V69Z M34 34V24H62V34 M48 42L61 51L48 60L35 51Z M29 69V77 M67 69V77 M18 77H78 M48 45V57',
'anomaly_vault':'M24 27L35 16H61L72 27V69L61 80H35L24 69Z M35 34H61V62H35Z M48 34V62 M35 48H61 M18 42H24 M72 42H78',
'rift_center':'M48 16A32 32 0 1 0 48 80A32 32 0 1 0 48 16 M48 26L58 39L48 48L38 57L48 70 M26 48H34 M62 48H70 M48 16V24 M48 72V80'}
assert set(paths)=={x for _,_,ids in kits.values() for x in ids}
symbols={}
for dom,(accent,_,ids) in kits.items():
 for id in ids:
  symbols[id]=f'<symbol id="g10-{id}" viewBox="0 0 96 96"><circle cx="48" cy="48" r="43" fill="#10182b" stroke="{accent}" stroke-opacity=".65"/><circle cx="48" cy="48" r="39" fill="none" stroke="#655b80" stroke-dasharray="2 5"/><path d="{paths[id]}" fill="none" stroke="{accent}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M12 48H17M79 48H84M48 8V12M48 84V88" stroke="#e5c788" stroke-width="1.3"/></symbol>'
symbols['heat']='<symbol id="g10-heat" viewBox="0 0 24 24"><path d="M12 2L23 21H1Z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 8V14M12 17V18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></symbol>'
symbols['reserve']='<symbol id="g10-reserve" viewBox="0 0 24 24"><path d="M12 2L22 6V12Q21 19 12 22Q3 19 2 12V6Z M12 7L16 12L12 17L8 12Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></symbol>'
css='''\n/* GFX10: reusable operation symbols, themed headers and semantic hazards. */
body[data-gfx=rich] .operation .gfx-art[data-g10=true]{height:clamp(108px,12vw,150px)}
body[data-gfx=rich] .gfx-art .gfx10-emblem{max-width:140px;max-height:130px;padding:7px}
.gfx-art[data-g10=true] .gfx-fallback{visibility:hidden}.gfx-fallback-on .gfx-art[data-g10=true] .gfx-fallback{visibility:visible!important}
.gfx09-header[data-g10=true] .gfx09-header-art svg{max-width:104px;max-height:100px;padding:4px}.gfx-fallback-on .gfx09-header[data-g10=true] .gfx09-header-art{display:none}
.gfx10-hazard-icon{width:22px;height:22px;flex:0 0 22px;display:inline-block;vertical-align:middle;margin-inline-end:.3rem}
.hazard-box[data-g10-kind=heat]{border-inline-start:3px solid #f3a6cd}.hazard-box[data-g10-kind=heat] .gfx10-hazard-icon{color:#f3a6cd}
.hazard-box[data-g10-kind=reserve]{border-inline-start:3px dashed #bdb5ff}.hazard-box[data-g10-kind=reserve] .gfx10-hazard-icon{color:#bdb5ff}
body[data-gfx=contrast] .hazard-box[data-g10-kind]{border-inline-start-color:currentColor}body[data-gfx=contrast] .gfx10-hazard-icon{color:currentColor!important}
'''
js='''(()=>{'use strict';const kits=KITS,ns='http://www.w3.org/2000/svg',ids=new Set(Object.values(kits).flatMap(k=>k[2]));function glyph(id,small=false){const svg=document.createElementNS(ns,'svg'),u=document.createElementNS(ns,'use');svg.setAttribute('viewBox',small?'0 0 24 24':'0 0 96 96');svg.setAttribute('aria-hidden','true');u.setAttribute('href','#g10-'+id);svg.append(u);return svg;}for(const op of document.querySelectorAll('.operation')){const id=op.dataset.operation;if(!ids.has(id))continue;const art=op.querySelector('.gfx-art'),g=glyph(id);g.classList.add('gfx09-illustration','gfx10-emblem');art.prepend(g);art.dataset.vector='true';art.dataset.g10='true';const hazard=op.querySelector('.hazard-box');if(hazard){const kind=MBF.definitions[id].domain==='Criminal'?'heat':'reserve';hazard.dataset.g10Kind=kind;const icon=glyph(kind,true);icon.classList.add('gfx10-hazard-icon');hazard.querySelector('[data-part=hazard-name]').before(icon);}}const f=document.querySelector('.filters'),h=document.querySelector('.gfx09-header'),title=h.querySelector('h2'),p=h.querySelector('p'),v=h.querySelector('.gfx09-header-art');function update(){const d=f.querySelector('[aria-pressed="true"]')?.dataset.filter,k=kits[d];if(!k){delete h.dataset.g10;return;}h.dataset.g10='true';h.hidden=false;title.textContent=d;p.textContent=k[1];h.style.setProperty('--g09-accent',k[0]);v.replaceChildren(...k[2].slice(0,2).map(id=>glyph(id)));}new MutationObserver(update).observe(f,{subtree:true,attributes:true,attributeFilter:['aria-pressed']});update();})();'''.replace('KITS',json.dumps(kits,separators=(',',':')))
svg='<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden">'+''.join(symbols.values())+'</svg>'
out=src.replace('<title>Multiversal: Beyond Fortune · MBF-03D</title>','<title>Multiversal: Beyond Fortune · MBF-GFX-10</title>',1).replace('</style>',css+'</style>',1).replace('<body data-gfx="rich" data-nav="compact">','<body data-gfx="rich" data-nav="compact">'+svg,1).replace('</body></html>','<script id="gfx10-presentation">'+js+'</script></body></html>',1)
script=lambda s:re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)
assert script(out)[:-1]==script(src) and len(out.encode())<1000000
(root/'Multiversal_MBF_GFX10_Tester.html').write_text(out)
manifest={'cycle':'MBF-GFX-10','baseline_sha256':sha(src),'candidate_sha256':sha(out),'baseline_bytes':len(src.encode()),'candidate_bytes':len(out.encode()),'additional_svg_bytes':len(svg.encode()),'additional_css_bytes':len(css.encode()),'additional_js_bytes':len(js.encode()),'preserved_scripts':len(script(src)),'assets':[{'id':'g10-'+id,'bytes':len(x.encode()),'sha256':sha(x),'source':'authored SVG symbol','rights':'candidate, final review pending'} for id,x in symbols.items()],'headers':kits,'limitations':'Authored emblems, not painted art. No final rights or human/AT approval. No mechanics change.'}
(P/'manifest.json').write_text(json.dumps(manifest,indent=2));print({k:v for k,v in manifest.items() if k not in ['assets','headers']})
