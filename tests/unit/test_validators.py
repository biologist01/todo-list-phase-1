"""
Unit tests for the validation utilities in the Console-Based Python Todo Application.
"""
import unittest
from datetime import datetime
from todo_app.utils.validators import (
    validate_task_content,
    validate_priority,
    validate_date,
    validate_task_id,
    validate_menu_choice,
    validate_tag,
    validate_recurrence_pattern
)


class TestValidators(unittest.TestCase):
    """
    Unit tests for validation utilities.
    """

    def test_validate_task_content(self):
        """Test task content validation."""
        # Valid content
        self.assertTrue(validate_task_content("Valid task content"))
        self.assertTrue(validate_task_content("A"))  # Minimum content

        # Invalid content
        self.assertFalse(validate_task_content(""))  # Empty
        self.assertFalse(validate_task_content("   "))  # Whitespace only
        self.assertFalse(validate_task_content("x" * 10001))  # Too long

    def test_validate_priority(self):
        """Test priority validation."""
        # Valid priorities
        self.assertTrue(validate_priority("low"))
        self.assertTrue(validate_priority("medium"))
        self.assertTrue(validate_priority("high"))
        self.assertTrue(validate_priority("LOW"))  # Case insensitive
        self.assertTrue(validate_priority("Medium"))  # Case insensitive
        self.assertTrue(validate_priority("HIGH"))  # Case insensitive

        # Invalid priorities
        self.assertFalse(validate_priority("invalid"))
        self.assertFalse(validate_priority(""))
        self.assertFalse(validate_priority("urgent"))

    def test_validate_date(self):
        """Test date validation."""
        from datetime import datetime, timedelta

        # Valid date - use a date far in the future directly
        result = validate_date("2030-12-31")
        self.assertIsInstance(result, datetime)

        # Invalid dates
        self.assertFalse(validate_date(""))  # Empty
        self.assertFalse(validate_date("invalid"))  # Invalid format
        self.assertFalse(validate_date("2022-02-30"))  # Invalid date
        # Test past date (should be invalid based on current implementation)
        past_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        self.assertFalse(validate_date(past_date))

    def test_validate_task_id(self):
        """Test task ID validation."""
        # Valid IDs
        self.assertEqual(validate_task_id("1"), 1)
        self.assertEqual(validate_task_id("123"), 123)

        # Invalid IDs
        self.assertFalse(validate_task_id(""))  # Empty
        self.assertFalse(validate_task_id("invalid"))  # Non-numeric
        self.assertFalse(validate_task_id("-1"))  # Negative
        self.assertFalse(validate_task_id("0"))  # Zero

        # Test with max_id constraint
        self.assertFalse(validate_task_id("5", max_id=3))  # Exceeds max
        self.assertEqual(validate_task_id("2", max_id=3), 2)  # Within max

    def test_validate_menu_choice(self):
        """Test menu choice validation."""
        # Valid numeric choices
        self.assertEqual(validate_menu_choice("1"), 1)
        self.assertEqual(validate_menu_choice("5"), 5)
        self.assertEqual(validate_menu_choice("9"), 9)

        # Valid text commands
        self.assertEqual(validate_menu_choice("add"), 1)
        self.assertEqual(validate_menu_choice("list"), 2)
        self.assertEqual(validate_menu_choice("complete"), 3)
        self.assertEqual(validate_menu_choice("edit"), 4)
        self.assertEqual(validate_menu_choice("delete"), 5)
        self.assertEqual(validate_menu_choice("filter"), 6)
        self.assertEqual(validate_menu_choice("sort"), 7)
        self.assertEqual(validate_menu_choice("recurring"), 8)
        self.assertEqual(validate_menu_choice("exit"), 9)
        self.assertEqual(validate_menu_choice("quit"), 9)

        # Invalid choices
        self.assertFalse(validate_menu_choice(""))  # Empty
        self.assertFalse(validate_menu_choice("invalid"))  # Invalid text
        self.assertFalse(validate_menu_choice("10"))  # Out of range
        self.assertFalse(validate_menu_choice("0"))  # Out of range

    def test_validate_tag(self):
        """Test tag validation."""
        # Valid tags
        self.assertTrue(validate_tag("work"))
        self.assertTrue(validate_tag("personal"))
        self.assertTrue(validate_tag("important task"))  # With space
        self.assertTrue(validate_tag("task-item"))  # With hyphen
        self.assertTrue(validate_tag("task_item"))  # With underscore

        # Invalid tags
        self.assertFalse(validate_tag(""))  # Empty
        self.assertFalse(validate_tag("   "))  # Whitespace only
        self.assertFalse(validate_tag("x" * 51))  # Too long
        self.assertFalse(validate_tag("invalid@tag"))  # Invalid characters

    def test_validate_recurrence_pattern(self):
        """Test recurrence pattern validation."""
        # Valid patterns
        self.assertTrue(validate_recurrence_pattern("daily"))
        self.assertTrue(validate_recurrence_pattern("weekly"))
        self.assertTrue(validate_recurrence_pattern("monthly"))
        self.assertTrue(validate_recurrence_pattern("yearly"))
        self.assertTrue(validate_recurrence_pattern("DAILY"))  # Case insensitive

        # Invalid patterns
        self.assertFalse(validate_recurrence_pattern(""))
        self.assertFalse(validate_recurrence_pattern("invalid"))
        self.assertFalse(validate_recurrence_pattern("hourly"))


if __name__ == '__main__':
    unittest.main()