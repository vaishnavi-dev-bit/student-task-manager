
import json

# Load tasks from JSON file
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


# Save tasks to JSON file
def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)


tasks = load_tasks()


# Add a new task
def add_task():
    task_name = input("Enter task name: ").strip()

    if not task_name:
        print("Task name cannot be empty!")
        return

    for task in tasks:
        if task["name"].lower() == task_name.lower():
            print("Task already exists!")
            return

    task = {
        "name": task_name,
        "completed": False
    }

    tasks.append(task)
    save_tasks()

    print("Task added successfully!")


# View all tasks
def view_tasks():
    if not tasks:
        print("No tasks available!")
        return

    print("\n----- YOUR TASKS -----")

    for i, task in enumerate(tasks, start=1):
        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"{i}. {task['name']} - {status}")


# Complete a task
def complete_task():
    if not tasks:
        print("No tasks available!")
        return

    view_tasks()

    try:
        task_number = int(input("Enter task number: "))

        if 1 <= task_number <= len(tasks):
            if tasks[task_number - 1]["completed"]:
                print("Task already completed!")
                return

            tasks[task_number - 1]["completed"] = True
            save_tasks()

            print("Task completed successfully!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Delete a task
def delete_task():
    if not tasks:
        print("No tasks available!")
        return

    view_tasks()

    try:
        task_number = int(input("Enter task number: "))

        if 1 <= task_number <= len(tasks):
            confirm = input(
                "Confirm deletion (y/n): "
            ).strip().lower()

            if confirm == "y":
                tasks.pop(task_number - 1)
                save_tasks()
                print("Task deleted successfully!")
            else:
                print("Deletion cancelled!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# Display task summary
def task_summary():
    total = len(tasks)
    completed = 0

    for task in tasks:
        if task["completed"]:
            completed += 1

    pending = total - completed

    print("\n----- TASK SUMMARY -----")
    print(f"Total tasks: {total}")
    print(f"Completed tasks: {completed}")
    print(f"Pending tasks: {pending}")


# Main menu
def main():
    while True:
        print("\n===== STUDENT TASK MANAGER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Task Summary")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            task_summary()

        elif choice == "6":
            print("Thank you for using Student Task Manager!")
            break

        else:
            print("Invalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()
