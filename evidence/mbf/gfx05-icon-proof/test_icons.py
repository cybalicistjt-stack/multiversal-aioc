import unittest,json,hashlib,base64,xml.etree.ElementTree as ET,re
from pathlib import Path
from PIL import Image
from io import BytesIO
R=Path(__file__).resolve().parent
class Icons(unittest.TestCase):
 def test_registry(self):
  p=R/'manifest.json';self.assertTrue(p.exists(),'icon registry missing')
  m=json.loads(p.read_text()); rows=m['icons'];self.assertEqual(len(rows),59);self.assertEqual(len({r['id'] for r in rows}),59);self.assertEqual({k:sum(r['family']==k for r in rows) for k in ('enterprise','navigation','action','status','currency')},{'enterprise':16,'navigation':10,'action':20,'status':12,'currency':1});self.assertEqual(len({r['geometry_sha256'] for r in rows}),59)
  for r in rows:
   s=(R/r['svg']).read_bytes();self.assertEqual(hashlib.sha256(s).hexdigest(),r['sha256']);root=ET.fromstring(s);self.assertEqual(root.get('viewBox'),'0 0 24 24');self.assertNotRegex(s.decode(),r'<(?:script|image|text|foreignObject)|https?://(?!www.w3.org/2000/svg)');self.assertTrue(r['label'])
 def test_rasters_and_budget(self):
  m=json.loads((R/'manifest.json').read_text());self.assertEqual(len(m['illustrations']),16)
  for r in m['illustrations']:
   data=base64.b64decode(r['base64'],validate=True);self.assertEqual(hashlib.sha256(data).hexdigest(),r['sha256']);self.assertEqual(Image.open(BytesIO(data)).size,(64,64));self.assertEqual(data,(R/r['runtime']).read_bytes())
  payload=sum((R/n).stat().st_size for n in ['symbols.svg','icons.css']);self.assertEqual(m['embedded_bytes'],payload);self.assertLessEqual(payload,60000);self.assertEqual(hashlib.sha256((R/'Multiversal_MBF_01D_Tester.html').read_bytes()).hexdigest(),'c9b738ddaec3dd005fc226aaa6a1528e021da77eb34fcbc4acb6943912c6d10c')
 def test_html(self):
  h=(R/'Multiversal_MBF_GFX05_Icon_Lab.html').read_text();self.assertEqual(h.count('<symbol '),59);self.assertEqual(h.count('data:image/webp;base64,'),16);self.assertIn('aria-pressed',h);self.assertNotIn('https://cdn',h)
if __name__=='__main__':unittest.main()
