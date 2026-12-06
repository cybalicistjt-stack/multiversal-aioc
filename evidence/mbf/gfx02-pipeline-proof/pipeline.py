"""MBF GFX-02: deterministic local derivative compiler. Python 3.11+, Pillow 12.3.0.
Fixture mode is explicitly separate from production; no remote resource access.
"""
import argparse, base64, hashlib, io, json, math, pathlib, re, xml.etree.ElementTree as ET
from PIL import Image

DIRECTION='illustrated-multiverse-cosmic-frame-v1'
BUDGET={'icons_svg':60000,'materials_frames':60000,'backgrounds_heroes':180000,'enterprise_reality_art':130000,'manager_portraits':80000,'reward_arcade_art':40000}
ID=re.compile(r'mbf\.gfx\.[a-z0-9_]+(?:\.[a-z0-9_]+)*\.v[1-9][0-9]*\Z')
HEX=re.compile(r'#[0-9a-fA-F]{6}\Z')
SVG_NS='{http://www.w3.org/2000/svg}'
TAGS={'svg','g','path','rect','circle','ellipse','line','polyline','polygon'}
ATTRS={'viewBox','width','height','d','x','y','x1','y1','x2','y2','cx','cy','r','rx','ry','points','fill','stroke','stroke-width','stroke-linecap','stroke-linejoin','opacity','fill-opacity','stroke-opacity','fill-rule','transform'}

def sha(data):return hashlib.sha256(data).hexdigest()
def canonical(obj):return json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=True)+'\n'
def require(ok,msg):
 if not ok:raise ValueError(msg)
def intlist(v,n):return isinstance(v,list) and len(v)==n and all(type(x) is int for x in v)
def safe_master(root,name):
 require(isinstance(name,str) and not pathlib.Path(name).is_absolute(),'master path must be relative')
 p=(root/name).resolve();require(p.is_relative_to(root.resolve()) and p.is_file(),'master outside root or missing');return p

def derivative(a,root):
 raw=safe_master(root,a['master']).read_bytes();require(len(raw)<=32_000_000,'master too large');require(sha(raw)==a['master_sha256'],'master hash mismatch')
 size=a['size'];require(intlist(size,2) and all(1<=v<=2048 for v in size),'invalid size')
 if a['kind']=='svg':
  require(len(raw)<=128000 and not re.search(rb'<!|<\?',raw,re.I),'SVG declarations forbidden')
  try:tree=ET.fromstring(raw)
  except ET.ParseError as e:raise ValueError('invalid SVG') from e
  require(tree.tag==SVG_NS+'svg' and tree.get('viewBox'),'SVG root/viewBox required')
  try: box=[float(v) for v in re.split(r'[ ,]+',tree.get('viewBox').strip())]
  except ValueError as e:raise ValueError('invalid SVG viewBox') from e
  require(len(box)==4 and all(math.isfinite(v) for v in box) and box[2]>0 and box[3]>0 and math.isclose(box[2]*size[1],box[3]*size[0]),'SVG aspect mismatch')
  for key,num in [('width',size[0]),('height',size[1])]:
   if key in tree.attrib:require(tree.get(key)==str(num),'SVG dimension mismatch')
  for node in tree.iter():
   require(node.tag.startswith(SVG_NS) and node.tag[len(SVG_NS):] in TAGS,'unsupported SVG element')
   require(not (node.text or '').strip() and not (node.tail or '').strip(),'SVG text forbidden')
   for k,v in node.attrib.items():
    require(k in ATTRS and not re.search(r'url\s*\(|[<>&;]|https?:|data:|javascript:',v,re.I),'unsafe SVG attribute')
    if k in ('fill','stroke'):require(v in ('none','currentColor') or bool(HEX.fullmatch(v)),'unsupported SVG paint')
    require('\\' not in v,'SVG escapes forbidden')
  # SVG input bytes retained exactly. No scripts, text, references, fonts or filters.
  return raw,'image/svg+xml',size
 require(a['kind']=='raster','unsupported kind')
 quality=a.get('quality');require(type(quality) is int and 30<=quality<=95,'invalid WebP quality')
 try:
  with Image.open(io.BytesIO(raw)) as im:
   require(im.width*im.height<=40_000_000 and getattr(im,'n_frames',1)==1,'invalid master dimensions/animation')
   crop=a.get('crop');require(intlist(crop,4) and 0<=crop[0]<crop[2]<=im.width and 0<=crop[1]<crop[3]<=im.height,'invalid crop')
   require((crop[2]-crop[0])*size[1]==(crop[3]-crop[1])*size[0],'crop aspect mismatch')
   im=im.crop(crop).convert('RGBA' if 'A' in im.getbands() or 'transparency' in im.info else 'RGB').resize(tuple(size),Image.Resampling.LANCZOS)
   out=io.BytesIO();im.save(out,format='WEBP',quality=quality,method=6,exact=True);return out.getvalue(),'image/webp',size
 except (OSError,Image.DecompressionBombError) as e:raise ValueError('invalid raster') from e

