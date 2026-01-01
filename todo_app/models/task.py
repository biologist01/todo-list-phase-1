"""
Task model for the Console-Based Python Todo Application.

This module contains the Task class with properties and methods for task management.
"""
import datetime
from typing import List, Optional


class Task:
    """
    Represents a single todo task with properties and methods for management.
    """

    def __init__(self, content: str, priority: str = "medium", due_date: Optional[datetime.datetime] = None):
        """
        Initialize a new task.

        Args:
            content (str): The task description
            priority (str): Priority level ("low", "medium", "high")
            due_date (datetime, optional): Due date for the task

        Raises:
            ValueError: If content is empty or priority is invalid
        """
        if not content or not content.strip():
            raise ValueError("Task content cannot be empty")

        if priority not in ["low", "medium", "high"]:
            raise ValueError(f"Priority must be one of: 'low', 'medium', 'high', got: {priority}")

        self.id: int = 0  # Will be assigned by TaskService
        self.content: str = content.strip()
        self.completed: bool = False
        self.created_at: datetime.datetime = datetime.datetime.now()
        self.priority: str = priority
        self.due_date: Optional[datetime.datetime] = due_date
        self.tags: List[str] = []
        self.completed_at: Optional[datetime.datetime] = None
        self.is_recurring: bool = False
        self.recurrence_pattern: Optional[str] = None  # daily, weekly, monthly, yearly
        self.recurrence_end: Optional[datetime.datetime] = None

    def mark_complete(self):
        """
        Mark the task as completed and set completed_at timestamp.
        """
        self.completed = True
        self.completed_at = datetime.datetime.now()

    def mark_incomplete(self):
        """
        Mark the task as incomplete and clear completed_at timestamp.
        """
        self.completed = False
        self.completed_at = None

    def add_tag(self, tag: str):
        """
        Add a tag to the task.

        Args:
            tag (str): The tag to add

        Raises:
            ValueError: If tag is empty
        """
        if not tag or not tag.strip():
            raise ValueError("Tag cannot be empty")

        tag = tag.strip().lower()
        if tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag: str):
        """
        Remove a tag from the task.

        Args:
            tag (str): The tag to remove
        """
        tag = tag.strip().lower()
        if tag in self.tags:
            self.tags.remove(tag)

    def update_content(self, new_content: str):
        """
        Update the task content.

        Args:
            new_content (str): The new content for the task

        Raises:
            ValueError: If new_content is empty
        """
        if not new_content or not new_content.strip():
            raise ValueError("Task content cannot be empty")

        self.content = new_content.strip()

    def update_priority(self, new_priority: str):
        """
        Update the task priority.

        Args:
            new_priority (str): New priority level ("low", "medium", "high")

        Raises:
            ValueError: If priority is invalid
        """
        if new_priority not in ["low", "medium", "high"]:
            raise ValueError(f"Priority must be one of: 'low', 'medium', 'high', got: {new_priority}")

        self.priority = new_priority

    def update_due_date(self, new_due_date: Optional[datetime.datetime]):
        """
        Update the task due date.

        Args:
            new_due_date (datetime): The new due date

        Raises:
            ValueError: If due date is in the past
        """
        if new_due_date and new_due_date < datetime.datetime.now():
            raise ValueError("Due date cannot be in the past")

        self.due_date = new_due_date

    def is_overdue(self) -> bool:
        """
        Check if the task is past its due date.

        Returns:
            bool: True if task is overdue and not completed, False otherwise
        """
        if self.completed or not self.due_date:
            return False

        return datetime.datetime.now() > self.due_date

    def is_due_soon(self, hours: int = 24) -> bool:
        """
        Check if the task is due soon.

        Args:
            hours (int): Number of hours to consider as "due soon"

        Returns:
            bool: True if task is due within the specified hours and not completed, False otherwise
        """
        if self.completed or not self.due_date:
            return False

        time_diff = self.due_date - datetime.datetime.now()
        return 0 < time_diff.total_seconds() <= hours * 3600

    def generate_next_occurrence(self) -> Optional['Task']:
        """
        Generate the next occurrence for recurring tasks.

        Returns:
            Task: A new Task instance with updated due date based on recurrence pattern,
                  or None if not a recurring task or recurrence has ended
        """
        if not self.is_recurring:
            return None

        if self.recurrence_end and datetime.datetime.now() > self.recurrence_end:
            return None

        # Create a new task with the same properties
        next_task = Task(self.content, self.priority, self.due_date)
        next_task.tags = self.tags.copy()
        next_task.is_recurring = self.is_recurring
        next_task.recurrence_pattern = self.recurrence_pattern
        next_task.recurrence_end = self.recurrence_end

        # Update the due date based on the recurrence pattern
        if self.due_date:
            if self.recurrence_pattern == "daily":
                next_task.due_date = self.due_date + datetime.timedelta(days=1)
            elif self.recurrence_pattern == "weekly":
                next_task.due_date = self.due_date + datetime.timedelta(weeks=1)
            elif self.recurrence_pattern == "monthly":
                # Add one month (approximately)
                next_month = self.due_date.month + 1
                next_year = self.due_date.year
                if next_month > 12:
                    next_month = 1
                    next_year += 1
                # Handle day overflow (e.g., Jan 31 -> Feb 31 doesn't exist)
                import calendar
                max_day = calendar.monthrange(next_year, next_month)[1]
                next_day = min(self.due_date.day, max_day)
                next_task.due_date = self.due_date.replace(year=next_year, month=next_month, day=next_day)
            elif self.recurrence_pattern == "yearly":
                next_task.due_date = self.due_date.replace(year=self.due_date.year + 1)

        return next_task