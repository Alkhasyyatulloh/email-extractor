import unittest
from email_extractor import extract_emails
class T(unittest.TestCase):
    def test_extract(self):
        out = extract_emails("Mail Ana@Example.com or ana@example.com, cc bob@test.org")
        self.assertEqual(out, ["ana@example.com", "bob@test.org"])
        self.assertEqual(extract_emails("a@x.com b@y.com", "y.com"), ["b@y.com"])
if __name__ == "__main__": unittest.main()
