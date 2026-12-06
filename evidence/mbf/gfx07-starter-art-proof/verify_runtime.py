import unittest,base64,json,hashlib,io,re
from pathlib import Path
from PIL import Image
R=Path(__file__).parent
class Runtime(unittest.TestCase):
 def test_embedded_art(self):
  m=json.loads((R/'manifest.json').read_text());lab=(R/'Multiversal_MBF_GFX07_Starter_Art_Lab.html').read_text();r=json.loads((R/'compile_receipt.json').read_text());self.assertEqual(len(m['assets']),8)
  for a in m['assets']:
   h=a['derivative_sha256'];pattern=r'--mbf-blob-'+h+r':url\("data:image/webp;base64,([A-Za-z0-9+/=]+)"\);';matches=re.findall(pattern,lab);self.assertEqual(len(matches),1);raw=base64.b64decode(matches[0],validate=True);self.assertEqual(hashlib.sha256(raw).hexdigest(),h);self.assertEqual(len(raw),a['raw_bytes']);self.assertEqual(Image.open(io.BytesIO(raw)).size,tuple(a['size']));self.assertLessEqual(len(raw),a['target_raw_bytes']);self.assertEqual(a['status'],'candidate_preview')
  self.assertLessEqual(r['bucket_bytes']['enterprise_reality_art'],130000);self.assertLessEqual(r['bucket_bytes']['manager_portraits'],80000)
 def test_unchanged_game(self):self.assertEqual(hashlib.sha256((R/'Multiversal_MBF_01D_Tester.html').read_bytes()).hexdigest(),'c9b738ddaec3dd005fc226aaa6a1528e021da77eb34fcbc4acb6943912c6d10c')
if __name__=='__main__':unittest.main()
