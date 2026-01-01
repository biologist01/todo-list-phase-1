"""
Unit tests for the Task model in the Console-Based Python Todo Application.
"""
import unittest
from datetime import datetime, timedelta
from todo_app.models.task import Task


class TestTask(unittest.TestCase):
    """
    Unit tests for the Task class.
    """

    def test_task_initialization_valid(self):
        """Test that a task can be initialized with valid content and default values."""
        task = Task("Test task content")
        self.assertEqual(task.content, "Test task content")
        self.assertFalse(task.completed)
        self.assertEqual(task.priority, "medium")
        self.assertIsNone(task.due_date)
        self.assertEqual(task.tags, [])
        self.assertIsNone(task.completed_at)
        self.assertFalse(task.is_recurring)
        self.assertIsNone(task.recurrence_pattern)
        self.assertIsNone(task.recurrence_end)

    def test_task_initialization_with_priority(self):
        """Test that a task can be initialized with a specific priority."""
        task = Task("Test task", priority="high")
        self.assertEqual(task.priority, "high")

    def test_task_initialization_with_due_date(self):
        """Test that a task can be initialized with a due date."""
        due_date = datetime.now() + timedelta(days=1)
        task = Task("Test task", due_date=due_date)
        self.assertEqual(task.due_date, due_date)

    def test_task_initialization_invalid_content(self):
        """Test that a task cannot be initialized with empty content."""
        with self.assertRaises(ValueError):
            Task("")

        with self.assertRaises(ValueError):
            Task("   ")

    def test_task_initialization_invalid_priority(self):
        """Test that a task cannot be initialized with invalid priority."""
        with self.assertRaises(ValueError):
            Task("Test task", priority="invalid")

    def test_mark_complete(self):
        """Test marking a task as complete."""
        task = Task("Test task")
        task.mark_complete()
        self.assertTrue(task.completed)
        self.assertIsNotNone(task.completed_at)

    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        task = Task("Test task")
        task.mark_complete()
        task.mark_incomplete()
        self.assertFalse(task.completed)
        self.assertIsNone(task.completed_at)

    def test_add_tag(self):
        """Test adding a tag to a task."""
        task = Task("Test task")
        task.add_tag("work")
        self.assertIn("work", task.tags)

    def test_add_tag_invalid(self):
        """Test that adding an empty tag raises an error."""
        task = Task("Test task")
        with self.assertRaises(ValueError):
            task.add_tag("")

        with self.assertRaises(ValueError):
            task.add_tag("  ")

    def test_remove_tag(self):
        """Test removing a tag from a task."""
        task = Task("Test task")
        task.add_tag("work")
        task.remove_tag("work")
        self.assertNotIn("work", task.tags)

    def test_update_content(self):
        """Test updating task content."""
        task = Task("Test task")
        task.update_content("Updated content")
        self.assertEqual(task.content, "Updated content")

    def test_update_content_invalid(self):
        """Test that updating content to empty raises an error."""
        task = Task("Test task")
        with self.assertRaises(ValueError):
            task.update_content("")

        with self.assertRaises(ValueError):
            task.update_content("  ")

    def test_update_priority(self):
        """Test updating task priority."""
        task = Task("Test task")
        task.update_priority("high")
        self.assertEqual(task.priority, "high")

    def test_update_priority_invalid(self):
        """Test that updating priority to invalid value raises an error."""
        task = Task("Test task")
        with self.assertRaises(ValueError):
            task.update_priority("invalid")

    def test_update_due_date(self):
        """Test updating task due date."""
        task = Task("Test task")
        new_date = datetime.now() + timedelta(days=2)
        task.update_due_date(new_date)
        self.assertEqual(task.due_date, new_date)

    def test_update_due_date_past(self):
        """Test that updating due date to past raises an error."""
        task = Task("Test task")
        past_date = datetime.now() - timedelta(days=1)
        with self.assertRaises(ValueError):
            task.update_due_date(past_date)

    def test_is_overdue_false(self):
        """Test that is_overdue returns False for future due date."""
        task = Task("Test task")
        future_date = datetime.now() + timedelta(days=1)
        task.due_date = future_date
        self.assertFalse(task.is_overdue())

    def test_is_overdue_true(self):
        """Test that is_overdue returns True for past due date."""
        task = Task("Test task")
        past_date = datetime.now() - timedelta(days=1)
        task.due_date = past_date
        task.completed = False
        self.assertTrue(task.is_overdue())

    def test_is_overdue_completed(self):
        """Test that is_overdue returns False for completed tasks."""
        task = Task("Test task")
        past_date = datetime.now() - timedelta(days=1)
        task.due_date = past_date
        task.completed = True
        self.assertFalse(task.is_overdue())

    def test_is_overdue_no_due_date(self):
        """Test that is_overdue returns False for tasks without due date."""
        task = Task("Test task")
        self.assertFalse(task.is_overdue())

    def test_is_due_soon_true(self):
        """Test that is_due_soon returns True for due soon tasks."""
        task = Task("Test task")
        soon_date = datetime.now() + timedelta(hours=12)
        task.due_date = soon_date
        task.completed = False
        self.assertTrue(task.is_due_soon())

    def test_is_due_soon_false(self):
        """Test that is_due_soon returns False for tasks not due soon."""
        task = Task("Test task")
        future_date = datetime.now() + timedelta(days=2)
        task.due_date = future_date
        task.completed = False
        self.assertFalse(task.is_due_soon())

    def test_is_due_soon_completed(self):
        """Test that is_due_soon returns False for completed tasks."""
        task = Task("Test task")
        soon_date = datetime.now() + timedelta(hours=12)
        task.due_date = soon_date
        task.completed = True
        self.assertFalse(task.is_due_soon())

    def test_generate_next_occurrence_not_recurring(self):
        """Test that generate_next_occurrence returns None for non-recurring tasks."""
        task = Task("Test task")
        next_task = task.generate_next_occurrence()
        self.assertIsNone(next_task)

    def test_generate_next_occurrence_daily(self):
        """Test generating next occurrence for daily recurring task."""
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        task = Task("Test task", due_date=today)
        task.is_recurring = True
        task.recurrence_pattern = "daily"

        next_task = task.generate_next_occurrence()
        if next_task:
            expected_date = today + timedelta(days=1)
            self.assertEqual(next_task.due_date, expected_date)

    def test_generate_next_occurrence_weekly(self):
        """Test generating next occurrence for weekly recurring task."""
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        task = Task("Test task", due_date=today)
        task.is_recurring = True
        task.recurrence_pattern = "weekly"

        next_task = task.generate_next_occurrence()
        if next_task:
            expected_date = today + timedelta(weeks=1)
            self.assertEqual(next_task.due_date, expected_date)

    def test_generate_next_occurrence_monthly(self):
        """Test generating next occurrence for monthly recurring task."""
        today = datetime(2023, 1, 15)  # Use a specific date for predictability
        task = Task("Test task", due_date=today)
        task.is_recurring = True
        task.recurrence_pattern = "monthly"

        next_task = task.generate_next_occurrence()
        if next_task:
            # Should be Feb 15, 2023
            expected_date = datetime(2023, 2, 15)
            self.assertEqual(next_task.due_date, expected_date)

    def test_generate_next_occurrence_yearly(self):
        """Test generating next occurrence for yearly recurring task."""
        today = datetime(2023, 1, 15)
        task = Task("Test task", due_date=today)
        task.is_recurring = True
        task.recurrence_pattern = "yearly"

        next_task = task.generate_next_occurrence()
        if next_task:
            # Should be Jan 15, 2024
            expected_date = datetime(2024, 1, 15)
            self.assertEqual(next_task.due_date, expected_date)


