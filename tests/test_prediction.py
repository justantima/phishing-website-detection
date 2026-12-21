
import unittest

from src.prediction import validate_url


class TestURLValidation(unittest.TestCase):

    def test_valid_https_url(self):
        result = validate_url("https://www.google.com")
        self.assertEqual(result, "https://www.google.com")

    def test_url_without_scheme(self):
        result = validate_url("www.google.com")
        self.assertEqual(result, "https://www.google.com")

    def test_empty_url(self):
        with self.assertRaises(ValueError):
            validate_url("")

    def test_url_with_spaces(self):
        with self.assertRaises(ValueError):
            validate_url("not a website")

    def test_incomplete_domain(self):
        with self.assertRaises(ValueError):
            validate_url("google")

    def test_unsupported_scheme(self):
        with self.assertRaises(ValueError):
            validate_url("ftp://example.com")

    def test_missing_hostname(self):
        with self.assertRaises(ValueError):
            validate_url("https://")

    def test_valid_ip_address(self):
        result = validate_url("http://192.168.1.1")
        self.assertEqual(result, "http://192.168.1.1")


if __name__ == "__main__":
    unittest.main()
