# ------------------------------------------------------------------------------------------------- #
# Title: Assignment 08 / Final
# # Description: A collection of classes for managing the application
# ChangeLog: (Who, When, What)
# Mike Luke,12.6.2025,Created Script
# ------------------------------------------------------------------------------------------------- #

import unittest
from random import choice
from unittest.mock import patch
from presentation_classes import IO

# ------------------------------------------------------------------------------- #
# Title: Test Presentation Classes Module
# # Description: A collection of tests for the presentation classes module
# ChangeLog: (Who, When, What)
# RRoot,1.5.2030,Created Script
# ------------------------------------------------------------------------------- #

import unittest
import data_classes
from unittest.mock import patch
from presentation_classes import IO

class TestIO(unittest.TestCase):
    def setUp(self):
        self.employee_data = []

    def test_input_menu_choice(self):
        with patch('builtins.input', return_value='2'):
            choice = IO.input_menu_choice()
            self.assertEqual(choice, '2')

    def test_input_student_data(self):
        with patch('builtins.input', side_effect=['John', 'Doe', '2030-01-01', 5]):
            IO.input_employee_data(self.employee_data, employee_type = data_classes.Employee)
            self.assertEqual(len(self.employee_data), 1)
            self.assertEqual(self.employee_data[0].first_name, 'John')
            self.assertEqual(self.employee_data[0].last_name, 'Doe')
            self.assertEqual(self.employee_data[0].review_date, '2030-01-01')
            self.assertEqual(self.employee_data[0].review_rating, 5)

        with patch('builtins.input', side_effect=['Alice', 'Smith', 'invalid']):
            IO.input_employee_data(self.employee_data, employee_type = data_classes.Employee)
            self.assertEqual(len(self.employee_data), 1)  # Data should not be added due to invalid input

if __name__ == "__main__":
    unittest.main()