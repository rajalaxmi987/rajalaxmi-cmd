# Initialize an empty list to store tasks. Each task is a dictionary.
tasks = []

def add_task(task_name):
    """Adds a new task to the list."""
    task = {"name": task_name, "completed": False}
    tasks.append(task)
    print(f"Task '{task_name}' added.")

def view_tasks():
    """Displays all current tasks with their status."""
    if not tasks:
        print("There are no tasks in the list.")
    else:
        print("\nYour To-Do List:")
        for index, task in enumerate(tasks):
            status = "✅" if task["completed"] else "❌"
            print(f"{index + 1}. [{status}] {task['name']}")
        print("-" * 20)

def mark_completed(task_index):
    """Marks a specific task as completed by its index."""
    try:
        # Adjust for 0-based indexing in the list
        tasks[task_index - 1]["completed"] = True
        print(f"Task {task_index} marked as completed.")
    except IndexError:
        print("Invalid task number.")

def delete_task(task_index):
    """Deletes a task by its index."""
    try:
        # Adjust for 0-based indexing
        removed_task = tasks.pop(task_index - 1)
        print(f"Task '{removed_task['name']}' deleted.")
    except IndexError:
        print("Invalid task number.")

def main():
    """Main application loop."""
    print("Welcome to the To-Do List Application!")

    while True:
        print("\nChoose an option:")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Mark a task as completed")
        print("4. Delete a task")
        print("5. Quit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            view_tasks()
        elif choice == '2':
            task_name = input("Enter the new task: ")
            if task_name:
                add_task(task_name)
            else:
                print("Task name cannot be empty.")
        elif choice == '3':
            view_tasks()
            try:
                task_index = int(input("Enter the task number to mark as completed: "))
                mark_completed(task_index)
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == '4':
            view_tasks()
            try:
                task_index = int(input("Enter the task number to delete: "))
                delete_task(task_index)
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
