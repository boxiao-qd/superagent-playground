"""Tests for fizzbuzz — currently failing by design (playground ticket #1)."""
import unittest

from fizzbuzz import fizzbuzz


class TestFizzbuzz(unittest.TestCase):
    def test_returns_n_items(self):
        self.assertEqual(len(fizzbuzz(10)), 10)

    def test_first_two_are_numbers(self):
        self.assertEqual(fizzbuzz(2), ["1", "2"])

    def test_multiples_of_three(self):
        seq = fizzbuzz(9)
        self.assertEqual(seq[2], "Fizz")   # 3
        self.assertEqual(seq[5], "Fizz")   # 6
        self.assertEqual(seq[8], "Fizz")   # 9

    def test_multiples_of_five(self):
        seq = fizzbuzz(10)
        self.assertEqual(seq[4], "Buzz")   # 5
        self.assertEqual(seq[9], "Buzz")   # 10

    def test_multiples_of_fifteen(self):
        seq = fizzbuzz(15)
        self.assertEqual(seq[14], "FizzBuzz")  # 15 — currently FAILS: bug in fizzbuzz.py

    def test_known_prefix(self):
        expected = ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
                    "11", "Fizz", "13", "14", "FizzBuzz"]
        self.assertEqual(fizzbuzz(15), expected)


if __name__ == "__main__":
    unittest.main()
