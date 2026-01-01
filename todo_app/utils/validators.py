"""
Validation utilities for the Console-Based Python Todo Application.

This module contains input validation functions.
"""
import datetime
import re
from typing import Union


def validate_task_content(content: str) -> bool:
    """
    Validate task content.

    Args:
        content (str): The task content to validate

    Returns:
        bool: True if content is valid, False otherwise
    """
    if not content or not content.strip():
        return False
    if len(content) > 10000:  # Maximum 10,000 characters
        return False
    return True


def validate_priority(priority: str) -> bool:
    """
    Validate task priority.

    Args:
        priority (str): The priority to validate

    Returns:
        bool: True if priority is valid, False otherwise
    """
    return priority.lower() in ["low", "medium", "high"]


def validate_date(date_str: str) -> Union[datetime.datetime, bool]:
    """
    Validate date string in YYYY-MM-DD format.

    Args:
        date_str (str): The date string to validate

    Returns:
        datetime.datetime: Parsed datetime object if valid
        bool: False if invalid
    """
    try:
        # Parse date in YYYY-MM-DD format
        parsed_date = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        # Ensure date is not in the past (optional - can be removed if past dates are allowed)
        if parsed_date.date() < datetime.date.today():
            return False
        return parsed_date
    except ValueError:
        return False


def validate_task_id(task_id: str, max_id: int = None) -> Union[int, bool]:
    """
    Validate task ID.

    Args:
        task_id (str): The task ID string to validate
        max_id (int, optional): Maximum allowed ID value

    Returns:
        int: Validated task ID if valid
        bool: False if invalid
    """
    try:
        id_num = int(task_id)
        if id_num <= 0:
            return False
        if max_id and id_num > max_id:
            return False
        return id_num
    except ValueError:
        return False


def validate_menu_choice(choice: str, min_choice: int = 1, max_choice: int = 9) -> Union[int, bool]:
    """
    Validate menu choice.

    Args:
        choice (str): The menu choice string to validate
        min_choice (int): Minimum allowed choice value
        max_choice (int): Maximum allowed choice value

    Returns:
        int: Validated menu choice if valid
        bool: False if invalid
    """
    try:
        choice_num = int(choice)
        if min_choice <= choice_num <= max_choice:
            return choice_num
        return False
    except ValueError:
        # Check if it's one of the valid text commands
        valid_commands = {
            'add': 1, 'list': 2, 'complete': 3, 'edit': 4, 'delete': 5,
            'filter': 6, 'sort': 7, 'recurring': 8, 'exit': 9, 'quit': 9
        }
        choice_lower = choice.lower()
        if choice_lower in valid_commands:
            cmd_value = valid_commands[choice_lower]
            if min_choice <= cmd_value <= max_choice:
                return cmd_value
        return False


def validate_tag(tag: str) -> bool:
    """
    Validate tag string.

    Args:
        tag (str): The tag to validate

    Returns:
        bool: True if tag is valid, False otherwise
    """
    if not tag or not tag.strip():
        return False
    if len(tag.strip()) > 50:  # Maximum 50 characters per tag
        return False
    # Check for valid characters (alphanumeric, spaces, hyphens, underscores)
    if not re.match(r'^[a-zA-Z0-9 _-]+$', tag.strip()):
        return False
    return True


def validate_recurrence_pattern(pattern: str) -> bool:
    """
    Validate recurrence pattern.

    Args:
        pattern (str): The recurrence pattern to validate

    Returns:
        bool: True if pattern is valid, False otherwise
    """
    return pattern.lower() in ["daily", "weekly", "monthly", "yearly"]