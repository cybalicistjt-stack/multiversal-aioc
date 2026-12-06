import unittest, json, hashlib, base64, re, io
from pathlib import Path
from PIL import Image
R=Path(__file__).parent
sha=lambda b:hashlib.sha256(b).hexdigest()
class Runtime(unittest.TestCase):
 def test_exact_lab_and_baseline(self):
  rec=json.loads((R/'local_receipt.json').read_text());lab=(R/rec['lab']).read_bytes();self.assertEqual(sha(lab),rec['lab_sha256']);self.assertEqual(len(lab),rec['lab_bytes']);self.assertEqual(sha((R/'Multiversal_MBF_01D_Tester.html').read_bytes()),rec['baseline_sha256']);self.assertEqual(rec['baseline_sha256'],'c9b738ddaec3dd005fc226aaa6a1528e021da77eb34fcbc4acb6943912c6d10c');self.assertEqual(rec['recipes'],12)
  css=b''.join((R/x).read_bytes() for x in ['materials.css','frames.css','components.css']);self.assertIn(css,lab);self.assertEqual(len(css),rec['combined_material_frame_bytes']);self.assertLessEqual(len(css),60000)
 def test_exact_payloads_and_candidate_state(self):
  rec=json.loads((R/'local_receipt.json').read_text());self.assertEqual(rec['status'],'candidate_preview_only');css=(R/'frames.css').read_text();assets=json.loads((R/'runtime_assets.json').read_text());self.assertEqual(len(assets),4);self.assertEqual(len(re.findall(r'data:image/webp;base64,',css)),4)
  for a in rec['assets']:
   data=base64.b64decode(assets[a['id']],validate=True);self.assertEqual(sha(data),a['derivative_sha256']);self.assertEqual(len(data),a['raw_bytes']);self.assertIn(assets[a['id']],css);self.assertEqual(a['rights'],'pending_review');self.assertEqual(a['generation_id'],rec['generation_id'])
   with Image.open(io.BytesIO(data)) as im:self.assertEqual(list(im.size),a['size']);self.assertEqual(im.format,'WEBP');self.assertIn('A',im.getbands());self.assertLess(im.getchannel('A').getextrema()[0],255)
  self.assertEqual(sum(a['raw_bytes'] for a in rec['assets']),rec['frame_raw_bytes'])
if __name__=='__main__':unittest.main()
