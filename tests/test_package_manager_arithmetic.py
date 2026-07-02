import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '20_Day_Python_package_manager'))

from arithmetic import (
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

    def test_floats(self):
        assert add_numbers(0.1, 0.2, 0.3) == pytest.approx(0.6)


class TestSubtract:
    def test_positive_result(self):
        assert subtract(10, 4) == 6

    def test_negative_result(self):
        assert subtract(4, 10) == -6

    def test_equal_numbers(self):
        assert subtract(7, 7) == 0

    def test_floats(self):
        assert subtract(10.5, 3.5) == 7.0


class TestMultiple:
    def test_positive_numbers(self):
        assert multiple(6, 7) == 42

    def test_by_zero(self):
        assert multiple(100, 0) == 0

    def test_negative_by_negative(self):
        assert multiple(-2, -3) == 6

    def test_floats(self):
        assert multiple(3.0, 2.5) == 7.5


class TestDivision:
    def test_even_division(self):
        assert division(20, 4) == 5.0

    def test_uneven_division(self):
        assert division(7, 3) == pytest.approx(2.3333, rel=1e-3)

    def test_division_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            division(1, 0)

    def test_negative_division(self):
        assert division(-9, 3) == -3.0


class TestRemainder:
    def test_basic(self):
        assert remainder(17, 5) == 2

    def test_no_remainder(self):
        assert remainder(20, 5) == 0

    def test_remainder_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            remainder(10, 0)


class TestPower:
    def test_basic(self):
        assert power(3, 3) == 27

    def test_power_of_zero(self):
        assert power(99, 0) == 1

    def test_zero_base(self):
        assert power(0, 10) == 0

    def test_fractional_exponent(self):
        assert power(4, 0.5) == 2.0
