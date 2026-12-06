import unittest, json, io, pathlib, hashlib
from PIL import Image
from pipeline import compile_assets
from materials import build, seam_metrics, contrast_min
R=pathlib.Path(__file__).parent
class Materials(unittest.TestCase):
 def test_build_six_tiles(self):
  m,r,css=build(R)
  self.assertEqual(len(m['assets']),6)
  self.assertEqual(r['unique_derivatives'],6)
  self.assertLessEqual(r['css_bytes'],60000)
  self.assertLessEqual(sum(x['raw_bytes'] for x in r['assets']),32000)
  for a in m['assets']:
   p=R/a['derivative']; im=Image.open(p).convert('RGB')
   self.assertEqual(list(im.size),a['size'])
   self.assertEqual(a['derivative_sha256'],hashlib.sha256(p.read_bytes()).hexdigest())
   self.assertLessEqual(p.stat().st_size,a['target_raw_bytes'])
   self.assertLessEqual(max(seam_metrics(im).values()),6)
   self.assertGreaterEqual(contrast_min(im,'#A2B2CC'),4.5)
  with self.assertRaisesRegex(ValueError,'not eligible'):
   compile_assets(m,R)
 def test_fixture_determinism(self):
  m,r,css=build(R); m2,r2,css2=build(R)
  self.assertEqual(m,m2);self.assertEqual(r,r2);self.assertEqual(css,css2)
 def test_baseline_unchanged(self):
  self.assertEqual(hashlib.sha256((R/'Multiversal_MBF_01D_Tester.html').read_bytes()).hexdigest(),'c9b738ddaec3dd005fc226aaa6a1528e021da77eb34fcbc4acb6943912c6d10c')
if __name__=='__main__':unittest.main()
