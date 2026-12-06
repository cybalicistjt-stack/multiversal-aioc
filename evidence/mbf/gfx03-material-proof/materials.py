"""GFX-03: crop generated atlas, feather opposite edges, compile preview-only WebP tiles."""
import pathlib,json,io,copy,hashlib
import numpy as np
from PIL import Image
from pipeline import compile_assets,derivative,canonical,sha
NAMES=['Cosmic void','Polished obsidian','Recessed stone-metal','Elevated indigo','Spectral glass','Archival ceramic']
GEN_ID='99455f94-bbc6-4c31-a7da-09a0a6ea46c4'

def seam_metrics(im):
 a=np.asarray(im.convert('RGB'),dtype=float)
 x=np.abs(a[:,0]-a[:,-1]);y=np.abs(a[0]-a[-1]);return {'horizontal_mean':round(float(x.mean()),3),'vertical_mean':round(float(y.mean()),3),'horizontal_p95':round(float(np.percentile(x,95)),3),'vertical_p95':round(float(np.percentile(y,95)),3)}
def luminance(a):
 a=np.asarray(a,dtype=float)/255;z=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);return z @ np.array([.2126,.7152,.0722])
def contrast_min(im,fg):
 f=luminance([int(fg[i:i+2],16) for i in (1,3,5)]);b=luminance(np.asarray(im.convert('RGB')));return round(float(np.min((np.maximum(f,b)+.05)/(np.minimum(f,b)+.05))),3)
def periodic(im,band=32):
 a=np.asarray(im.convert('RGB'),dtype=float).copy()
 # Blend corresponding opposing edge strips to their mean, strongest at seam.
 # Both axes are processed so all four corners agree. Interior stays unchanged.
 for axis in (1,0):
  z=np.moveaxis(a,axis,0)
  for i in range(band):
   w=(1+np.cos(np.pi*i/band))/2
   left=z[i].copy();right=z[-1-i].copy();avg=(left+right)/2
   z[i]=left*(1-w)+avg*w;z[-1-i]=right*(1-w)+avg*w
 return Image.fromarray(np.rint(a).clip(0,255).astype('uint8'))

def build(root):
 root=pathlib.Path(root); briefs=json.loads((root/'GFX03_Briefs.json').read_text());raw=(root/'atlas.png').read_bytes();atlas=Image.open(io.BytesIO(raw)).convert('RGB');assert atlas.size==(1536,1024)
 for folder in ('crops','masters','tiles','seam_checks'):(root/folder).mkdir(exist_ok=True)
 m={'version':1,'direction':briefs['direction'],'status':'generated_candidate_preview_only','source_atlas':{'file':'atlas.png','sha256':sha(raw),'dimensions':list(atlas.size),'generation_id':GEN_ID,'model':'OpenAI image generation (exact model version not supplied)','date':'2026-12-06','prompt_available':False,'brief':briefs['global_prompt_constraints']},'assets':[]}
 for i,b in enumerate(briefs['planned_assets']):
  x=(i%3)*512;y=(i//3)*512;box=[x+4,y+4,x+508,y+508];name=b['id'].split('.')[-2];crop=atlas.crop(box);crop.save(root/f'crops/{name}.png');master=periodic(crop);master.save(root/f'masters/{name}.png')
  a={'id':b['id'],'name':NAMES[i],'master':f'masters/{name}.png','master_sha256':sha((root/f'masters/{name}.png').read_bytes()),'source_crop_sha256':sha((root/f'crops/{name}.png').read_bytes()),'atlas_crop':box,'crop':[0,0,504,504],'kind':'raster','bucket':'materials_frames','size':b['runtime_size'],'status':'candidate_preview','provenance':{'origin':'generated image; cropped and edge-feathered','source':'atlas.png#'+GEN_ID,'rights':'pending_release_review','generation_brief':b['subject'],'lore_authority':'generic non-canon material'},'fallback':b['fallback'],'semantic_role':'decorative','surface':b['placement'],'accessibility':'opaque fallback in quiet and high contrast','state':'normal','target_raw_bytes':b['target_raw_bytes'],'derivative':f'tiles/{name}.webp','processing':'4px atlas-cell inset; 32px cosine opposing-edge blend, both axes; Lanczos resize; WebP'}
  # Preserve quality where possible, within budget, seam and contrast gates.
  for quality in (90,85,80,75,70,65,60,55,50,45,40,35,30):
   a['quality']=quality;data,_,_=derivative(a,root);im=Image.open(io.BytesIO(data)).convert('RGB');sm=seam_metrics(im);cr=contrast_min(im,'#A2B2CC')
   if len(data)<=a['target_raw_bytes'] and max(sm.values())<=6 and cr>=4.5:break
  else:raise ValueError(f'{name}: quality gates failed {len(data)} {sm} {cr}')
  (root/a['derivative']).write_bytes(data);a.update(derivative_sha256=sha(data),raw_bytes=len(data),seams=sm,min_contrast_secondary=cr,min_contrast_primary=contrast_min(im,'#F1F5FF'),source_seams=seam_metrics(crop))
  n=im.width;tiled=Image.new('RGB',(n*3,n*3));
  for row in range(3):
   for col in range(3):tiled.paste(im,(col*n,row*n))
  tiled.save(root/f'seam_checks/{name}_3x3.png');m['assets'].append(a)
 # Deliberately isolate candidate art in the fixture compiler mode. The actual manifest
 # remains unapproved and is rejected by production compilation.
 preview=copy.deepcopy(m)
 for a in preview['assets']:
  a['status']='fixture';a['provenance']['rights']='fixture_only';a['provenance']['original_rights']='pending_release_review'
 css,r=compile_assets(preview,root,fixture=True,baseline_bytes=(root/'Multiversal_MBF_01D_Tester.html').stat().st_size)
 for row in r['assets']:
  a=next(a for a in m['assets'] if a['id']==row['id']);assert row['derivative_sha256']==a['derivative_sha256']
 r['purpose']='generated candidate preview only; fixture-mode projection, not production approval';r['baseline_sha256']=sha((root/'Multiversal_MBF_01D_Tester.html').read_bytes())
 (root/'manifest.json').write_text(canonical(m));(root/'preview_manifest.json').write_text(canonical(preview));(root/'assets.css').write_text(css);(root/'compile_receipt.json').write_text(canonical(r));return m,r,css
if __name__=='__main__':
 m,r,_=build(pathlib.Path(__file__).parent);print(json.dumps({'tiles':[(a['name'],a['raw_bytes'],a['seams'],a['min_contrast_secondary']) for a in m['assets']], 'css_bytes':r['css_bytes']},indent=2))
