import json
import subprocess
import sys
import unittest
from pathlib import Path
from main import transform


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(transform('{"test":["build"],"lint":[],"build":[]}'), [['build', 'lint'], ['test']])

    def test_boundary(self):
        self.assertEqual(transform('{}'), [])

    def test_pipe(self):
        run = subprocess.run([sys.executable, "main.py"], input='{"test":["build"],"lint":[],"build":[]}',
                             text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), [['build', 'lint'], ['test']])

    def test_file(self):
        output = subprocess.check_output([sys.executable, "main.py", "example.txt"])
        self.assertEqual(json.loads(output), [['build', 'lint'], ['test']])


if __name__ == "__main__":
    unittest.main()
