"""
Input handler for the Console-Based Python Todo Application.

This module contains input validation and command parsing functionality.
"""
from todo_app.utils.validators import (
    validate_task_content,
    validate_priority,
    validate_date,
    validate_task_id,
    validate_menu_choice,
    validate_tag,
    validate_recurrence_pattern
)
from todo_app.services.task_service import TaskService


class InputHandler:
    """
    Handles input validation and command parsing for the Todo application.
    """
    def __init__(self):
        """
        Initialize the input handler.
        """
        pass

    def validate_menu_choice(self, choice: str, min_choice: int = 1, max_choice: int = 9) -> int:
        """
        Validate menu choice input.

        Args:
            choice (str): The user's menu choice
            min_choice (int): Minimum valid choice (default 1)
            max_choice (int): Maximum valid choice (default 9)

        Returns:
            int: The validated choice number, or None if invalid
        """
        result = validate_menu_choice(choice, min_choice, max_choice)
        if result is False:
            return None
        return result

    def validate_task_content(self, content: str) -> bool:
        """
        Validate task content input.

        Args:
            content (str): The task content to validate

        Returns:
            bool: True if content is valid, False otherwise
        """
        return validate_task_content(content)

    def validate_priority(self, priority: str) -> bool:
        """
        Validate task priority input.

        Args:
            priority (str): The priority to validate

        Returns:
            bool: True if priority is valid, False otherwise
        """
        return validate_priority(priority)

    def validate_date(self, date_str: str) -> bool:
        """
        Validate date string input.

        Args:
            date_str (str): The date string to validate

        Returns:
            bool: True if date is valid, False otherwise
        """
        result = validate_date(date_str)
        return result is not False

    def validate_task_id(self, task_id: str, max_id: int = None) -> int:
        """
        Validate task ID input.

        Args:
            task_id (str): The task ID to validate
            max_id (int, optional): Maximum allowed ID value

        Returns:
            int: The validated task ID, or None if invalid
        """
        result = validate_task_id(task_id, max_id)
        if result is False:
            return None
        return result

    def validate_tag(self, tag: str) -> bool:
        """
        Validate tag input.

        Args:
            tag (str): The tag to validate

        Returns:
            bool: True if tag is valid, False otherwise
        """
        return validate_tag(tag)

    def validate_recurrence_pattern(self, pattern: str) -> bool:
        """
        Validate recurrence pattern input.

        Args:
            pattern (str): The recurrence pattern to validate

        Returns:
            bool: True if pattern is valid, False otherwise
        """
        return validate_recurrence_pattern(pattern)