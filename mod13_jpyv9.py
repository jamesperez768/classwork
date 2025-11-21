import unittest
from datetime import datetime

class InputValidator:
    """A collection of static methods to validate the five project inputs."""
    @staticmethod
    def is_valid_symbol(symbol):
        """Constraint: capitalized, 1-7 alpha characters"""
        if not isinstance(symbol, str):
            return False
        if not 1 <= len(symbol) <= 7:
            return False
        if not symbol.isalpha():
            return False
        if not symbol.isupper():
            return False
        return True

    @staticmethod
    def is_valid_chart_type(chart_type):
        """Constraint: 1 numeric character, 1 or 2"""
        if not isinstance(chart_type, str):
            return False
        if len(chart_type) != 1:
            return False
        return chart_type in ('1', '2')

    @staticmethod
    def is_valid_time_series(series):
        """Constraint: 1 numeric character, 1 - 4"""
        if not isinstance(series, str):
            return False
        if len(series) != 1:
            return False
        return series in ('1', '2', '3', '4')

    @staticmethod
    def is_valid_date(date_str):
        """Constraint: date type YYYY-MM-DD"""
        if not isinstance(date_str, str):
            return False
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return True
        except ValueError:
            return False

class TestProject3Inputs(unittest.TestCase):
    
    def test_symbol_valid_cases(self):
        self.assertTrue(InputValidator.is_valid_symbol("GOOG"))
        self.assertTrue(InputValidator.is_valid_symbol("A"))
        self.assertTrue(InputValidator.is_valid_symbol("ABCDEFG"))

    def test_symbol_invalid_length(self):
        self.assertFalse(InputValidator.is_valid_symbol("")) 
        self.assertFalse(InputValidator.is_valid_symbol("ABCDEFGH")) 

    def test_symbol_invalid_characters(self):
        self.assertFalse(InputValidator.is_valid_symbol("TSLA1")) 
        self.assertFalse(InputValidator.is_valid_symbol("MSFT!"))

    def test_symbol_invalid_case(self):
        self.assertFalse(InputValidator.is_valid_symbol("appl"))
        self.assertFalse(InputValidator.is_valid_symbol("Goog"))

    def test_chart_type_valid_cases(self):
        self.assertTrue(InputValidator.is_valid_chart_type('1'))
        self.assertTrue(InputValidator.is_valid_chart_type('2'))

    def test_chart_type_invalid_value(self):
        self.assertFalse(InputValidator.is_valid_chart_type('3'))
        self.assertFalse(InputValidator.is_valid_chart_type('0'))
        self.assertFalse(InputValidator.is_valid_chart_type('a'))

    def test_chart_type_invalid_length(self):
        self.assertFalse(InputValidator.is_valid_chart_type('12')) 
        self.assertFalse(InputValidator.is_valid_chart_type("")) 

    def test_time_series_valid_cases(self):
        self.assertTrue(InputValidator.is_valid_time_series('1')) 
        self.assertTrue(InputValidator.is_valid_time_series('2')) 
        self.assertTrue(InputValidator.is_valid_time_series('3')) 
        self.assertTrue(InputValidator.is_valid_time_series('4')) 

    def test_time_series_invalid_value(self):
        self.assertFalse(InputValidator.is_valid_time_series('5'))   
        self.assertFalse(InputValidator.is_valid_time_series('0'))  
        self.assertFalse(InputValidator.is_valid_time_series('a'))   

    def test_time_series_invalid_length(self):
        self.assertFalse(InputValidator.is_valid_time_series('12'))
        self.assertFalse(InputValidator.is_valid_time_series("")) 

    def test_date_valid_cases(self):
        self.assertTrue(InputValidator.is_valid_date('2025-01-01'))
        self.assertTrue(InputValidator.is_valid_date('1999-12-31'))
        self.assertTrue(InputValidator.is_valid_date('2024-02-29'))

    def test_date_invalid_format(self):
        self.assertFalse(InputValidator.is_valid_date('01/01/2025')) 
        self.assertFalse(InputValidator.is_valid_date('20250101'))
        self.assertFalse(InputValidator.is_valid_date('2025-1-1'))

    def test_date_invalid_calendar_date(self):
        self.assertFalse(InputValidator.is_valid_date('2025-02-30'))
        self.assertFalse(InputValidator.is_valid_date('2025-13-01'))

    def test_end_date_valid_cases(self):
        self.assertTrue(InputValidator.is_valid_date('2025-11-21'))
    
    def test_end_date_invalid_format(self):
        self.assertFalse(InputValidator.is_valid_date('21/11/2025'))

if __name__ == '__main__':
    unittest.main()