import unittest
from domain import is_strong_password

class TestPwd(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(is_strong_password("Abcdef1!xy", "jose"))

    def test_contains_username_variants(self):
        self.assertFalse(is_strong_password("xxJOSEyy1!", "José"))

    def test_missing_symbol(self):
        self.assertFalse(is_strong_password("Abcdefg12x", "ana"))

    def test_triplet_repetition(self):
        self.assertFalse(is_strong_password("Ab111cdef!", "ana"))
        self.assertFalse(is_strong_password("AAAbcdef1!", "ana"))

    def test_spaces(self):
        self.assertFalse(is_strong_password("  Abcdef1!xy", "ana"))
        self.assertFalse(is_strong_password("Abcdef1!xy  ", "ana"))

    def test_min_length_edge(self):
        self.assertTrue(is_strong_password("A1!bcdefgh", "ana"))

if __name__ == "__main__":
    unittest.main()
