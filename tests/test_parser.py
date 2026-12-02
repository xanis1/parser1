"""Unit tests for config_parser module."""
import unittest
from src.config_parser import parse_config

class TestConfigParser(unittest.TestCase):
    """Test cases for configuration parser."""

    def test_number(self):
        """Test parsing of hexadecimal numbers."""
        text = "var _NUM: 0x1A;"
        res = parse_config(text)
        self.assertEqual(res["_NUM"], 26)

    def test_string(self):
        """Test parsing of strings."""
        text = "var _STR: q(Hello World);"
        res = parse_config(text)
        self.assertEqual(res["_STR"], "Hello World")

    def test_array(self):
        """Test parsing of arrays."""
        text = "var _ARR: [ 0x1; 0x2; ];"
        res = parse_config(text)
        self.assertEqual(res["_ARR"], [1, 2])

    def test_nested_array(self):
        """Test parsing of nested arrays."""
        text = "var _NEST: [ [ 0xA; ]; ];"
        res = parse_config(text)
        self.assertEqual(res["_NEST"], [[10]])

    def test_evaluation(self):
        """Test constant evaluation."""
        text = "var _A: 0x5; var _B: | _A |;"
        res = parse_config(text)
        self.assertEqual(res["_B"], 5)

    def test_comments(self):
        """Test ignoring single-line comments."""
        text = "# comment\nvar _A: 0x1;"
        res = parse_config(text)
        self.assertEqual(res["_A"], 1)

if __name__ == '__main__':
    unittest.main()
