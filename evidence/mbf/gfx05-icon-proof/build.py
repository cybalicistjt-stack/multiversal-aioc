from pathlib import Path
from PIL import Image,ImageOps
import hashlib,base64,json,html,io,shutil
R=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
for p in ('svg','references','runtime'): (R/p).mkdir(exist_ok=True)
rows=[];symbols=[];palette={'enterprise':'#FFC44D','navigation':'#B6A2FF','action':'#C8D3E6','status':'#C8D3E6','currency':'#FFC44D'}
colors=['#FFC44D','#00E0A6','#FFC44D','#00D4FF','#FF748A','#FF83CD','#B6A2FF','#00D4FF','#00D4FF','#00E0A6','#FF83CD','#FFC44D','#FF83CD','#00D4FF','#00E0A6','#B6A2FF']
for line in (R/'icons.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 family,key,label,d=line.split('|');id=f'mbf.gfx.icon.{family}.{key}.v1';sid=f'i-{family}-{key}';geom=f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{geom}</svg>\n';path=f'svg/{sid}.svg';(R/path).write_text(svg);color=colors[len(rows)] if family=='enterprise' else palette[family]
 rows.append(dict(id=id,symbol=sid,family=family,label=label,svg=path,sha256=sha(svg.encode()),geometry_sha256=sha(geom.encode()),accent=color,provenance={'origin':'authored SVG; generated atlas silhouette reference' if family=='enterprise' else 'authored SVG','rights':'pending_review','generation_id':'7d89ea30-2ac2-49a8-85c1-af0469240531' if family=='enterprise' else None},status='candidate_preview',fallback=label,semantic_role='decorative next to live label'))
 symbols.append(f'<symbol id="{sid}" viewBox="0 0 24 24">{geom}</symbol>')
sprite='<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden">'+''.join(symbols)+'</svg>'
(R/'symbols.svg').write_text(sprite)
im=Image.open(R/'atlas.png').convert('RGB');W,H=im.size;illustrations=[];css=[]
for i,r in enumerate(rows[:16]):
 x,y=i%4,i//4;crop=[round(x*W/4),round(y*H/4),round((x+1)*W/4),round((y+1)*H/4)];src=im.crop(crop);name=r['symbol'];ref=f'references/{name}.png';src.save(R/ref);small=ImageOps.pad(src,(64,64),method=Image.Resampling.LANCZOS,color=(5,5,8));buf=io.BytesIO();small.save(buf,'WEBP',quality=72,method=6);data=buf.getvalue();b64=base64.b64encode(data).decode();runtime=f'runtime/{name}.webp';(R/runtime).write_bytes(data);css.append(f'.art-{name}{{background-image:url("data:image/webp;base64,{b64}")}}');illustrations.append(dict(id=r['id'].replace('.icon.','.illustration.'),icon_id=r['id'],crop=crop,reference=ref,reference_sha256=sha((R/ref).read_bytes()),runtime=runtime,sha256=sha(data),bytes=len(data),base64=b64,dimensions=[64,64],status='candidate_preview',rights='pending_review'))
style='\n'.join(css)+'\n';(R/'icons.css').write_text(style)
manifest=dict(schema_version=1,direction='illustrated-multiverse-cosmic-frame-v1',atlas={'sha256':sha((R/'atlas.png').read_bytes()),'dimensions':[W,H],'generation_id':'7d89ea30-2ac2-49a8-85c1-af0469240531'},icons=rows,illustrations=illustrations,embedded_bytes=len(sprite.encode())+len(style.encode()),budget=60000,approval='candidate preview only; GFX-08 integrated approval pending')
assert manifest['embedded_bytes']<=60000,manifest['embedded_bytes'];(R/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
def glyph(r,size):return f'<svg class="glyph" width="{size}" height="{size}" aria-hidden="true"><use href="#{r["symbol"]}"/></svg>'
sections=[]
for fam,title in [('enterprise','Enterprise identities'),('navigation','Navigation'),('action','Economy and actions'),('status','Status and feedback'),('currency','Arcade credit emblem')]:
 cards=[]
 for r in [r for r in rows if r['family']==fam]:
  art=f'<span class="art art-{r["symbol"]}" aria-hidden="true"></span>' if fam=='enterprise' else ''
  cards.append(f'<button class="tile" data-id="{r["id"]}" aria-pressed="false" style="--accent:{r["accent"]}">{art}<span class="sizes">'+''.join(glyph(r,s) for s in (16,24,32))+f'</span><span class="name">{html.escape(r["label"])}</span></button>')
 sections.append(f'<section data-family="{fam}"><h2>{title}</h2><div class="tiles">'+''.join(cards)+'</div></section>')
template=(R/'lab_template.html').read_text();lab=template.replace('@@SPRITE@@',sprite).replace('@@ART@@',style).replace('@@SECTIONS@@',''.join(sections)).replace('@@BYTES@@',f"{manifest['embedded_bytes']:,}")
(R/'Multiversal_MBF_GFX05_Icon_Lab.html').write_text(lab)
print(json.dumps({'icons':len(rows),'illustrations':len(illustrations),'raw_art_bytes':sum(r['bytes'] for r in illustrations),'embedded_bytes':manifest['embedded_bytes'],'lab_bytes':len(lab.encode()),'lab_sha256':sha(lab.encode())},indent=2))
