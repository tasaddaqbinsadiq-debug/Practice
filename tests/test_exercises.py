import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(name, answers):
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(ROOT / (name + ".py"))],
        input=answers, capture_output=True, encoding="utf-8", timeout=5, check=True
    )
    return result.stdout


class ExerciseTests(unittest.TestCase):
    def test_examples(self):
        cases = [
            ("positive_negative_sum", "3\n-4\n5\n0\n", "Positive sum:  8"),
            ("cubic_equation", "1\n2\n3\n4\n2\n", "equation:  26"),
            ("choose_operation", "8\n4\n3\n", "Division is: 2.0"),
            ("triangle_area", "3\n4\n5\n", "Area:  6.0"),
            ("armstrong_number", "153\n", "is an Armstrong"),
            ("range_average", "3\n5\n", "Average:  4.0"),
            ("battery_check", "20\n", "Low Battery"),
            ("calculator", "9\n3\n", "Div:  3.0"),
            ("combinations_permutations", "5\n2\n", "Combinations:  10\nPermutations:  20"),
            ("seven_segment_count", "18\n", "Dash =  9"),
            ("compound_interest", "", "1628.89"),
            ("flatten_list", "", "[1, 2, 3, 4, 5, 6, 2, 3, 4, 6, 71, 213, 45, 36]"),
            ("happy_number", "19\n", "happy after 4 steps"),
            ("list_append", "1\n2\n3\n4\n5\n", "Average: 3.0"),
            ("loops", "0\n-123\n6\n4\n7\nhello\n", "Number of digits: 1"),
            ("character_positions", "banana\na\n", "First occurrence: 1\nLast occurrence: 5"),
            ("palindrome", "level\nQuit\n", "It is a palindrome"),
            ("payment", "1\n3\n", "Payment: 600"),
            ("roman_to_number", "MCMXCIV\n", "Decimal Value: 1994"),
            ("sequence", "0.1 0.2 0.3\n", "Arithmetic sequence"),
            ("bubble_sort", "9 -1 2 2\n", "Sorted list: [-1, 2, 2, 9]"),
            ("square_even_numbers", "1\n2\n4\n.\n", "[1, 4, 16]"),
            ("string_compression", "aaabbc\n", "a3b2c1"),
            ("sum_of_multiples", "3\n", "3\n6\n9\n18"),
            ("swapping", "1\n2\n", "[5, 15, 10, 20]"),
            ("list_crossover", "2\na b\nc d\n", "['a', 'd']"),
            ("temperature", "29\n42\n", "Pleasant Day"),
            ("triangle_check", "1\n2\n3\n", "not a triangle"),
            ("unique_characters", "abca\n", "['a', 'b', 'c']"),
            ("words_checking", "", "['banana', 'apple']"),
        ]
        for name, answers, expected in cases:
            with self.subTest(script=name):
                self.assertIn(expected, run(name, answers))

    def test_edge_cases(self):
        cases = [
            ("choose_operation", "4\n0\n3\n", "Cannot divide by zero"),
            ("calculator", "7\n0\n", "Cannot divide by zero"),
            ("triangle_area", "2\n2\n4\n", "cannot form a triangle"),
            ("armstrong_number", "10\n", "not an Armstrong"),
            ("armstrong_number", "0\n", "is an Armstrong"),
            ("happy_number", "2\n", "is not happy"),
            ("roman_to_number", "iv\n", "Decimal Value: 4"),
            ("roman_to_number", "IC\n", "Invalid Roman numeral"),
            ("range_average", "8\n2\n", "start must not exceed"),
            ("combinations_permutations", "-1\n-2\n", "Invalid Input"),
            ("sequence", "4 0 0\n", "Geometric sequence"),
            ("list_crossover", "0\n", "at least one ingredient"),
            ("swapping", "0\n4\n", "Choose indexes"),
            ("string_compression", "\n", "Enter the string: \n"),
        ]
        for name, answers, expected in cases:
            with self.subTest(script=name, input=answers):
                self.assertIn(expected, run(name, answers))


if __name__ == "__main__":
    unittest.main()
