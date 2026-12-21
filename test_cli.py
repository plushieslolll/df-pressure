import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('df-pressure.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_regression(self):
        self.check([], '/dev/My Disk 100 95 5 95% /media/My Disk\n', '95% /media/My Disk')

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        self.check(['90%'], 'disk 100 90 10 90% /', '90% /')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['8_0']], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['10', '50']], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')

    def test_json_lines(self):
        args = ['--jsonl', '90']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='disk 100 97 3 97% /data set\nother 100 5 95 5% /',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'mount': '/data set', 'used_percent': 97}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['80'], 'dev 1 2 3 80% /a b\ndev 1 2 3 30% /', '80% /a b')
        self.check(['101'], '', None)

if __name__ == '__main__':
    unittest.main()
