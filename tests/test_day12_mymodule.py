import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '12_Day_Modules'))

from mymodule import generate_full_name, sum_two_nums, gravity, person


class TestGenerateFullName:
    def test_basic(self):
        assert generate_full_name('Asabeneh', 'Yetayeh') == 'Asabeneh Yetayeh'

    def test_different_names(self):
        assert generate_full_name('Jane', 'Doe') == 'Jane Doe'

    def test_single_char_names(self):
        assert generate_full_name('X', 'Y') == 'X Y'

    def test_return_type(self):
        assert isinstance(generate_full_name('A', 'B'), str)

    def test_space_separator(self):
        parts = generate_full_name('First', 'Last').split(' ')
        assert len(parts) == 2


class TestSumTwoNums:
    def test_positive(self):
        assert sum_two_nums(1, 9) == 10

    def test_negative(self):
        assert sum_two_nums(-5, -3) == -8

    def test_zero(self):
        assert sum_two_nums(0, 0) == 0

    def test_mixed(self):
        assert sum_two_nums(-10, 15) == 5

    def test_floats(self):
        assert sum_two_nums(3.14, 2.86) == 6.0


class TestModuleData:
    def test_gravity_value(self):
        assert gravity == 9.81

    def test_person_firstname(self):
        assert person['firstname'] == 'Asabeneh'

    def test_person_age(self):
        assert person['age'] == 250

    def test_person_country(self):
        assert person['country'] == 'Finland'

    def test_person_city(self):
        assert person['city'] == 'Helsinki'
