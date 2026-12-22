# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
import contextlib
import glob
import io
import os
import tempfile
import unittest
from unittest import mock

import cue2lst

HEADER = 'PERFORMER "Artist"\nTITLE "Album"\nFILE "a.wav" WAVE\n'
TRACK = '  TRACK 01 AUDIO\n    TITLE "Song"\n    INDEX 01 00:00:00\n'
EXAMPLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "examples")


class Cue2lstTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name

    def write(self, content, name="in.cue"):
        path = os.path.join(self.dir, name)
        with open(path, "wb") as f:
            f.write(content.encode("utf-8"))
        return path

    def run_cli(self, *args):
        """Run main() and return (exit code, stdout)."""
        out = io.StringIO()
        code = 0
        with mock.patch("sys.argv", ["cue2lst", *args]), contextlib.redirect_stdout(out):
            try:
                cue2lst.main()
            except SystemExit as e:
                code = e.code
        return code, out.getvalue()

    def convert(self, content, fmt="md"):
        code, out = self.run_cli(self.write(content), fmt)
        self.assertEqual(code, 0, out)
        with open(os.path.join(self.dir, "in." + fmt), encoding="utf-8") as f:
            return f.read()

    def test_basic(self):
        self.assertEqual(self.convert(HEADER + TRACK), "# Artist: Album\n\n1. Song - Artist\n")
        self.assertEqual(self.convert(HEADER + TRACK, "txt"), "Artist: Album\n\n1. Song - Artist\n")

    def test_no_performer_anywhere(self):
        cue = 'TITLE "Album"\nFILE "a.wav" WAVE\n' + TRACK
        self.assertEqual(self.convert(cue), "# Album\n\n1. Song\n")
        self.assertEqual(self.convert(cue, "txt"), "Album\n\n1. Song\n")

    def test_no_header_info(self):
        self.assertEqual(self.convert('FILE "a.wav" WAVE\n' + TRACK), "# Tracklist\n\n1. Song\n")

    def test_empty_performer(self):
        cue = 'PERFORMER ""\nTITLE "Album"\nFILE "a.wav" WAVE\n' + TRACK
        self.assertEqual(self.convert(cue), "# Album\n\n1. Song\n")

    def test_only_some_tracks_have_performer(self):
        cue = ('TITLE "Album"\nFILE "a.wav" WAVE\n'
               '  TRACK 01 AUDIO\n    TITLE "One"\n    PERFORMER "X"\n    INDEX 01 00:00:00\n'
               '  TRACK 02 AUDIO\n    TITLE "Two"\n    INDEX 01 03:00:00\n')
        self.assertEqual(self.convert(cue), "# Album\n\n1. One - X\n2. Two\n")

    def test_bom(self):
        self.assertEqual(self.convert("\ufeff" + HEADER + TRACK),
                         "# Artist: Album\n\n1. Song - Artist\n")

    def test_trailing_whitespace_and_crlf(self):
        for ending in (" \n", "\t\n", "\r\n", " \r\n"):
            with self.subTest(ending=ending):
                self.assertEqual(self.convert((HEADER + TRACK).replace("\n", ending)),
                                 "# Artist: Album\n\n1. Song - Artist\n")

    def test_trailing_whitespace_not_kept_in_index(self):
        sheet, error = cue2lst.parse_cue_file(self.write((HEADER + TRACK).replace("\n", " \n")))
        self.assertIsNone(error)
        self.assertEqual(sheet.tracks[0].index, "00:00:00")

    def test_refuses_to_overwrite_input(self):
        path = self.write(HEADER + TRACK, "in.txt")
        code, out = self.run_cli(path, "txt")
        self.assertEqual(code, 1)
        self.assertIn("overwrite", out)
        with open(path, encoding="utf-8") as f:
            self.assertEqual(f.read(), HEADER + TRACK)

    def test_existing_output_is_replaced(self):
        self.write("old", "in.md")
        self.assertEqual(self.convert(HEADER + TRACK), "# Artist: Album\n\n1. Song - Artist\n")

    def test_examples_keep_every_track(self):
        paths = glob.glob(os.path.join(EXAMPLES, "*.cue"))
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(path=path):
                with open(path, encoding="utf-8") as f:
                    expected = sum(line.split()[:1] == ["TRACK"] for line in f)
                sheet, error = cue2lst.parse_cue_file(path)
                self.assertIsNone(error)
                self.assertEqual(len(sheet.tracks), expected)


if __name__ == "__main__":
    unittest.main()
