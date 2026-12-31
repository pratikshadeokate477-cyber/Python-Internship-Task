import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []



def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)



def add_task():
    task_name = input("Enter your task: ")

    if task_name.strip() == "":
        print("Task cannot be empty!")
        return

    task = {
        "task": task_name,
        "completed": False
    }

    tasks.append(task)
    save_tasks()

    print("Task added successfully!")



def view_tasks():
    if not tasks:
        print("\nYour To-Do List is empty!")
        return

    print("\n========== YOUR TO-DO LIST ==========")

    for index, task in enumerate(tasks, start=1):

        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"{index}. {task['task']} - {status}")

    print("=====================================")



def update_task():
    view_tasks()

    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to update: "))

        if 1 <= task_number <= len(tasks):
            new_task = input("Enter updated task: ")

            if new_task.strip() == "":
                print("Task cannot be empty!")
                return

            tasks[task_number - 1]["task"] = new_task

            save_tasks()
            print("Task updated successfully!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")



def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to delete: "))

        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)

            save_tasks()

            print(f"'{removed_task['task']}' deleted successfully!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


def complete_task():
    view_tasks()

    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to complete: "))

        if 1 <= task_number <= len(tasks):

            tasks[task_number - 1]["completed"] = True

            save_tasks()

            print("Task marked as completed!")

        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


tasks = load_tasks()

while True:

    print("\n========== TO-DO LIST APPLICATION ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")
    print("============================================")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        complete_task()

    elif choice == "6":
        print("Thank you for using To-Do List Application!")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")