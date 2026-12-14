"""Every script the site ships must parse.

A single stray quote in app.js once left the public page stuck on "LOADING"
while the Python tests stayed green. `node --check` parses without running.
"""
import os
import shutil
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")


def site_scripts():
    for dirpath, dirnames, filenames in os.walk(SITE):
        dirnames[:] = [d for d in dirnames if d != "data"]
        for name in filenames:
            if name.endswith(".js"):
                yield os.path.join(dirpath, name)


class SiteJsSyntax(unittest.TestCase):
    def test_scripts_found(self):
        self.assertTrue(list(site_scripts()), "no .js files found under site/")

    @unittest.skipUnless(shutil.which("node"), "node not installed")
    def test_scripts_parse(self):
        for path in site_scripts():
            with self.subTest(script=os.path.relpath(path, ROOT)):
                r = subprocess.run(["node", "--check", path], capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main()
