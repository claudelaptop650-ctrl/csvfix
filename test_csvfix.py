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

    def test_bom_is_removed_from_header(self):
        out = clean_text("\ufeffFirst Name,Email\nAnn,a@x.com\n")
        self.assertEqual(out, "first_name,email\nAnn,a@x.com\n")

    def test_quoted_cell_with_newline(self):
        out = clean_text('name,note\n"Ann","line1\nline2"\n')
        self.assertEqual(out, 'name,note\nAnn,"line1\nline2"\n')

    def test_ragged_rows_pass_through(self):
        out = clean_text("a,b,c\n1,2\n3,4,5,6\n")
        self.assertEqual(out, "a,b,c\n1,2\n3,4,5,6\n")

    def test_only_blank_lines_gives_empty_output(self):
        self.assertEqual(clean_text("\n\n"), "")

    def test_leading_blank_lines_do_not_become_header(self):
        out = clean_text("\n\nFirst Name,Age\nAnn,3\n")
        self.assertEqual(out, "first_name,age\nAnn,3\n")

    def test_leading_blank_lines_kept_when_keep_empty(self):
        out = clean_text("\na,b\n1,2\n", drop_empty=False)
        self.assertEqual(out, "\na,b\n1,2\n")


class CliTests(unittest.TestCase):
    def test_missing_file_gives_clean_error(self):
        import io, contextlib
        from csvfix import main
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = main(["/no/such/file.csv"])
        self.assertEqual(code, 1)
        self.assertIn("cannot read /no/such/file.csv", err.getvalue())
        self.assertNotIn("Traceback", err.getvalue())


if __name__ == "__main__":
    unittest.main()
