
from task_manager import (
    add_task,
    get_tasks,
    complete_task,
    delete_task
)


def display_menu():
    print("\n===== PERSONAL TASK MANAGER =====")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Mark task as completed")
    print("4. Delete a task")
    print("5. Exit")


def add_task_option():
    title = input("Enter task title: ")

    try:
        task = add_task(title)
        print(f"Task added successfully! ID: {task['id']}")

    except ValueError as error:
        print(f"Error: {error}")


def view_tasks_option():
    tasks = get_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\n===== YOUR TASKS =====")

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        print(
            f"ID: {task['id']} | "
            f"Title: {task['title']} | "
            f"Status: {status}"
        )


def complete_task_option():
    try:
        task_id = int(input("Enter task ID to complete: "))
        task = complete_task(task_id)

        print(f"Task '{task['title']}' marked as completed!")

    except ValueError as error:
        print(f"Error: {error}")


def delete_task_option():
    try:
        task_id = int(input("Enter task ID to delete: "))
        task = delete_task(task_id)

        print(f"Task '{task['title']}' deleted successfully!")

    except ValueError as error:
        print(f"Error: {error}")


def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_task_option()

        elif choice == "2":
            view_tasks_option()

        elif choice == "3":
            complete_task_option()

        elif choice == "4":
            delete_task_option()

        elif choice == "5":
            print("Thank you for using Personal Task Manager!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
