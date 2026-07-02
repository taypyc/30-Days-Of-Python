import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from mymodule import generate_full_name, sum_two_nums, gravity, person


class TestGenerateFullName:
    def test_basic(self):
        assert generate_full_name('Asabeneh', 'Yetayeh') == 'Asabeneh Yetayeh'

    def test_different_names(self):
        assert generate_full_name('John', 'Doe') == 'John Doe'

    def test_single_char(self):
        assert generate_full_name('A', 'B') == 'A B'

    def test_has_space_separator(self):
        result = generate_full_name('First', 'Last')
        assert ' ' in result

    def test_return_type(self):
        assert isinstance(generate_full_name('X', 'Y'), str)

    def test_empty_strings(self):
        assert generate_full_name('', '') == ' '


class TestSumTwoNums:
    def test_positive_numbers(self):
        assert sum_two_nums(3, 4) == 7

    def test_negative_numbers(self):
        assert sum_two_nums(-3, -4) == -7

    def test_mixed_signs(self):
        assert sum_two_nums(-5, 10) == 5

    def test_zeros(self):
        assert sum_two_nums(0, 0) == 0

    def test_floats(self):
        assert sum_two_nums(1.5, 2.5) == 4.0

    def test_large_numbers(self):
        assert sum_two_nums(1000000, 2000000) == 3000000


class TestModuleConstants:
    def test_gravity_value(self):
        assert gravity == 9.81

    def test_gravity_type(self):
        assert isinstance(gravity, float)

    def test_person_is_dict(self):
        assert isinstance(person, dict)

    def test_person_has_firstname(self):
        assert 'firstname' in person
        assert person['firstname'] == 'Asabeneh'

    def test_person_has_age(self):
        assert 'age' in person
        assert person['age'] == 250

    def test_person_has_country(self):
        assert 'country' in person
        assert person['country'] == 'Finland'

    def test_person_has_city(self):
        assert 'city' in person
        assert person['city'] == 'Helsinki'

    def test_person_keys(self):
        expected_keys = {'firstname', 'age', 'country', 'city'}
        assert set(person.keys()) == expected_keys
