from pathlib import Path
import hashlib,json,base64,io
from PIL import Image
import numpy as np
import pipeline
R=Path(__file__).parent
sha=lambda b:hashlib.sha256(b).hexdigest()
GEN='2df3ea89-23f5-41b6-b3af-0553bf71bc15'
RECIPES=['Enterprise frame','Hero frame','Primary action','Secondary action','Production rail','Manager portrait frame','Navigation tab','Icon plate','Dialog frame','Prismatic divider','Corner ornament','Locked frame']
# Crop measured art bounds; reference atlas cell margins excluded. Decorative alpha key removes dark field, not an asserted true alpha original.
SPECS=[('corner',(806,679,915,785),(64,64),85),('divider',(397,788,757,847),(256,42),80),('portrait',(439,366,714,632),(96,96),85),('plate',(1219,378,1465,622),(96,96),85)]
def build():
 for d in ('references','masters','runtime'):(R/d).mkdir(exist_ok=True)
 atlas=(R/'frame_atlas.png').read_bytes();im=Image.open(io.BytesIO(atlas)).convert('RGB');assert im.size==(1536,1024)
 # Grid in actual source is not equally tall; measured dividers at y=344,653,985.
 ys=[8,345,654,985];xs=[7,385,769,1153,1530]
 refs=[]
 for i,name in enumerate(RECIPES):
  row,col=divmod(i,4);box=(xs[col]+3,ys[row]+3,xs[col+1]-3,ys[row+1]-3);p=R/'references'/f'{i+1:02d}.png';im.crop(box).save(p);refs.append({'name':name,'crop':list(box),'sha256':sha(p.read_bytes()),'file':str(p.relative_to(R))})
 assets=[];preview=[]
 for name,box,size,quality in SPECS:
  tile=im.crop(box).resize(size,Image.Resampling.LANCZOS);arr=np.array(tile);mx=arr.max(2).astype(float);alpha=np.clip((mx-15)/35,0,1)*255
  # The portrait is a frame, not a face. Keep inner aperture open. The plate intentionally retains the dark field behind its glyph.
  if name=='portrait':
   y,x=np.ogrid[:size[1],:size[0]];hole=((x-(size[0]-1)/2)/(size[0]*.34))**2+((y-(size[1]-1)/2)/(size[1]*.34))**2;alpha*=np.clip((hole-1)*10,0,1)
  if name=='plate':
   y,x=np.ogrid[:size[1],:size[0]];inside=(np.abs(x-(size[0]-1)/2)+np.abs(y-(size[1]-1)/2))<size[0]*.60;alpha=np.where(inside,255,alpha)
  tile=Image.fromarray(np.dstack([arr,alpha.round().astype('uint8')]),'RGBA');p=R/'masters'/f'{name}.png';tile.save(p)
  a={'id':f'mbf.gfx.frame.{name}.v1','master':str(p.relative_to(R)),'master_sha256':sha(p.read_bytes()),'kind':'raster','bucket':'materials_frames','size':list(size),'crop':[0,0,*size],'quality':quality,'status':'candidate_preview','provenance':{'origin':'generated atlas; cropped, keyed and resized','source':'frame_atlas.png','generation_id':GEN,'rights':'pending_review','source_crop':list(box),'lore_authority':'none'},'fallback':'#0F1526','semantic_role':'decorative','surface':name,'accessibility':'hidden in quiet and high contrast','state':'normal'}
  derivative,mime,ds=pipeline.derivative(a,R);rp=R/'runtime'/f'{name}.webp';rp.write_bytes(derivative)
  assets.append({**a,'runtime':str(rp.relative_to(R)),'raw_bytes':len(derivative),'derivative_sha256':sha(derivative),'generation_id':GEN,'rights':'pending_review'})
  # Deliberate preview-only projection, production compiler must not accept candidate art.
  preview.append({**a,'status':'fixture','provenance':{**a['provenance'],'rights':'fixture_only'}})
 manifest={'version':1,'direction':pipeline.DIRECTION,'assets':assets,'reference_crops':refs,'status':'candidate_preview_only'}
 (R/'manifest.json').write_text(pipeline.canonical(manifest));(R/'preview_manifest.json').write_text(pipeline.canonical({'version':1,'direction':pipeline.DIRECTION,'assets':preview}))
 css,receipt=pipeline.compile_assets({'version':1,'direction':pipeline.DIRECTION,'assets':preview},R,fixture=True);(R/'frames.css').write_text(css)
 mats=(R/'materials.css').read_text();components=(R/'components.css').read_text();combined=len((mats+css+components).encode());assert combined<=60000
 baseline=(R/'Multiversal_MBF_01D_Tester.html').read_bytes();assert sha(baseline)=='c9b738ddaec3dd005fc226aaa6a1528e021da77eb34fcbc4acb6943912c6d10c'
 lab='Multiversal_MBF_GFX04_Component_Lab.html';html=(R/'lab_template.html').read_text().replace('/*ASSETS*/',mats+css+components).replace('/*RECIPES*/',''.join(f'<div>{x}</div>' for x in RECIPES));(R/lab).write_text(html)
 rec={'cycle':'MBF-GFX-04','status':'candidate_preview_only','atlas_sha256':sha(atlas),'atlas_dimensions':list(im.size),'generation_id':GEN,'reference_crops':len(refs),'recipes':len(RECIPES),'assets':assets,'lab':lab,'lab_sha256':sha((R/lab).read_bytes()),'lab_bytes':(R/lab).stat().st_size,'baseline_sha256':sha(baseline),'baseline_bytes':len(baseline),'combined_material_frame_bytes':combined,'material_css_bytes':len(mats.encode()),'frame_asset_css_bytes':len(css.encode()),'component_css_bytes':len(components.encode()),'frame_raw_bytes':sum(a['raw_bytes'] for a in assets),'bucket_limit':60000,'production_approval':'pending GFX-08','compiler':receipt,'limitations':['No final game integration; 01D unchanged','Alpha keyed from opaque generated source; not original transparency','Scalable CSS geometry intentionally simplified compared with elaborate concept sheet','Physical device and assistive technology tests not run']}
 (R/'local_receipt.json').write_text(pipeline.canonical(rec));return rec
if __name__=='__main__':print(json.dumps({k:v for k,v in build().items() if k not in ('assets','compiler')},indent=2))
