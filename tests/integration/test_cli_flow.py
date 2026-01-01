"""
Integration tests for the CLI flows in the Console-Based Python Todo Application.
"""
import unittest
from todo_app.services.task_service import TaskService
from todo_app.cli.menu import Menu


class TestCLIFlow(unittest.TestCase):
    """
    Integration tests for CLI flows.
    """

    def setUp(self):
        """Set up a fresh TaskService and Menu instance for each test."""
        self.task_service = TaskService()
        self.menu = Menu(self.task_service)

    def test_basic_task_lifecycle(self):
        """Test the basic lifecycle of a task: add, view, complete, delete."""
        # Add a task
        task = self.task_service.add_task("Test task", priority="high")
        self.assertEqual(task.content, "Test task")
        self.assertEqual(task.priority, "high")
        self.assertFalse(task.completed)

        # Verify it's in the list
        all_tasks = self.task_service.get_all_tasks()
        self.assertEqual(len(all_tasks), 1)
        self.assertEqual(all_tasks[0].id, task.id)

        # Mark as complete
        completed_task = self.task_service.mark_task_complete(task.id)
        self.assertTrue(completed_task.completed)

        # Delete the task
        result = self.task_service.delete_task(task.id)
        self.assertTrue(result)

        # Verify it's gone
        all_tasks_after_delete = self.task_service.get_all_tasks()
        self.assertEqual(len(all_tasks_after_delete), 0)

    def test_filter_and_sort_functionality(self):
        """Test filtering and sorting functionality."""
        # Add tasks with different priorities and statuses
        task1 = self.task_service.add_task("Low priority task", priority="low")
        task2 = self.task_service.add_task("High priority task", priority="high")
        task3 = self.task_service.add_task("Medium priority task", priority="medium")

        # Mark one as complete
        self.task_service.mark_task_complete(task2.id)

        # Test filtering by priority
        high_priority_tasks = self.task_service.filter_tasks(priority="high")
        self.assertEqual(len(high_priority_tasks), 1)
        self.assertEqual(high_priority_tasks[0].id, task2.id)

        # Test filtering by status
        completed_tasks = self.task_service.filter_tasks(status="completed")
        self.assertEqual(len(completed_tasks), 1)
        self.assertEqual(completed_tasks[0].id, task2.id)

        incomplete_tasks = self.task_service.filter_tasks(status="incomplete")
        self.assertEqual(len(incomplete_tasks), 2)

        # Test sorting by priority
        sorted_by_priority = self.task_service.sort_tasks("priority", reverse=True)
        # High priority should be first
        self.assertEqual(sorted_by_priority[0].id, task2.id)

    def test_task_editing_flow(self):
        """Test editing task properties."""
        # Add a task
        original_task = self.task_service.add_task("Original task", priority="low")
        self.assertEqual(original_task.content, "Original task")
        self.assertEqual(original_task.priority, "low")

        # Update the task
        updated_task = self.task_service.update_task(
            original_task.id,
            content="Updated task",
            priority="high"
        )

        self.assertEqual(updated_task.content, "Updated task")
        self.assertEqual(updated_task.priority, "high")


if __name__ == '__main__':
    unittest.main()