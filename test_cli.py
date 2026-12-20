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

    def test_examples(self):
        self.check(['80'], 'dev 1 2 3 80% /a b\ndev 1 2 3 30% /', '80% /a b')
        self.check(['101'], '', None)

if __name__ == '__main__':
    unittest.main()
