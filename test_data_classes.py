# ------------------------------------------------------------------------------------------------- #
# Title: Assignment 08 / Final
# # Description: A collection of classes for managing the application
# ChangeLog: (Who, When, What)
# Mike Luke,12.6.2025,Created Script
# ------------------------------------------------------------------------------------------------- #

import unittest
from data_classes import Person, Employee

class TestPerson(unittest.TestCase):
    def test_person_init(self):
        person= Person(first_name="John", last_name="Doe")
        self.assertEqual(person.first_name, "John")
        self.assertEqual(person.last_name, "Doe")

    def test_person_invalid_name(self):
        with self.assertRaises(ValueError):
            Person(first_name="123", last_name="Doe")
        with self.assertRaises(ValueError):
            Person(first_name="John", last_name="123")

    def test_employee_invalid_inputs(self):
# Test invalid date format
        with self.assertRaises(ValueError):
            Employee(first_name="John", last_name="Doe", review_date="12/06/2025", review_rating=3)
# Test invalid rating (not 1-5)
        with self.assertRaises(ValueError):
            Employee(first_name="John", last_name="Doe", review_date="2025-12-06", review_rating=10)

# Test valid employee
    def test_employee_valid_int_and_str(self):
        employee = Employee(first_name="John", last_name="Doe",
                            review_date="1900-01-01", review_rating=3)
        self.assertEqual(employee.first_name, "John")
        self.assertEqual(employee.last_name, "Doe")
        self.assertEqual(employee.review_date, "1900-01-01")
        self.assertEqual(employee.review_rating, 3)

# Test the __str__ method
        expected_str = "John,Doe,1900-01-01,3"
        self.assertEqual(str(employee), expected_str)

if __name__ == '__main__':
    unittest.main()