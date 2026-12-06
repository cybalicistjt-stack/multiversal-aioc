import unittest,json,hashlib,io
from pathlib import Path
from PIL import Image
R=Path(__file__).parent
class Art(unittest.TestCase):
 def test_complete_candidate_build(self):
  self.assertTrue((R/'manifest.json').is_file(),'candidate asset registry missing')
  m=json.loads((R/'manifest.json').read_text()); a=m['assets']; self.assertEqual(len(a),8)
  self.assertEqual({(x['operation'],x['role']) for x in a},{(i,k) for i in ['commerce','mining','outpost','quarry'] for k in ['operation','manager']})
  for x in a:
   raw=(R/x['runtime']).read_bytes(); self.assertEqual(hashlib.sha256(raw).hexdigest(),x['derivative_sha256']);self.assertEqual(Image.open(io.BytesIO(raw)).size,tuple(x['size']));self.assertLessEqual(len(raw),x['target_raw_bytes']);self.assertEqual(x['status'],'candidate_preview'); self.assertEqual(x['provenance']['rights'],'pending_review')
  self.assertTrue((R/'Multiversal_MBF_GFX07_Starter_Art_Lab.html').is_file())
 def test_budgets_and_baseline(self):
  self.assertTrue((R/'compile_receipt.json').is_file(),'compiler receipt missing')
  m=json.loads((R/'compile_receipt.json').read_text());self.assertLessEqual(m['bucket_bytes']['enterprise_reality_art'],130000);self.assertLessEqual(m['bucket_bytes']['manager_portraits'],80000)
  self.assertEqual(hashlib.sha256((R/'Multiversal_MBF_01D_Tester.html').read_bytes()).hexdigest(),'c9b738ddaec3dd005fc226aaa6a1528e021da77eb34fcbc4acb6943912c6d10c')
if __name__=='__main__':unittest.main()
