# Console-Based Python Todo Application

A simple, clean, beginner-friendly console-based todo application implemented in Python.

## Features

- Add, edit, and delete tasks
- Mark tasks as complete/incomplete
- Set task priorities (low, medium, high)
- Set due dates for tasks
- Filter tasks by completion status, priority, or tags
- Sort tasks by creation date, due date, or priority
- Create recurring tasks (daily, weekly, monthly, yearly)
- View task details with due dates and tags

## Requirements

- Python 3.8 or higher
- No external dependencies (uses standard library only)

## Installation

No installation required. Simply run the application with Python.

## Usage

1. Navigate to the project directory
2. Run the application: `python todo_app/main.py`
3. The application will start in interactive mode with a menu-driven interface

## Development Setup

- Clone the repository
- The application runs with standard Python installation (no setup required)
- Tests can be run with: `python -m unittest discover tests/`

## Architecture Overview

- `main.py`: Entry point with main menu loop
- `models/task.py`: Task data model
- `services/task_service.py`: Business logic for task operations
- `cli/menu.py`: Console interface and menu system
- `cli/input_handler.py`: Input validation and parsing
- `utils/validators.py`: Validation utilities

## License

[License information would go here]