def compile_assets(manifest,root,*,fixture=False,total_limit=1_000_000,baseline_bytes=42678):
 require(manifest.get('version')==1 and manifest.get('direction')==DIRECTION and isinstance(manifest.get('assets'),list),'manifest schema/direction mismatch')
 require(type(total_limit) is int and type(baseline_bytes) is int and 0<=baseline_bytes<=total_limit<=1_000_000,'invalid total budget')
 root=pathlib.Path(root);seen=set();blobs={};rows=[];bucket_bytes={k:0 for k in BUDGET};lines=[]
 required={'id','master','master_sha256','kind','bucket','size','status','provenance','fallback','semantic_role','surface','accessibility','state'}
 for a in sorted(manifest['assets'],key=lambda x:x.get('id','')):
  require(required<=a.keys(),'missing asset fields');aid=a['id'];require(isinstance(aid,str) and ID.fullmatch(aid) and aid not in seen,'invalid or duplicate ID');seen.add(aid)
  require(a['bucket'] in BUDGET and HEX.fullmatch(a['fallback']),'invalid bucket/fallback')
  p=a['provenance'];require(isinstance(p,dict) and all(isinstance(p.get(k),str) and p[k].strip() for k in ['origin','rights','source']),'missing provenance')
  require(all(isinstance(a[k],str) and a[k].strip() for k in ['semantic_role','surface','accessibility','state']),'missing role/state metadata')
  require((fixture and a['status']=='fixture' and p['rights']=='fixture_only') or (not fixture and a['status']=='approved_runtime' and p['rights']=='cleared' and a.get('approval_ref')),'asset not eligible for selected build')
  data,mime,size=derivative(a,root);digest=sha(data);key=(mime,digest);var='--mbf-blob-'+digest;alias='--'+aid.replace('.','-');new=key not in blobs
  if new:
   payload=base64.b64encode(data).decode('ascii');line=f'{var}:url("data:{mime};base64,{payload}");\n';blobs[key]=line;bucket_bytes[a['bucket']]+=len(line.encode());lines.append(line)
  line=f'{alias}:var({var},none);\n{alias}-fallback:{a["fallback"]};\n';lines.append(line);bucket_bytes[a['bucket']]+=len(line.encode())
  rows.append({'id':aid,'master_sha256':a['master_sha256'],'derivative_sha256':digest,'dimensions':size,'mime':mime,'raw_bytes':len(data),'base64_bytes':4*((len(data)+2)//3),'unique_payload':new,'bucket':a['bucket'],'css_alias':alias,'fallback':a['fallback'],'provenance':p,'status':a['status']})
 css=':root{\n'+''.join(lines)+'}\n';n=len(css.encode());require(all(bucket_bytes[k]<=BUDGET[k] for k in BUDGET),'bucket budget exceeded');require(baseline_bytes+n<=total_limit,'embedded budget exceeded')
 return css,{'schema_version':1,'fixture_mode':fixture,'direction':DIRECTION,'unique_derivatives':len(blobs),'asset_count':len(rows),'css_bytes':n,'baseline_bytes':baseline_bytes,'baseline_plus_css_bytes':baseline_bytes+n,'total_limit':total_limit,'bucket_bytes':bucket_bytes,'assets':rows}

def main():
 p=argparse.ArgumentParser();p.add_argument('manifest',type=pathlib.Path);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--fixture',action='store_true');p.add_argument('--baseline',type=pathlib.Path,required=True);args=p.parse_args();css,r=compile_assets(json.loads(args.manifest.read_text()),args.manifest.parent,fixture=args.fixture,baseline_bytes=args.baseline.stat().st_size);args.out.mkdir(parents=True,exist_ok=True);(args.out/'assets.css').write_text(css);(args.out/'receipt.json').write_text(canonical(r));print(canonical(r))
if __name__=='__main__':main()
