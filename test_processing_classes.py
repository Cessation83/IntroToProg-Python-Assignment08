# ------------------------------------------------------------------------------------------------- #
# Title: Assignment 08 / Final
# # Description: A collection of classes for managing the application
# ChangeLog: (Who, When, What)
# Mike Luke,12.6.2025,Created Script
# ------------------------------------------------------------------------------------------------- #
import json
import tempfile
import unittest
from processing_classes import FileProcessor
import data_classes

class TestFileProcessor(unittest.TestCase):
    def setUp(self):
        # Create a temporary file for testing
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_file_name = self.temp_file.name
        self.employee_data = []

    def tearDown(self):
        # Clean up and delete the temporary file
        self.temp_file.close()

    def test_read_data_from_file(self):
        # Create some sample data and write it to the temporary file
        sample_data = [
            {"FirstName": "John", "LastName": "Doe", "ReviewDate": "2030-01-01", "ReviewRating": 5},
            {"FirstName": "Alice", "LastName": "Smith", "ReviewDate": "2030-01-01", "ReviewRating": 4},
        ]
        with open(self.temp_file_name, "w") as file:
            json.dump(sample_data, file)

# Call read data method and returns expected data
        FileProcessor.read_employee_data_from_file(
            self.temp_file_name,
            self.employee_data,
            employee_type=data_classes.Employee)

# Check list contains expected employee data
        self.assertEqual(len(self.employee_data), len(sample_data))
        self.assertEqual(self.employee_data[0].first_name, "John")
        self.assertEqual(self.employee_data[1].last_name, "Smith")
        self.assertEqual(self.employee_data[0].review_date, "2030-01-01")
        self.assertEqual(self.employee_data[1].review_rating, 4)


if __name__ == "__main__":
    unittest.main()
