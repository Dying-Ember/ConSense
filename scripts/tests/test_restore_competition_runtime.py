import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location(
    'restore_runtime', Path(__file__).resolve().parents[1] / 'restore-competition-runtime.py'
)
restore_runtime = importlib.util.module_from_spec(spec)
spec.loader.exec_module(restore_runtime)


class RestoreRuntimeTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / 'competition-assets' / 'runtime-bundles'
        self.root.mkdir(parents=True)
        self.parts = [b'one', b'two']
        model = {
            'path': 'runtime.tar',
            'size': sum(map(len, self.parts)),
            'sha256': hashlib.sha256(b''.join(self.parts)).hexdigest(),
            'parts': [],
        }
        for index, contents in enumerate(self.parts):
            name = f'runtime.tar.part-{index:03d}'
            (self.root / name).write_bytes(contents)
            model['parts'].append({
                'path': name,
                'size': len(contents),
                'sha256': hashlib.sha256(contents).hexdigest(),
            })
        (self.root / 'runtime-manifest.json').write_text(
            json.dumps({'models': [model]}), encoding='utf-8'
        )
        self.script = str(self.base / 'scripts' / 'restore-competition-runtime.py')

    def run_restore(self):
        with patch.object(restore_runtime, '__file__', self.script):
            restore_runtime.main()

    def test_restore_from_default_manifest_and_refuse_overwrite(self):
        self.run_restore()
        target = self.root / 'runtime.tar'
        self.assertEqual(target.read_bytes(), b'onetwo')
        self.run_restore()
        target.write_bytes(b'different')
        with self.assertRaises(FileExistsError):
            self.run_restore()
        self.assertEqual(target.read_bytes(), b'different')

    def test_bad_part_fails_without_output(self):
        (self.root / 'runtime.tar.part-001').write_bytes(b'bad')
        with self.assertRaises(ValueError):
            self.run_restore()
        self.assertFalse((self.root / 'runtime.tar').exists())
        self.assertEqual(list(self.root.glob('.*.restore-*')), [])


if __name__ == '__main__':
    unittest.main()
