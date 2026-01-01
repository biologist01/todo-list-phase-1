"""
Main entry point for the Console-Based Python Todo Application.

This module contains the main menu loop and application initialization.
"""
from todo_app.services.task_service import TaskService
from todo_app.cli.menu import Menu


def main():
    """
    Main function to run the Todo application.
    """
    print("Welcome to the Console-Based Python Todo Application!")
    print("Loading application...")

    # Initialize the task service and menu system
    task_service = TaskService()
    menu = Menu(task_service)

    # Display the main menu and handle user interaction
    menu.display_main_menu()

    print("Thank you for using the Todo Application. Goodbye!")


if __name__ == "__main__":
    main()