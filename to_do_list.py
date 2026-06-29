

tasks = []

while True:
    print("\n========== TO-DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    # Add Task
    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added successfully!")

    # View Tasks
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            i = 0
            while i < len(tasks):
                print(i + 1, ".", tasks[i])
                i += 1

    # Update Task
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks available to update.")
        else:
            print("\nCurrent Tasks:")
            i = 0
            while i < len(tasks):
                print(i + 1, ".", tasks[i])
                i += 1

            index = int(input("Enter task number to update: "))

            if index >= 1 and index <= len(tasks):
                new_task = input("Enter new task: ")
                tasks[index - 1] = new_task
                print("Task updated successfully!")
            else:
                print("Invalid task number.")

    # Delete Task
    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks available to delete.")
        else:
            print("\nCurrent Tasks:")
            i = 0
            while i < len(tasks):
                print(i + 1, ".", tasks[i])
                i += 1

            index = int(input("Enter task number to delete: "))

            if index >= 1 and index <= len(tasks):
                deleted_task = tasks.pop(index - 1)
                print("Deleted Task:", deleted_task)
            else:
                print("Invalid task number.")

    # Exit
    elif choice == "5":
        print("Thank you for using the To-Do List!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 5.")