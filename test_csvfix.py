import unittest

from csvfix import clean_text, snake_case


class SnakeCaseTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(snake_case("First Name "), "first_name")

    def test_punctuation(self):
        self.assertEqual(snake_case("  Total ($) "), "total")


class CleanTextTests(unittest.TestCase):
    def test_full_cleanup(self):
        src = "First Name , Email\n  Ann , a@x.com \n\n,\nAnn,a@x.com\nBob,b@x.com\n"
        out = clean_text(src)
        self.assertEqual(out, "first_name,email\nAnn,a@x.com\nBob,b@x.com\n")

    def test_keep_duplicates_and_empty(self):
        src = "a,b\n1,2\n1,2\n,\n"
        out = clean_text(src, drop_duplicates=False, drop_empty=False)
        self.assertEqual(out, "a,b\n1,2\n1,2\n,\n")

    def test_keep_headers(self):
        out = clean_text("My Col,Other\n1,2\n", normalize_headers=False)
        self.assertEqual(out, "My Col,Other\n1,2\n")

    def test_quoted_cells_with_commas(self):
        out = clean_text('name,note\n"Smith, J","hi"\n')
        self.assertEqual(out, 'name,note\n"Smith, J",hi\n')

    def test_empty_input(self):
        self.assertEqual(clean_text(""), "")


if __name__ == "__main__":
    unittest.main()
