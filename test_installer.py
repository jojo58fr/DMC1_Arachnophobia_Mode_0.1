"""Regression checks: temporary archives only; never writes into the game."""
import base64
import tempfile
import unittest
import zipfile
from pathlib import Path

import installer


class PatchTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'dmc1-0.nbz'
        self.before = b'\x01\x00abcdef'
        self.after = b'\x01\x80abXYef'
        self.manifest = {'models': [{
            'name': 'test.emd', 'size': len(self.before),
            'before': installer.sha(self.before), 'after': installer.sha(self.after),
            'ops': [{'offset': 0, 'hide': 1},
                    {'offset': 4, 'data': base64.b64encode(b'XY').decode()}],
        }]}
        with zipfile.ZipFile(self.path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
            z.comment = b'preserve me'
            z.writestr('Emd/test.emd', self.before)
            z.writestr('untouched.bin', b'unchanged data')
        self.original = self.path.read_bytes()

    def test_roundtrip_and_existing_backup(self):
        installer.install(self.path, self.manifest)
        with zipfile.ZipFile(self.path) as z:
            self.assertEqual(z.read('Emd/test.emd'), self.after)
            self.assertEqual(z.read('untouched.bin'), b'unchanged data')
            self.assertEqual(z.comment, b'preserve me')
        with self.assertRaises(ValueError):
            installer.install(self.path, self.manifest)
        installer.restore(self.path, self.manifest)
        self.assertEqual(self.path.read_bytes(), self.original)

    def test_unknown_model_leaves_archive_intact(self):
        self.manifest['models'][0]['before'] = '0' * 64
        with self.assertRaises(ValueError):
            installer.install(self.path, self.manifest)
        self.assertEqual(self.path.read_bytes(), self.original)
        self.assertFalse(self.path.with_name(self.path.name + '.arachno-backup').exists())

    def test_refuse_restore_over_changed_model(self):
        installer.install(self.path, self.manifest)
        with zipfile.ZipFile(self.path, 'w') as z:
            z.writestr('Emd/test.emd', b'updated game')
        updated = self.path.read_bytes()
        with self.assertRaises(ValueError):
            installer.restore(self.path, self.manifest)
        self.assertEqual(self.path.read_bytes(), updated)
        self.assertTrue(self.path.with_name(self.path.name + '.arachno-backup').exists())


if __name__ == '__main__':
    unittest.main()
