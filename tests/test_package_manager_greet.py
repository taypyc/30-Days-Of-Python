import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '20_Day_Python_package_manager'))

from greet import greet_person


class TestGreetPerson:
    def test_basic_greeting(self):
        result = greet_person('Asabeneh', 'Yetayeh')
        assert result == 'Asabeneh Yetayeh, welcome to 30DaysOfPython Challenge!'

    def test_different_names(self):
        result = greet_person('Alice', 'Wonder')
        assert result == 'Alice Wonder, welcome to 30DaysOfPython Challenge!'

    def test_return_type(self):
        assert isinstance(greet_person('X', 'Y'), str)

    def test_contains_challenge_name(self):
        result = greet_person('Test', 'User')
        assert '30DaysOfPython' in result

    def test_name_order(self):
        result = greet_person('First', 'Last')
        assert result.startswith('First Last')
