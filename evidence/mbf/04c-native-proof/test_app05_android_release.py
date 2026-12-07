import unittest, xml.etree.ElementTree as ET
from app05_android_release import PKG,start_label,wallet
class Contract(unittest.TestCase):
    def root(self,*names):
        root=ET.Element('hierarchy')
        for name in names: ET.SubElement(root,'node',{'package':PKG,'text':name,'enabled':'true','bounds':'[0,0][100,100]'})
        return root
    def test_actual_start(self):
        self.assertEqual(start_label(self.root('Market stall','Start Market stall')), 'Start Market stall')
    def test_payout_is_not_wallet(self):
        self.assertFalse(wallet(self.root('25 CR','8 CR'),33))
    def test_wallet_exact(self):
        self.assertTrue(wallet(self.root('33 CR','8 CR'),33))
    def test_unrelated_start_rejected(self):
        self.assertIsNone(start_label(self.root('Mining','Start job')))
if __name__=='__main__': unittest.main()