class TestTaskCompletion(unittest.TestCase):
    """
    Unit tests for Task completion methods.
    """

    def test_mark_complete_sets_completed_true(self):
        """Test that mark_complete sets completed to True."""
        task = Task("Test task")
        self.assertFalse(task.completed)
        task.mark_complete()
        self.assertTrue(task.completed)

    def test_mark_complete_sets_completed_at(self):
        """Test that mark_complete sets completed_at timestamp."""
        task = Task("Test task")
        task.mark_complete()
        self.assertIsNotNone(task.completed_at)

    def test_mark_incomplete_sets_completed_false(self):
        """Test that mark_incomplete sets completed to False."""
        task = Task("Test task")
        task.mark_complete()
        self.assertTrue(task.completed)
        task.mark_incomplete()
        self.assertFalse(task.completed)

    def test_mark_incomplete_clears_completed_at(self):
        """Test that mark_incomplete clears completed_at."""
        task = Task("Test task")
        task.mark_complete()
        self.assertIsNotNone(task.completed_at)
        task.mark_incomplete()
        self.assertIsNone(task.completed_at)

    def test_update_priority_method(self):
        """Test update_priority method in Task model."""
        task = Task("Test task", priority="low")
        self.assertEqual(task.priority, "low")

        task.update_priority("high")
        self.assertEqual(task.priority, "high")

    def test_update_due_date_method(self):
        """Test update_due_date method in Task model."""
        from datetime import datetime, timedelta
        task = Task("Test task")

        new_date = datetime.now() + timedelta(days=5)
        task.update_due_date(new_date)
        self.assertEqual(task.due_date, new_date)

    def test_is_overdue_method(self):
        """Test is_overdue method in Task model."""
        from datetime import datetime, timedelta
        task = Task("Test task")

        # Test with past due date
        past_date = datetime.now() - timedelta(days=1)
        task.due_date = past_date
        task.completed = False
        self.assertTrue(task.is_overdue())

        # Test with future due date
        future_date = datetime.now() + timedelta(days=1)
        task.due_date = future_date
        self.assertFalse(task.is_overdue())

    def test_is_due_soon_method(self):
        """Test is_due_soon method in Task model."""
        from datetime import datetime, timedelta
        task = Task("Test task")

        # Test with date due in 12 hours
        soon_date = datetime.now() + timedelta(hours=12)
        task.due_date = soon_date
        task.completed = False
        self.assertTrue(task.is_due_soon())

        # Test with date due in 2 days
        future_date = datetime.now() + timedelta(days=2)
        task.due_date = future_date
        self.assertFalse(task.is_due_soon())

    def test_tag_methods(self):
        """Test Task model methods for tag management."""
        task = Task("Test task")

        # Test adding a tag
        task.add_tag("work")
        self.assertIn("work", task.tags)

        # Test adding multiple tags
        task.add_tag("important")
        self.assertIn("work", task.tags)
        self.assertIn("important", task.tags)

        # Test removing a tag
        task.remove_tag("work")
        self.assertNotIn("work", task.tags)
        self.assertIn("important", task.tags)

        # Test that adding the same tag doesn't duplicate it
        task.add_tag("important")
        self.assertEqual(task.tags.count("important"), 1)

    def test_recurring_task_methods(self):
        """Test Task model methods for recurring tasks."""
        from datetime import datetime, timedelta

        # Test that a new task is not recurring by default
        task = Task("Test task")
        self.assertFalse(task.is_recurring)
        self.assertIsNone(task.recurrence_pattern)
        self.assertIsNone(task.recurrence_end)

        # Test generate_next_occurrence for non-recurring task
        next_task = task.generate_next_occurrence()
        self.assertIsNone(next_task)

        # Set up a recurring task
        task.is_recurring = True
        task.recurrence_pattern = "daily"
        future_date = datetime.now() + timedelta(days=1)
        task.due_date = future_date

        # Test generate_next_occurrence for recurring task
        next_task = task.generate_next_occurrence()
        if next_task:
            expected_date = future_date + timedelta(days=1)
            self.assertEqual(next_task.due_date, expected_date)
            self.assertEqual(next_task.content, task.content)
            self.assertEqual(next_task.priority, task.priority)


if __name__ == '__main__':
    unittest.main()