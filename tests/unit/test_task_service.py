"""
Unit tests for the TaskService in the Console-Based Python Todo Application.
"""
import unittest
from datetime import datetime, timedelta
from todo_app.services.task_service import TaskService
from todo_app.models.task import Task


class TestTaskService(unittest.TestCase):
    """
    Unit tests for the TaskService class.
    """

    def setUp(self):
        """Set up a fresh TaskService instance for each test."""
        self.service = TaskService()

    def test_add_task_valid(self):
        """Test adding a valid task."""
        task = self.service.add_task("Test task content")
        self.assertIsInstance(task, Task)
        self.assertEqual(task.content, "Test task content")
        self.assertEqual(task.id, 1)

    def test_add_task_with_priority(self):
        """Test adding a task with specific priority."""
        task = self.service.add_task("Test task", priority="high")
        self.assertEqual(task.priority, "high")

    def test_add_task_with_due_date(self):
        """Test adding a task with due date."""
        due_date = datetime.now() + timedelta(days=1)
        task = self.service.add_task("Test task", due_date=due_date)
        self.assertEqual(task.due_date, due_date)

    def test_add_task_invalid_content(self):
        """Test that adding a task with invalid content raises an error."""
        with self.assertRaises(ValueError):
            self.service.add_task("")

        with self.assertRaises(ValueError):
            self.service.add_task("   ")

    def test_get_task_exists(self):
        """Test retrieving an existing task."""
        task = self.service.add_task("Test task")
        retrieved_task = self.service.get_task(task.id)
        self.assertEqual(retrieved_task.id, task.id)
        self.assertEqual(retrieved_task.content, task.content)

    def test_get_task_not_exists(self):
        """Test retrieving a non-existent task raises an error."""
        with self.assertRaises(ValueError):
            self.service.get_task(999)

    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        all_tasks = self.service.get_all_tasks()

        self.assertEqual(len(all_tasks), 2)
        self.assertIn(task1, all_tasks)
        self.assertIn(task2, all_tasks)

    def test_update_task_content(self):
        """Test updating task content."""
        task = self.service.add_task("Original task")
        updated_task = self.service.update_task(task.id, content="Updated task")
        self.assertEqual(updated_task.content, "Updated task")

    def test_update_task_priority(self):
        """Test updating task priority."""
        task = self.service.add_task("Test task")
        updated_task = self.service.update_task(task.id, priority="high")
        self.assertEqual(updated_task.priority, "high")

    def test_update_task_method(self):
        """Test TaskService update_task method for various properties."""
        task = self.service.add_task("Original task", priority="low")

        # Test updating content
        updated_task = self.service.update_task(task.id, content="Updated task")
        self.assertEqual(updated_task.content, "Updated task")

        # Test updating priority
        updated_task = self.service.update_task(task.id, priority="high")
        self.assertEqual(updated_task.priority, "high")

        # Test updating completion status
        updated_task = self.service.update_task(task.id, completed=True)
        self.assertTrue(updated_task.completed)

        # Test updating due date
        from datetime import datetime, timedelta
        new_due_date = datetime.now() + timedelta(days=5)
        updated_task = self.service.update_task(task.id, due_date=new_due_date)
        self.assertEqual(updated_task.due_date, new_due_date)

    def test_delete_task_functionality(self):
        """Test deleting a task functionality."""
        task = self.service.add_task("Test task")
        initial_count = len(self.service.get_all_tasks())

        result = self.service.delete_task(task.id)

        self.assertTrue(result)
        final_count = len(self.service.get_all_tasks())
        self.assertEqual(final_count, initial_count - 1)

        # Verify the task no longer exists
        with self.assertRaises(ValueError):
            self.service.get_task(task.id)

    def test_empty_state_handling(self):
        """Test empty state handling in TaskService."""
        # Initially, there should be no tasks
        all_tasks = self.service.get_all_tasks()
        self.assertEqual(len(all_tasks), 0)

        # Filter with no tasks should return empty list
        filtered_tasks = self.service.filter_tasks(status="completed")
        self.assertEqual(len(filtered_tasks), 0)

        # Same for incomplete
        filtered_tasks = self.service.filter_tasks(status="incomplete")
        self.assertEqual(len(filtered_tasks), 0)

    def test_filter_and_sort_methods(self):
        """Test TaskService filter and sort methods."""
        # Add tasks with different properties
        task1 = self.service.add_task("Task 1", priority="low")
        task2 = self.service.add_task("Task 2", priority="high")
        task3 = self.service.add_task("Task 3", priority="medium")

        # Mark one task as complete
        self.service.mark_task_complete(task2.id)

        # Test filtering by priority
        high_priority_tasks = self.service.filter_tasks(priority="high")
        self.assertEqual(len(high_priority_tasks), 1)
        self.assertEqual(high_priority_tasks[0].id, task2.id)

        # Test filtering by status
        completed_tasks = self.service.filter_tasks(status="completed")
        self.assertEqual(len(completed_tasks), 1)
        self.assertEqual(completed_tasks[0].id, task2.id)

        incomplete_tasks = self.service.filter_tasks(status="incomplete")
        self.assertEqual(len(incomplete_tasks), 2)

        # Test sorting by priority (high first when reverse=True)
        sorted_by_priority = self.service.sort_tasks("priority", reverse=True)
        self.assertEqual(sorted_by_priority[0].id, task2.id)  # task2 has high priority

        # Test sorting by ID
        sorted_by_id = self.service.sort_tasks("id")
        self.assertEqual(sorted_by_id[0].id, task1.id)
        self.assertEqual(sorted_by_id[1].id, task2.id)
        self.assertEqual(sorted_by_id[2].id, task3.id)

    def test_update_task_completed_true(self):
        """Test updating task completion status to True."""
        task = self.service.add_task("Test task")
        self.assertFalse(task.completed)
        updated_task = self.service.update_task(task.id, completed=True)
        self.assertTrue(updated_task.completed)

    def test_update_task_completed_false(self):
        """Test updating task completion status to False."""
        task = self.service.add_task("Test task")
        task.mark_complete()
        self.assertTrue(task.completed)
        updated_task = self.service.update_task(task.id, completed=False)
        self.assertFalse(updated_task.completed)

    def test_update_task_invalid_id(self):
        """Test updating a non-existent task raises an error."""
        with self.assertRaises(ValueError):
            self.service.update_task(999, content="Updated content")

    def test_delete_task_exists(self):
        """Test deleting an existing task."""
        task = self.service.add_task("Test task")
        result = self.service.delete_task(task.id)
        self.assertTrue(result)

        # Verify the task no longer exists
        with self.assertRaises(ValueError):
            self.service.get_task(task.id)

    def test_delete_task_not_exists(self):
        """Test deleting a non-existent task returns False."""
        result = self.service.delete_task(999)
        self.assertFalse(result)

    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        task = self.service.add_task("Test task")
        self.assertFalse(task.completed)
        marked_task = self.service.mark_task_complete(task.id)
        self.assertTrue(marked_task.completed)

    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.service.add_task("Test task")
        task.mark_complete()
        self.assertTrue(task.completed)
        marked_task = self.service.mark_task_incomplete(task.id)
        self.assertFalse(marked_task.completed)

    def test_mark_task_complete_invalid_id(self):
        """Test marking a non-existent task raises an error."""
        with self.assertRaises(ValueError):
            self.service.mark_task_complete(999)

    def test_mark_task_incomplete_invalid_id(self):
        """Test marking a non-existent task as incomplete raises an error."""
        with self.assertRaises(ValueError):
            self.service.mark_task_incomplete(999)

    def test_filter_tasks_by_status_completed(self):
        """Test filtering tasks by completed status."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        self.service.mark_task_complete(task1.id)

        completed_tasks = self.service.filter_tasks(status="completed")
        self.assertEqual(len(completed_tasks), 1)
        self.assertEqual(completed_tasks[0].id, task1.id)

    def test_filter_tasks_by_status_incomplete(self):
        """Test filtering tasks by incomplete status."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        self.service.mark_task_complete(task1.id)

        incomplete_tasks = self.service.filter_tasks(status="incomplete")
        self.assertEqual(len(incomplete_tasks), 1)
        self.assertEqual(incomplete_tasks[0].id, task2.id)

    def test_filter_tasks_by_priority(self):
        """Test filtering tasks by priority."""
        task1 = self.service.add_task("Task 1", priority="high")
        task2 = self.service.add_task("Task 2", priority="low")
        task3 = self.service.add_task("Task 3", priority="high")

        high_priority_tasks = self.service.filter_tasks(priority="high")
        self.assertEqual(len(high_priority_tasks), 2)
        self.assertIn(task1, high_priority_tasks)
        self.assertIn(task3, high_priority_tasks)

    def test_sort_tasks_by_created_at(self):
        """Test sorting tasks by creation date."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")

        sorted_tasks = self.service.sort_tasks("created_at")
        self.assertEqual(sorted_tasks[0].id, task1.id)
        self.assertEqual(sorted_tasks[1].id, task2.id)
        self.assertEqual(sorted_tasks[2].id, task3.id)

    def test_sort_tasks_by_priority(self):
        """Test sorting tasks by priority."""
        task1 = self.service.add_task("Task 1", priority="low")
        task2 = self.service.add_task("Task 2", priority="high")
        task3 = self.service.add_task("Task 3", priority="medium")

        sorted_tasks = self.service.sort_tasks("priority", reverse=True)  # High first
        self.assertEqual(sorted_tasks[0].id, task2.id)  # high priority
        self.assertEqual(sorted_tasks[1].id, task3.id)  # medium priority
        self.assertEqual(sorted_tasks[2].id, task1.id)  # low priority

    def test_get_recurring_tasks(self):
        """Test getting recurring tasks."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task2.is_recurring = True
        task2.recurrence_pattern = "daily"

        recurring_tasks = self.service.get_recurring_tasks()
        self.assertEqual(len(recurring_tasks), 1)
        self.assertEqual(recurring_tasks[0].id, task2.id)

    def test_generate_recurring_occurrences(self):
        """Test generating recurring task occurrences."""
        initial_count = len(self.service.get_all_tasks())
        self.assertEqual(initial_count, 0)

        # Add a recurring task
        due_date = datetime.now() + timedelta(days=1)
        recurring_task = self.service.add_task("Recurring Task", due_date=due_date)
        recurring_task.is_recurring = True
        recurring_task.recurrence_pattern = "daily"

        # Generate occurrences
        self.service.generate_recurring_occurrences()
        tasks_after_generation = self.service.get_all_tasks()

        # Should have the original task plus the new occurrence
        self.assertEqual(len(tasks_after_generation), 2)


    def test_get_all_tasks_empty(self):
        """Test retrieving all tasks when none exist."""
        all_tasks = self.service.get_all_tasks()
        self.assertEqual(len(all_tasks), 0)

    def test_get_all_tasks_multiple(self):
        """Test retrieving all tasks when multiple exist."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")

        all_tasks = self.service.get_all_tasks()
        self.assertEqual(len(all_tasks), 3)
        self.assertIn(task1, all_tasks)
        self.assertIn(task2, all_tasks)
        self.assertIn(task3, all_tasks)

    def test_mark_task_complete_updates_task(self):
        """Test that mark_task_complete returns the updated task."""
        task = self.service.add_task("Test task")
        self.assertFalse(task.completed)

        marked_task = self.service.mark_task_complete(task.id)
        self.assertTrue(marked_task.completed)
        self.assertEqual(marked_task.id, task.id)

    def test_mark_task_incomplete_updates_task(self):
        """Test that mark_task_incomplete returns the updated task."""
        task = self.service.add_task("Test task")
        task.mark_complete()  # Set to completed first
        self.assertTrue(task.completed)

        marked_task = self.service.mark_task_incomplete(task.id)
        self.assertFalse(marked_task.completed)
        self.assertEqual(marked_task.id, task.id)


if __name__ == '__main__':
    unittest.main()