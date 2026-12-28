#!/usr/bin/python3

# ibus-typing-booster - A completion input method for IBus
#
# Copyright (c) 2026 Mike FABIAN <mfabian@redhat.com>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>

'''
This file implements test cases for importing nltk
'''

import importlib.util
import os
import subprocess
import sys
import unittest

# pylint: disable=missing-class-docstring
# pylint: disable=missing-function-docstring
# pylint: disable=invalid-name

ENGINE_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '..', 'engine')

@unittest.skipUnless(
    importlib.util.find_spec('nltk') and importlib.util.find_spec('regex'),
    'requires nltk and regex')
class ItbNltkTestCase(unittest.TestCase):
    def test_import_with_regex_version1(self) -> None:
        # The engine sets regex.VERSION1 as the default before it
        # imports itb_nltk. Use a new process because nltk might already
        # have been imported here by another test. Pass on
        # sys.path because the installed tests find the engine there:
        code = '''
import sys
sys.path[:0] = sys.argv[1:]
import regex
regex.DEFAULT_VERSION = regex.VERSION1
try:
    import itb_nltk
except LookupError:
    pass # The wordnet corpus is not installed
if 'nltk' not in sys.modules:
    raise AssertionError('nltk was not imported')
if regex.DEFAULT_VERSION != regex.VERSION1:
    raise AssertionError(
        f'regex.DEFAULT_VERSION was not restored: {regex.DEFAULT_VERSION!r}')
'''
        result = subprocess.run(
            [sys.executable, '-c', code, ENGINE_PATH, *sys.path],
            capture_output=True, text=True, check=False)
        self.assertEqual(0, result.returncode, result.stderr)

if __name__ == '__main__':
    unittest.main()
