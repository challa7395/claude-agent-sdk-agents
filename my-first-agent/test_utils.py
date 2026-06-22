"""Unit tests for utils.py."""

import unittest

from utils import calculate_average, get_user_name


class TestCalculateAverage(unittest.TestCase):
    """Tests for calculate_average()."""

    # --- Empty / falsy input ---

    def test_empty_list_returns_none(self):
        """An empty list should return None."""
        self.assertIsNone(calculate_average([]))

    # --- Single element ---

    def test_single_positive_number(self):
        """A single-element list should return that element."""
        self.assertEqual(calculate_average([5]), 5.0)

    def test_single_zero(self):
        """A list containing only zero should return 0."""
        self.assertEqual(calculate_average([0]), 0.0)

    def test_single_negative_number(self):
        """A single negative number should be returned as-is."""
        self.assertEqual(calculate_average([-7]), -7.0)

    # --- Multiple integers ---

    def test_multiple_positive_integers(self):
        """Average of [1, 2, 3, 4, 5] should be 3.0."""
        self.assertAlmostEqual(calculate_average([1, 2, 3, 4, 5]), 3.0)

    def test_multiple_negative_integers(self):
        """Average of [-1, -2, -3] should be -2.0."""
        self.assertAlmostEqual(calculate_average([-1, -2, -3]), -2.0)

    def test_mixed_positive_and_negative(self):
        """Average of [-5, 5] should be 0.0."""
        self.assertAlmostEqual(calculate_average([-5, 5]), 0.0)

    def test_all_zeros(self):
        """Average of all-zero list should be 0.0."""
        self.assertAlmostEqual(calculate_average([0, 0, 0]), 0.0)

    # --- Floating-point numbers ---

    def test_float_numbers(self):
        """Average of [1.5, 2.5] should be 2.0."""
        self.assertAlmostEqual(calculate_average([1.5, 2.5]), 2.0)

    def test_mixed_int_and_float(self):
        """Average of [1, 2, 3.0] should be 2.0."""
        self.assertAlmostEqual(calculate_average([1, 2, 3.0]), 2.0)

    def test_large_list(self):
        """Average of 1..100 should be 50.5."""
        numbers = list(range(1, 101))
        self.assertAlmostEqual(calculate_average(numbers), 50.5)

    def test_return_type_is_float(self):
        """Return value should be a float (or int-compatible numeric), not None."""
        result = calculate_average([4, 8])
        self.assertIsNotNone(result)
        self.assertIsInstance(result, float)


class TestGetUserName(unittest.TestCase):
    """Tests for get_user_name()."""

    # --- Falsy user input ---

    def test_none_user_returns_none(self):
        """Passing None should return None."""
        self.assertIsNone(get_user_name(None))

    def test_empty_dict_returns_none(self):
        """An empty dict has no 'name' key, so None is returned."""
        self.assertIsNone(get_user_name({}))

    # --- Missing or None 'name' key ---

    def test_missing_name_key_returns_none(self):
        """A dict without a 'name' key should return None."""
        self.assertIsNone(get_user_name({"email": "test@example.com"}))

    def test_name_key_is_none_returns_none(self):
        """A dict where 'name' is explicitly None should return None."""
        self.assertIsNone(get_user_name({"name": None}))

    # --- Valid name ---

    def test_name_is_uppercased(self):
        """A valid name should be returned in uppercase."""
        self.assertEqual(get_user_name({"name": "alice"}), "ALICE")

    def test_name_already_uppercase(self):
        """A name already in uppercase should remain unchanged."""
        self.assertEqual(get_user_name({"name": "BOB"}), "BOB")

    def test_mixed_case_name(self):
        """A mixed-case name should be fully uppercased."""
        self.assertEqual(get_user_name({"name": "ChArLiE"}), "CHARLIE")

    def test_name_with_spaces(self):
        """Names with spaces should be uppercased including all words."""
        self.assertEqual(get_user_name({"name": "john doe"}), "JOHN DOE")

    def test_extra_keys_are_ignored(self):
        """Extra keys in the dict should not affect the result."""
        user = {"name": "diana", "age": "30", "role": "admin"}
        self.assertEqual(get_user_name(user), "DIANA")

    def test_name_with_numbers_and_symbols(self):
        """Names containing digits/symbols should be uppercased (letters only change)."""
        self.assertEqual(get_user_name({"name": "user_123"}), "USER_123")


if __name__ == "__main__":
    unittest.main(verbosity=2)
