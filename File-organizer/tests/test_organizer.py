import tempfile
import unittest
from pathlib import Path
from organizer import organize


class OrganizerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def test_preview(self):
        source = self.root / 'report.PDF'
        source.write_text('demo')
        self.assertEqual(organize(self.root), [(source.resolve(), self.root.resolve() / 'documents/report.PDF')])
        self.assertTrue(source.exists())
        self.assertFalse((self.root / 'documents').exists())

    def test_apply_and_collision(self):
        dest = self.root / 'data'
        dest.mkdir()
        (dest / 'report.csv').write_text('old')
        (self.root / 'report.csv').write_text('new')
        organize(self.root, True)
        self.assertEqual((dest / 'report.csv').read_text(), 'old')
        self.assertEqual((dest / 'report_1.csv').read_text(), 'new')
        self.assertFalse((self.root / 'report.csv').exists())
        self.assertEqual(organize(self.root), [])

    def test_unknown_and_hidden(self):
        (self.root / 'demo.xyz').touch()
        (self.root / '.secret').touch()
        organize(self.root, True)
        self.assertTrue((self.root / 'other/demo.xyz').exists())
        self.assertTrue((self.root / '.secret').exists())

    def test_blocked_directory(self):
        (self.root / 'data').touch()
        (self.root / 'demo.csv').touch()
        with self.assertRaises(ValueError):
            organize(self.root, True)
        self.assertTrue((self.root / 'demo.csv').exists())
