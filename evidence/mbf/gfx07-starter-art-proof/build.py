from pathlib import Path
import json,copy,base64,html,re
from pipeline import sha,canonical,derivative,compile_assets,DIRECTION
from PIL import Image
R=Path(__file__).resolve().parent
OPS=[('commerce','Market stall','Stall steward','commerce','Sell everyday goods to travelers.','unlocked'),('mining','Mineral prospecting','Prospecting foreman','mining','Recover valuable minerals from the frontier.','unlocked'),('outpost','Trade outpost','Outpost factor','commerce','Stock a frontier trading post.','locked'),('quarry','Frontier quarry','Quarry overseer','mining','Extract stone and mineral deposits.','locked')]
GEN='bf9dd10e-7db9-4f66-922d-acd7a8d608d5'
master='masters/atlas.png';raw=(R/master).read_bytes();im=Image.open(R/master);assert im.size==(1774,887)
# The generated 4 x 2 atlas has dark gutters. A 410px square avoids them.
rows=[]
for i,(op,name,manager,family,description,state) in enumerate(OPS):
 for j,role in enumerate(['operation','manager']):
  cx=round((i+.5)*im.width/4);cy=round((j+.5)*im.height/2);crop=[cx-205,cy-205,cx+205,cy+205];size=[224,224] if role=='operation' else [144,144]
  a={'id':f'mbf.gfx.{role}.{op}.v1','operation':op,'role':role,'label':name if role=='operation' else manager,'kind':'raster','bucket':'enterprise_reality_art' if role=='operation' else 'manager_portraits','master':master,'master_sha256':sha(raw),'crop':crop,'size':size,'status':'candidate_preview','provenance':{'origin':'generated matched atlas, cropped and compressed','source':master,'rights':'pending_review','generation_id':GEN,'lore_authority':'generic fictional operation or occupational character; no canonical species or named character claim'},'fallback':'#0B1020','semantic_role':'decorative adjacent to live label','surface':role,'accessibility':'hide in quiet and contrast; vector and text fallback','state':'shared across locked/unlocked/upgraded','target_raw_bytes':12000 if role=='operation' else 6500}
  for q in range(90,29,-5):
   a['quality']=q;data,_,_=derivative(a,R)
   if len(data)<=a['target_raw_bytes']:break
  else:raise ValueError(a['id']+' budget exceeded')
  dest=f'runtime/{role}_{op}.webp';(R/dest).write_bytes(data);a.update(runtime=dest,raw_bytes=len(data),derivative_sha256=sha(data));rows.append(a)
manifest={'version':1,'direction':DIRECTION,'assets':rows,'atlas':{'sha256':sha(raw),'dimensions':list(im.size),'generation_id':GEN,'model':'OpenAI image generation, exact model version unavailable'},'approval':'candidate preview only; GFX-08 integrated review and release rights pending'}
preview=copy.deepcopy(manifest)
for a in preview['assets']:a['status']='fixture';a['provenance']['rights']='fixture_only'
css,receipt=compile_assets(preview,R,fixture=True,baseline_bytes=(R/'Multiversal_MBF_01D_Tester.html').stat().st_size)
for f,v in [('manifest.json',manifest),('preview_manifest.json',preview),('compile_receipt.json',receipt),('runtime_assets.json',{a['id']:base64.b64encode((R/a['runtime']).read_bytes()).decode() for a in rows})]:(R/f).write_text(canonical(v))
(R/'starter_art.css').write_text(css)
# Reuse exact GFX-05 icon symbol geometry for operation fallback; generic person is authored.
symbols=(R/'fallback_symbols.svg').read_text()
def icon(f):return f'<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-enterprise-{f}"/></svg>'
labels={'locked':'Locked · Purchase first unit','unlocked':'Unlocked · Level 1','upgraded':'Upgraded · Level 10 (preview)'}
cards=[]
for op,name,manager,family,description,state in OPS:
 av=f'--mbf-gfx-operation-{op}-v1';pv=f'--mbf-gfx-manager-{op}-v1'
 options=''.join(f'<option value="{k}"'+(' selected' if k==state else '')+f'>{k.title()}</option>' for k in labels)
 cards.append(f'''<article class="card" data-op="{op}" data-state="{state}"><div class="art" style="--op-art:var({av},none)" data-image="--op-art" data-loaded="false"><span class="fallback">{icon(family)}<span>{family.title()} artwork</span></span></div><div class="copy"><div class="eyebrow">{family.title()}</div><h2>{name}</h2><p class="muted">{description}</p><span class="tag" role="status">{labels[state]}</span><label class="state-label" for="state-{op}">Visual state</label><select id="state-{op}">{options}</select><div class="manager"><div class="portrait" style="--portrait-art:var({pv},none)" data-image="--portrait-art" data-loaded="false"><span class="fallback"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="7" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 22v-3a8 8 0 0 1 16 0v3" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></span></div><div><span class="muted">Manager role</span><h3>{manager}</h3><span class="muted">Generic portrait</span></div></div></div></article>''')
(R/'cards.html').write_text(''.join(cards))
page=(R/'lab_template.html').read_text().replace('/*MATERIALS*/',(R/'materials.css').read_text()).replace('/*FRAMES*/',(R/'frames.css').read_text()).replace('/*ART*/',css).replace('<!--SYMBOLS-->',symbols).replace('<!--CARDS-->',''.join(cards))
(R/'Multiversal_MBF_GFX07_Starter_Art_Lab.html').write_text(page)
print(json.dumps({'assets':[(a['id'],a['size'],a['raw_bytes'],a['quality']) for a in rows],'buckets':receipt['bucket_bytes'],'css':receipt['css_bytes'],'lab':len(page.encode())},indent=2))
