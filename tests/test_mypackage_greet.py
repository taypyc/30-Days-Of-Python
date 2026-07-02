import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from mypackage.greet import greet_person


class TestGreetPerson:
    def test_basic_greeting(self):
        result = greet_person('Asabeneh', 'Yetayeh')
        assert result == 'Asabeneh Yetayeh, welcome to 30DaysOfPython Challenge!'

    def test_different_names(self):
        result = greet_person('John', 'Doe')
        assert result == 'John Doe, welcome to 30DaysOfPython Challenge!'

    def test_single_char_names(self):
        result = greet_person('A', 'B')
        assert result == 'A B, welcome to 30DaysOfPython Challenge!'

    def test_empty_strings(self):
        result = greet_person('', '')
        assert result == ' , welcome to 30DaysOfPython Challenge!'

    def test_return_type(self):
        result = greet_person('Test', 'User')
        assert isinstance(result, str)

    def test_contains_welcome(self):
        result = greet_person('Jane', 'Smith')
        assert 'welcome' in result

    def test_contains_full_name(self):
        result = greet_person('Jane', 'Smith')
        assert 'Jane Smith' in result
