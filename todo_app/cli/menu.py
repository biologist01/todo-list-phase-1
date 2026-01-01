"""
Menu system for the Console-Based Python Todo Application.

This module contains the console interface and menu system.
"""
from todo_app.services.task_service import TaskService
from todo_app.cli.input_handler import InputHandler
from typing import List
import datetime


class Menu:
    """
    Handles the console menu interface and user interaction.
    """
    def __init__(self, task_service: TaskService):
        """
        Initialize the menu system.

        Args:
            task_service (TaskService): The task service to use for operations
        """
        self.task_service = task_service
        self.input_handler = InputHandler()

    def display_main_menu(self):
        """
        Display the main menu options to the user and handle the menu loop.
        """
        print("\n" + "="*50)
        print("         Console-Based Python Todo Application")
        print("="*50)

        while True:
            print("\nPlease select an option:")
            print("1. Add Task")
            print("2. List Tasks")
            print("3. Mark Task Complete/Incomplete")
            print("4. Edit Task")
            print("5. Delete Task")
            print("6. Filter Tasks")
            print("7. Sort Tasks")
            print("8. Manage Recurring Tasks")
            print("9. Exit")
            print()

            choice = input("Enter your choice (1-9): ").strip()

            # Validate the menu choice
            validated_choice = self.input_handler.validate_menu_choice(choice)
            if not validated_choice:
                print("❌ Invalid choice. Please enter a number between 1 and 9, or a valid command.")
                continue

            # Handle the user's choice
            if validated_choice == 1:
                self.handle_add_task()
            elif validated_choice == 2:
                self.handle_list_tasks()
            elif validated_choice == 3:
                self.handle_mark_task()
            elif validated_choice == 4:
                self.handle_edit_task()
            elif validated_choice == 5:
                self.handle_delete_task()
            elif validated_choice == 6:
                self.handle_filter_tasks()
            elif validated_choice == 7:
                self.handle_sort_tasks()
            elif validated_choice == 8:
                self.handle_recurring_tasks()
            elif validated_choice == 9:
                print("👋 Goodbye! Thanks for using the Todo Application.")
                break

    def handle_add_task(self):
        """
        Handle the add task workflow.
        """
        print("\n--- Add New Task ---")

        # Get task content
        content = input("Enter task description: ").strip()
        if not content:
            print("❌ Task content cannot be empty.")
            return

        # Validate content length
        if len(content) > 10000:
            print("❌ Task content is too long (maximum 10,000 characters).")
            return

        # Get priority
        print("Select priority (1: Low, 2: Medium, 3: High):")
        priority_choice = input("Enter choice (1-3, default is 2): ").strip()
        priority_map = {"1": "low", "2": "medium", "3": "high"}
        priority = priority_map.get(priority_choice, "medium")

        # Get due date (optional)
        due_date_input = input("Enter due date (YYYY-MM-DD, optional): ").strip()
        due_date = None
        if due_date_input:
            try:
                due_date = datetime.datetime.strptime(due_date_input, "%Y-%m-%d")
                if due_date < datetime.datetime.now():
                    print("❌ Due date cannot be in the past.")
                    return
            except ValueError:
                print("❌ Invalid date format. Please use YYYY-MM-DD.")
                return

        try:
            task = self.task_service.add_task(content, priority, due_date)
            print(f"✅ Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"❌ Error adding task: {e}")

    def handle_list_tasks(self):
        """
        Handle the list tasks workflow.
        """
        print("\n--- All Tasks ---")

        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("📝 No tasks available. Add some tasks to get started!")
            return

        # Display tasks in a formatted way
        for task in tasks:
            # Determine status indicator
            status_indicator = "[X]" if task.completed else "[ ]"

            # Format priority indicator
            priority_indicator = ""
            if task.priority == "high":
                priority_indicator = " (!) "
            elif task.priority == "medium":
                priority_indicator = " (.) "
            else:  # low
                priority_indicator = " (o) "

            # Format due date if present
            due_date_str = ""
            if task.due_date:
                due_date_str = f" | Due: {task.due_date.strftime('%Y-%m-%d')}"
                if task.is_overdue():
                    due_date_str += " (OVERDUE)"
                elif task.is_due_soon():
                    due_date_str += " (DUE SOON)"

            # Format tags if present
            tags_str = ""
            if task.tags:
                tags_str = f" | Tags: {', '.join(task.tags)}"

            print(f"{status_indicator}{priority_indicator}{task.id}. {task.content}{due_date_str}{tags_str}")

    def handle_mark_task(self):
        """
        Handle the mark task workflow.
        """
        print("\n--- Mark Task Complete/Incomplete ---")

        tasks = self.task_service.get_all_tasks()
        if not tasks:
            print("📝 No tasks available to mark.")
            return

        print("Current tasks:")
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"  {status} {task.id}. {task.content}")

        task_id_input = input("Enter task ID to mark (or 'b' to go back): ").strip()
        if task_id_input.lower() == 'b':
            return

        try:
            task_id = int(task_id_input)
        except ValueError:
            print("❌ Invalid task ID. Please enter a number.")
            return

        try:
            task = self.task_service.get_task(task_id)
            if task.completed:
                # Mark as incomplete
                self.task_service.mark_task_incomplete(task_id)
                print(f"✅ Task '{task.content}' marked as incomplete.")
            else:
                # Mark as complete
                self.task_service.mark_task_complete(task_id)
                print(f"✅ Task '{task.content}' marked as complete.")
        except ValueError as e:
            print(f"❌ {e}")

    def handle_edit_task(self):
        """
        Handle the edit task workflow.
        """
        print("\n--- Edit Task ---")

        tasks = self.task_service.get_all_tasks()
        if not tasks:
            print("📝 No tasks available to edit.")
            return

        print("Current tasks:")
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"  {status} {task.id}. {task.content}")

        task_id_input = input("Enter task ID to edit (or 'b' to go back): ").strip()
        if task_id_input.lower() == 'b':
            return

        try:
            task_id = int(task_id_input)
        except ValueError:
            print("❌ Invalid task ID. Please enter a number.")
            return

        try:
            task = self.task_service.get_task(task_id)
            print(f"Editing task: {task.content}")

            # Get new content (or keep current if empty)
            new_content = input(f"New content (current: '{task.content}', press Enter to keep): ").strip()
            if new_content and new_content != task.content:
                if len(new_content) > 10000:
                    print("❌ Task content is too long (maximum 10,000 characters).")
                    return
                task.update_content(new_content)

            # Get new priority (or keep current if empty)
            print(f"Current priority: {task.priority}")
            priority_choice = input("New priority (1: Low, 2: Medium, 3: High, press Enter to keep): ").strip()
            priority_map = {"1": "low", "2": "medium", "3": "high"}
            if priority_choice in priority_map:
                new_priority = priority_map[priority_choice]
                task.update_priority(new_priority)

            # Get new due date (or keep current if empty)
            print(f"Current due date: {task.due_date.strftime('%Y-%m-%d') if task.due_date else 'None'}")
            new_due_date_input = input("New due date (YYYY-MM-DD, press Enter to keep, 'clear' to remove): ").strip()
            if new_due_date_input.lower() == 'clear':
                task.update_due_date(None)
            elif new_due_date_input:
                try:
                    new_due_date = datetime.datetime.strptime(new_due_date_input, "%Y-%m-%d")
                    if new_due_date < datetime.datetime.now():
                        print("❌ Due date cannot be in the past.")
                        return
                    task.update_due_date(new_due_date)
                except ValueError:
                    print("❌ Invalid date format. Please use YYYY-MM-DD.")
                    return

            print(f"✅ Task '{task.content}' updated successfully.")
        except ValueError as e:
            print(f"❌ {e}")

    def handle_delete_task(self):
        """
        Handle the delete task workflow.
        """
        print("\n--- Delete Task ---")

        tasks = self.task_service.get_all_tasks()
        if not tasks:
            print("📝 No tasks available to delete.")
            return

        print("Current tasks:")
        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"  {status} {task.id}. {task.content}")

        task_id_input = input("Enter task ID to delete (or 'b' to go back): ").strip()
        if task_id_input.lower() == 'b':
            return

        try:
            task_id = int(task_id_input)
        except ValueError:
            print("❌ Invalid task ID. Please enter a number.")
            return

        confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ").strip().lower()
        if confirm != 'y':
            print("❌ Deletion cancelled.")
            return

        try:
            success = self.task_service.delete_task(task_id)
            if success:
                print("✅ Task deleted successfully.")
            else:
                print("❌ Task not found.")
        except Exception as e:
            print(f"❌ Error deleting task: {e}")

    def handle_filter_tasks(self):
        """
        Handle the filter tasks workflow.
        """
        print("\n--- Filter Tasks ---")
        print("Filter options:")
        print("1. By Status (Completed/Incomplete)")
        print("2. By Priority")
        print("3. By Due Date")
        print("4. By Tags")
        print("5. Overdue Tasks")
        print("6. Due Soon Tasks")

        choice = input("Select filter option (1-6): ").strip()

        filters = {}

        if choice == "1":
            status_choice = input("Show (1) Completed tasks or (2) Incomplete tasks? (1/2): ").strip()
            if status_choice == "1":
                filters['status'] = 'completed'
            elif status_choice == "2":
                filters['status'] = 'incomplete'
            else:
                print("❌ Invalid choice.")
                return
        elif choice == "2":
            priority_choice = input("Enter priority (low/medium/high): ").strip().lower()
            if priority_choice in ["low", "medium", "high"]:
                filters['priority'] = priority_choice
            else:
                print("❌ Invalid priority. Use low, medium, or high.")
                return
        elif choice == "3":
            due_date_input = input("Enter due date (YYYY-MM-DD): ").strip()
            try:
                due_date = datetime.datetime.strptime(due_date_input, "%Y-%m-%d")
                filters['due_date'] = due_date
            except ValueError:
                print("❌ Invalid date format. Please use YYYY-MM-DD.")
                return
        elif choice == "4":
            tag_input = input("Enter tags (comma-separated): ").strip()
            if tag_input:
                tags = [tag.strip() for tag in tag_input.split(',')]
                filters['tags'] = tags
            else:
                print("❌ No tags provided.")
                return
        elif choice == "5":
            filters['overdue'] = True
        elif choice == "6":
            filters['due_soon'] = True
        else:
            print("❌ Invalid choice.")
            return

        filtered_tasks = self.task_service.filter_tasks(**filters)

        if not filtered_tasks:
            print("📝 No tasks match the selected filter.")
            return

        print(f"\n--- Filtered Tasks ({len(filtered_tasks)} found) ---")
        for task in filtered_tasks:
            status_indicator = "[X]" if task.completed else "[ ]"
            priority_indicator = ""
            if task.priority == "high":
                priority_indicator = " (!) "
            elif task.priority == "medium":
                priority_indicator = " (.) "
            else:  # low
                priority_indicator = " (o) "

            due_date_str = ""
            if task.due_date:
                due_date_str = f" | Due: {task.due_date.strftime('%Y-%m-%d')}"
                if task.is_overdue():
                    due_date_str += " (OVERDUE)"
                elif task.is_due_soon():
                    due_date_str += " (DUE SOON)"

            tags_str = ""
            if task.tags:
                tags_str = f" | Tags: {', '.join(task.tags)}"

            print(f"{status_indicator}{priority_indicator}{task.id}. {task.content}{due_date_str}{tags_str}")

    def handle_sort_tasks(self):
        """
        Handle the sort tasks workflow.
        """
        print("\n--- Sort Tasks ---")
        print("Sort options:")
        print("1. By Creation Date")
        print("2. By Priority")
        print("3. By Due Date")
        print("4. By Status")
        print("5. By ID")

        choice = input("Select sort option (1-5): ").strip()

        sort_options = {
            "1": "created_at",
            "2": "priority",
            "3": "due_date",
            "4": "status",
            "5": "id"
        }

        sort_by = sort_options.get(choice)
        if not sort_by:
            print("❌ Invalid choice.")
            return

        reverse_choice = input("Sort in descending order? (y/N): ").strip().lower()
        reverse = reverse_choice == 'y'

        sorted_tasks = self.task_service.sort_tasks(sort_by, reverse)

        print(f"\n--- Sorted Tasks ({len(sorted_tasks)} total) ---")
        for task in sorted_tasks:
            status_indicator = "[X]" if task.completed else "[ ]"
            priority_indicator = ""
            if task.priority == "high":
                priority_indicator = " (!) "
            elif task.priority == "medium":
                priority_indicator = " (.) "
            else:  # low
                priority_indicator = " (o) "

            due_date_str = ""
            if task.due_date:
                due_date_str = f" | Due: {task.due_date.strftime('%Y-%m-%d')}"
                if task.is_overdue():
                    due_date_str += " (OVERDUE)"
                elif task.is_due_soon():
                    due_date_str += " (DUE SOON)"

            tags_str = ""
            if task.tags:
                tags_str = f" | Tags: {', '.join(task.tags)}"

            print(f"{status_indicator}{priority_indicator}{task.id}. {task.content}{due_date_str}{tags_str}")

    def handle_recurring_tasks(self):
        """
        Handle the recurring tasks workflow.
        """
        print("\n--- Manage Recurring Tasks ---")
        print("This feature allows you to set up recurring tasks.")
        print("Note: Recurring task functionality will be applied when tasks are marked complete.")

        tasks = self.task_service.get_all_tasks()
        if not tasks:
            print("📝 No tasks available.")
            return

        print("Current tasks:")
        for task in tasks:
            status = "✓" if task.completed else "○"
            recurring_status = "🔄" if task.is_recurring else " "
            print(f"  {status}{recurring_status} {task.id}. {task.content}")

        task_id_input = input("Enter task ID to configure as recurring (or 'b' to go back): ").strip()
        if task_id_input.lower() == 'b':
            return

        try:
            task_id = int(task_id_input)
        except ValueError:
            print("❌ Invalid task ID. Please enter a number.")
            return

        try:
            task = self.task_service.get_task(task_id)

            # Get recurrence pattern
            print("\nRecurrence patterns:")
            print("1. Daily")
            print("2. Weekly")
            print("3. Monthly")
            print("4. Yearly")

            pattern_choice = input("Select recurrence pattern (1-4): ").strip()
            pattern_map = {
                "1": "daily",
                "2": "weekly",
                "3": "monthly",
                "4": "yearly"
            }

            if pattern_choice not in pattern_map:
                print("❌ Invalid choice.")
                return

            task.is_recurring = True
            task.recurrence_pattern = pattern_map[pattern_choice]

            # Get recurrence end date (optional)
            end_date_input = input("Enter end date for recurrence (YYYY-MM-DD, optional): ").strip()
            if end_date_input:
                try:
                    end_date = datetime.datetime.strptime(end_date_input, "%Y-%m-%d")
                    task.recurrence_end = end_date
                except ValueError:
                    print("❌ Invalid date format. Please use YYYY-MM-DD.")
                    return

            print(f"✅ Task '{task.content}' configured as recurring ({task.recurrence_pattern}).")

        except ValueError as e:
            print(f"❌ {e}")