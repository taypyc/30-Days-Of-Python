import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from mypackage.arithmetics import (
    add_numbers,
    subtract,
    multiple,
    division,
    remainder,
    power,
)


class TestAddNumbers:
    def test_two_positives(self):
        assert add_numbers(2, 3) == 5

    def test_single_argument(self):
        assert add_numbers(7) == 7

    def test_no_arguments(self):
        assert add_numbers() == 0

    def test_multiple_arguments(self):
        assert add_numbers(1, 2, 3, 4, 5) == 15

    def test_negative_numbers(self):
        assert add_numbers(-1, -2, -3) == -6

    def test_mixed_positive_negative(self):
        assert add_numbers(-5, 10) == 5

    def test_floats(self):
        assert add_numbers(1.5, 2.5) == 4.0

    def test_zeros(self):
        assert add_numbers(0, 0, 0) == 0


class TestSubtract:
    def test_positive_result(self):
        assert subtract(5, 3) == 2

    def test_negative_result(self):
        assert subtract(3, 5) == -2

    def test_equal_numbers(self):
        assert subtract(4, 4) == 0

    def test_negative_numbers(self):
        assert subtract(-3, -5) == 2

    def test_floats(self):
        assert subtract(5.5, 2.5) == 3.0


class TestMultiple:
    def test_positive_numbers(self):
        assert multiple(3, 4) == 12

    def test_by_zero(self):
        assert multiple(5, 0) == 0

    def test_by_one(self):
        assert multiple(7, 1) == 7

    def test_negative_numbers(self):
        assert multiple(-3, -4) == 12

    def test_mixed_sign(self):
        assert multiple(-3, 4) == -12

    def test_floats(self):
        assert multiple(2.5, 4) == 10.0


class TestDivision:
    def test_even_division(self):
        assert division(10, 2) == 5.0

    def test_uneven_division(self):
        assert division(7, 2) == 3.5

    def test_by_one(self):
        assert division(9, 1) == 9.0

    def test_negative_numbers(self):
        assert division(-10, 2) == -5.0

    def test_division_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            division(10, 0)


class TestRemainder:
    def test_basic(self):
        assert remainder(10, 3) == 1

    def test_no_remainder(self):
        assert remainder(10, 5) == 0

    def test_smaller_dividend(self):
        assert remainder(3, 10) == 3

    def test_negative(self):
        assert remainder(-10, 3) == 2

    def test_remainder_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            remainder(10, 0)


class TestPower:
    def test_basic(self):
        assert power(2, 3) == 8

    def test_square(self):
        assert power(5, 2) == 25

    def test_power_of_zero(self):
        assert power(5, 0) == 1

    def test_zero_base(self):
        assert power(0, 5) == 0

    def test_power_of_one(self):
        assert power(7, 1) == 7

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5
