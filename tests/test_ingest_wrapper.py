"""Check ingestion dispatch without installing stores or publishing content."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / 'scripts/ingest.sh'


class IngestWrapperTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='total workspace ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        scripts = self.root / 'scripts'
        scripts.mkdir()
        shutil.copy2(SOURCE, scripts / 'ingest.sh')
        # Capture argv instead of launching an engine or ingesting any data.
        runner = scripts / 'run-engine.sh'
        runner.write_text('#!/usr/bin/env python3\nimport json,sys\nprint(json.dumps(sys.argv[1:]))\n')
        runner.chmod(0o755)

    def run_wrapper(self, *args):
        return subprocess.run(['sh', str(self.root / 'scripts/ingest.sh'), *args],
                              text=True, capture_output=True)

    def test_product_workspace_interpreter_and_options(self):
        for product in ('words', 'tex', 'cells'):
            with self.subTest(product=product):
                result = self.run_wrapper(product, '--source-kind', 'docs', '--stage')
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout), [
                    '-m', 'adcs.plugins.cli', f'aspose.{product}.java',
                    '--catalog', str(self.root / 'config/product-platform-plugins.json'),
                    '--workspace', str(self.root / 'workspaces' / product),
                    '--python', str(self.root / f'plugins/{product}-java/.venv/bin/python'),
                    '--source-kind', 'docs', '--stage'])

    def test_rejects_workspace_catalog_and_interpreter_overrides(self):
        for product in ('words', 'tex', 'cells'):
            for option in ('--workspace', '--catalog', '--python'):
                for args in ((option, '/other'), (option + '=/other',)):
                    with self.subTest(product=product, args=args):
                        result = self.run_wrapper(product, *args)
                        self.assertEqual(result.returncode, 2)
                        self.assertFalse(result.stdout)

    def test_rejects_missing_or_unknown_product(self):
        for args in ((), ('total',), ('pdf',), ('aspose.cells',)):
            with self.subTest(args=args):
                result = self.run_wrapper(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn('words|tex|cells', result.stderr)
                self.assertFalse(result.stdout)


if __name__ == '__main__':
    unittest.main()
