import json


# Load tasks from JSON file
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except:
        return []


# Save tasks to JSON file
def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)


# Load existing tasks
tasks = load_tasks()


while True:

    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add Task
    if choice == "1":

        title = input("Enter Task Title: ")
        description = input("Enter Description: ")
        category = input("Enter Category: ")

        task = {
            "title": title,
            "description": description,
            "category": category,
            "completed": False
        }

        tasks.append(task)

        save_tasks()

        print("✅ Task Added Successfully!")

    # View Tasks
    elif choice == "2":

        if len(tasks) == 0:
            print("No Tasks Available")

        else:

            print("\n===== TASK LIST =====")

            for i, task in enumerate(tasks, start=1):

                status = "Completed" if task["completed"] else "Pending"

                print(f"\nTask {i}")
                print(f"Title       : {task['title']}")
                print(f"Description : {task['description']}")
                print(f"Category    : {task['category']}")
                print(f"Status      : {status}")

    # Mark Completed
    elif choice == "3":

        if len(tasks) == 0:
            print("No Tasks Available")

        else:

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task['title']}")

            task_no = int(input("Enter task number to mark completed: "))

            if 1 <= task_no <= len(tasks):

                tasks[task_no - 1]["completed"] = True

                save_tasks()

                print("✅ Task Marked Completed!")

            else:
                print("Invalid Task Number")

    # Delete Task
    elif choice == "4":

        if len(tasks) == 0:
            print("No Tasks Available")

        else:

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task['title']}")

            task_no = int(input("Enter task number to delete: "))

            if 1 <= task_no <= len(tasks):

                deleted = tasks.pop(task_no - 1)

                save_tasks()

                print(f"✅ '{deleted['title']}' Deleted Successfully!")

            else:
                print("Invalid Task Number")

    # Exit
    elif choice == "5":

        save_tasks()

        print("Thank You!")

        break

    else:
        print("Invalid Choice")