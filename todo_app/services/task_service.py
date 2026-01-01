"""
Task service for the Console-Based Python Todo Application.

This module contains the TaskService class with business logic for task operations.
"""
from typing import List, Optional
from todo_app.models.task import Task
import datetime


class TaskService:
    """
    Provides business logic for task operations using in-memory storage.
    """

    def __init__(self):
        """
        Initialize the task service with an empty task collection.
        """
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, content: str, priority: str = "medium", due_date: Optional[datetime.datetime] = None) -> Task:
        """
        Create and add a new task to the collection.

        Args:
            content (str): The task description
            priority (str): Priority level ("low", "medium", "high")
            due_date (datetime, optional): Due date for the task

        Returns:
            Task: The newly created task with assigned ID

        Raises:
            ValueError: If content is invalid
        """
        task = Task(content, priority, due_date)
        task.id = self._next_id
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_task(self, task_id: int) -> Task:
        """
        Retrieve a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task object

        Raises:
            ValueError: If task with ID doesn't exist
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} does not exist")

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the collection.

        Returns:
            List[Task]: List of all tasks
        """
        return self._tasks.copy()

    def update_task(self, task_id: int, **kwargs) -> Task:
        """
        Update task properties.

        Args:
            task_id (int): ID of the task to update
            **kwargs: Properties to update (content, priority, due_date, etc.)

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task doesn't exist or updates are invalid
        """
        task = self.get_task(task_id)

        # Update allowed properties
        if 'content' in kwargs:
            task.update_content(kwargs['content'])
        if 'priority' in kwargs:
            task.update_priority(kwargs['priority'])
        if 'due_date' in kwargs:
            task.update_due_date(kwargs['due_date'])
        if 'completed' in kwargs:
            if kwargs['completed']:
                task.mark_complete()
            else:
                task.mark_incomplete()

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task by ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was deleted, False if not found
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._tasks.pop(i)
                return True
        return False

    def mark_task_complete(self, task_id: int) -> Task:
        """
        Mark a task as complete.

        Args:
            task_id (int): ID of the task to mark complete

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task doesn't exist
        """
        task = self.get_task(task_id)
        task.mark_complete()
        return task

    def mark_task_incomplete(self, task_id: int) -> Task:
        """
        Mark a task as incomplete.

        Args:
            task_id (int): ID of the task to mark incomplete

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task doesn't exist
        """
        task = self.get_task(task_id)
        task.mark_incomplete()
        return task

    def filter_tasks(self, **filters) -> List[Task]:
        """
        Filter tasks based on criteria.

        Args:
            **filters: Filter criteria (status, priority, tags, etc.)

        Returns:
            List[Task]: List of tasks matching the criteria
        """
        result = self._tasks.copy()

        # Apply filters
        if 'status' in filters:
            if filters['status'] == 'completed':
                result = [task for task in result if task.completed]
            elif filters['status'] == 'incomplete':
                result = [task for task in result if not task.completed]

        if 'priority' in filters:
            result = [task for task in result if task.priority == filters['priority']]

        if 'tags' in filters and isinstance(filters['tags'], list):
            # Find tasks that have all the specified tags
            result = [task for task in result if all(tag in task.tags for tag in filters['tags'])]

        if 'due_date' in filters:
            # Filter by due date (tasks with due date on the specified date)
            target_date = filters['due_date'].date()
            result = [task for task in result if task.due_date and task.due_date.date() == target_date]

        if 'overdue' in filters and filters['overdue']:
            result = [task for task in result if task.is_overdue()]

        if 'due_soon' in filters and filters['due_soon']:
            result = [task for task in result if task.is_due_soon()]

        return result

    def sort_tasks(self, sort_by: str, reverse: bool = False) -> List[Task]:
        """
        Sort tasks by specified field.

        Args:
            sort_by (str): Field to sort by ("created_at", "priority", "due_date", "status")
            reverse (bool): Whether to sort in descending order

        Returns:
            List[Task]: List of tasks in sorted order
        """
        if sort_by == "created_at":
            return sorted(self._tasks, key=lambda t: t.created_at, reverse=reverse)
        elif sort_by == "priority":
            # Define priority order: high, medium, low
            priority_order = {"high": 3, "medium": 2, "low": 1}
            return sorted(self._tasks, key=lambda t: priority_order.get(t.priority, 0), reverse=reverse)
        elif sort_by == "due_date":
            # Sort by due date, with None values at the end
            return sorted(self._tasks,
                         key=lambda t: (t.due_date is None, t.due_date or datetime.datetime.max),
                         reverse=reverse)
        elif sort_by == "status":
            # Sort by completion status (incomplete first)
            return sorted(self._tasks, key=lambda t: t.completed, reverse=reverse)
        else:
            # Default sort by ID
            return sorted(self._tasks, key=lambda t: t.id, reverse=reverse)

    def get_recurring_tasks(self) -> List[Task]:
        """
        Get all recurring tasks.

        Returns:
            List[Task]: List of recurring tasks
        """
        return [task for task in self._tasks if task.is_recurring]

    def generate_recurring_occurrences(self) -> None:
        """
        Generate new occurrences for recurring tasks.
        """
        recurring_tasks = self.get_recurring_tasks()
        for task in recurring_tasks:
            next_occurrence = task.generate_next_occurrence()
            if next_occurrence:
                # Add the new occurrence to the task list
                next_occurrence.id = self._next_id
                self._next_id += 1
                self._tasks.append(next_occurrence)