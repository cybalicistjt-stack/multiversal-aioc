"""Verify preserved runtime assets and exact lab without requiring large generated master."""
import pathlib,json,hashlib,base64,io,re,unittest
from PIL import Image
from materials import seam_metrics,contrast_min
R=pathlib.Path(__file__).parent
class Runtime(unittest.TestCase):
 def test_runtime_assets(self):
  m=json.loads((R/'manifest.json').read_text());r=json.loads((R/'compile_receipt.json').read_text());data=json.loads((R/'runtime_assets.json').read_text());html=(R/'Multiversal_MBF_GFX03_Material_Lab.html').read_text();css=(R/'assets.css').read_text()
  self.assertEqual(len(m['assets']),6);self.assertEqual(m['status'],'generated_candidate_preview_only');self.assertEqual(r['unique_derivatives'],6);self.assertLessEqual(len(css.encode()),60000);self.assertIn(css,html)
  self.assertEqual(set(data),{a['id'] for a in m['assets']})
  for a in m['assets']:
   raw=base64.b64decode(data[a['id']],validate=True);self.assertEqual(hashlib.sha256(raw).hexdigest(),a['derivative_sha256']);self.assertLessEqual(len(raw),a['target_raw_bytes']);self.assertEqual(css.count('data:image/webp;base64,'+data[a['id']]),1);self.assertEqual(a['status'],'candidate_preview');self.assertEqual(a['provenance']['rights'],'pending_release_review')
   im=Image.open(io.BytesIO(raw));self.assertEqual(list(im.size),a['size']);self.assertLessEqual(max(seam_metrics(im).values()),6);self.assertGreaterEqual(contrast_min(im,'#A2B2CC'),4.5)
  self.assertLessEqual(sum(a['raw_bytes'] for a in m['assets']),32000)
 def test_hashes(self):
  receipt=json.loads((R/'local_receipt.json').read_text());self.assertEqual(hashlib.sha256((R/'Multiversal_MBF_GFX03_Material_Lab.html').read_bytes()).hexdigest(),receipt['lab']['sha256']);self.assertEqual(hashlib.sha256((R/'Multiversal_MBF_01D_Tester.html').read_bytes()).hexdigest(),receipt['baseline']['sha256'])
if __name__=='__main__':unittest.main()
