import unittest, tempfile, pathlib, copy, hashlib
from PIL import Image
from pipeline import compile_assets, derivative

class PipelineTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.p=pathlib.Path(self.tmp.name)
  Image.new('RGB',(128,128),(25,31,50)).save(self.p/'master.png')
  self.a={'id':'mbf.gfx.material.void.v1','master':'master.png','master_sha256':hashlib.sha256((self.p/'master.png').read_bytes()).hexdigest(),'kind':'raster','bucket':'materials_frames','size':[64,64],'crop':[0,0,128,128],'quality':75,'status':'fixture','provenance':{'origin':'synthetic test','rights':'fixture_only','source':'test'},'fallback':'#050710','semantic_role':'decorative','surface':'panel','accessibility':'hide in quiet','state':'normal'}
  self.man={'version':1,'assets':[self.a], 'direction':'illustrated-multiverse-cosmic-frame-v1'}
 def tearDown(self):self.tmp.cleanup()
 def test_deterministic_dedup(self):
  b=copy.deepcopy(self.a);b['id']='mbf.gfx.material.inset.v1';self.man['assets'].append(b)
  css,receipt=compile_assets(self.man,self.p,fixture=True)
  self.assertEqual(css,compile_assets(self.man,self.p,fixture=True)[0]);self.assertEqual(css.count('data:image/webp;base64,'),1);self.assertEqual(receipt['unique_derivatives'],1);self.assertEqual(receipt['css_bytes'],len(css.encode()));self.assertEqual(receipt['assets'][0]['dimensions'],[64,64]);self.assertIn('#050710',css)
 def test_unapproved_blocked(self):
  with self.assertRaises(ValueError):compile_assets(self.man,self.p)
 def test_bad_hash(self):
  self.a['master_sha256']='0'*64
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True)
 def test_bad_crop(self):
  self.a['crop']=[0,0,129,128]
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True)
 def test_path_escape(self):
  self.a['master']='../master.png'
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True)
 def test_bad_metadata(self):
  del self.a['provenance']
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True)
 def test_duplicate_id(self):
  self.man['assets'].append(copy.deepcopy(self.a))
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True)
 def test_budget(self):
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True,total_limit=42678+10)
 def test_svg_external_rejected(self):
  self.a.update(kind='svg',master='bad.svg',size=[24,24]);(self.p/'bad.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><image href="https://example.com/a.png"/></svg>');self.a['master_sha256']=hashlib.sha256((self.p/'bad.svg').read_bytes()).hexdigest()
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True)
 def test_svg_simple(self):
  self.a.update(kind='svg',master='good.svg',size=[24,24],bucket='icons_svg');(self.p/'good.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M2 2L22 22" stroke="#ffffff"/></svg>');self.a['master_sha256']=hashlib.sha256((self.p/'good.svg').read_bytes()).hexdigest();css,r=compile_assets(self.man,self.p,fixture=True);self.assertIn('data:image/svg+xml;base64,',css)
 def test_actual_svg_dimensions(self):
  self.a.update(kind='svg',master='bad.svg',size=[24,24]);(self.p/'bad.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 10"><path d="M2 2L22 22"/></svg>');self.a['master_sha256']=hashlib.sha256((self.p/'bad.svg').read_bytes()).hexdigest()
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True)
 def test_escaped_svg_paint_rejected(self):
  self.a.update(kind='svg',master='bad.svg',size=[24,24]);(self.p/'bad.svg').write_text(r'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M2 2L22 22" fill="u\72l(https://example.com/x)"/></svg>');self.a['master_sha256']=hashlib.sha256((self.p/'bad.svg').read_bytes()).hexdigest()
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True)
 def test_production_approved(self):
  self.a.update(status='approved_runtime',approval_ref='review:fixture-test');self.a['provenance']['rights']='cleared';css,r=compile_assets(self.man,self.p);self.assertFalse(r['fixture_mode']);self.assertEqual(r['asset_count'],1)
 def test_missing_fallback(self):
  self.a['fallback']='url(https://example.com)'
  with self.assertRaises(ValueError):compile_assets(self.man,self.p,fixture=True)
if __name__=='__main__':unittest.main()
