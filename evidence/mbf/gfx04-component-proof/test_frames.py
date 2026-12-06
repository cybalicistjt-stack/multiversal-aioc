import unittest, pathlib, json, hashlib, base64, io
from PIL import Image
import build
R=pathlib.Path(__file__).parent
class Frames(unittest.TestCase):
 def test_atlas_and_art(self):
  rec=build.build()
  self.assertEqual(rec['reference_crops'],12)
  self.assertEqual(len(rec['assets']),4)
  for a in rec['assets']:
   data=(R/a['runtime']).read_bytes(); self.assertEqual(hashlib.sha256(data).hexdigest(),a['derivative_sha256'])
   with Image.open(io.BytesIO(data)) as im:
    self.assertEqual(list(im.size),a['size']);self.assertEqual(im.format,'WEBP');self.assertIn('A',im.getbands());self.assertLess(im.getchannel('A').getextrema()[0],255)
 def test_build_budget_and_repeatability(self):
  rec=build.build(); first=(R/rec['lab']).read_bytes(); self.assertEqual(rec['combined_material_frame_bytes'],len((R/'materials.css').read_bytes())+len((R/'frames.css').read_bytes())+len((R/'components.css').read_bytes()))
  self.assertLessEqual(rec['combined_material_frame_bytes'],60000); self.assertEqual(rec['baseline_sha256'],'c9b738ddaec3dd005fc226aaa6a1528e021da77eb34fcbc4acb6943912c6d10c');self.assertEqual(rec['recipes'],12)
  build.build();self.assertEqual(first,(R/rec['lab']).read_bytes())
 def test_provenance_and_candidate_boundary(self):
  rec=build.build();self.assertEqual(rec['status'],'candidate_preview_only');self.assertTrue(all(a['generation_id']=='2df3ea89-23f5-41b6-b3af-0553bf71bc15' and a['rights']=='pending_review' for a in rec['assets']));self.assertEqual(rec['atlas_sha256'],hashlib.sha256((R/'frame_atlas.png').read_bytes()).hexdigest())
if __name__=='__main__':unittest.main()
