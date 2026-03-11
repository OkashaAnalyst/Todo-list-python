from colorama import Fore, Style, init
tasks = []
# download tasks from file
try:
    with open("tasks.txt", "r") as file:
        for line in file:
            tasks.append(line.strip())
except FileNotFoundError:
    pass


while True:
    print("\n--- TO DO LIST ---")
    print("1- Add Task")
    print("2- Show Tasks")
    print("3- Delete Task")
    print("4- Complete Task")
    print("5- Edit Task")
    print("6- Exit")

    choice = input(Fore.YELLOW + "Choose: " + Style.RESET_ALL)

    # Add Task
    if choice == "1":
        task = input("Enter task: ")
        tasks.append("[ ] " + task)
        print(Fore.GREEN + "Task Added Successfully!")


    # Show Tasks
    elif choice == "2":
        if len(tasks) == 0:
            print(Fore.RED + "No tasks found")
        else:
            for i, task in enumerate(tasks):
                if "[x]" in task:
                    print(Fore.GREEN + f"{i+1}- {task}")
                else:
                    print(Fore.WHITE + f"{i+1}- {task}")

    # Delete Task
    elif choice == "3":
        num = int(input("Enter task number: "))
        if 0 < num <= len(tasks):
            tasks.pop(num-1)
            print("Task Deleted")
        else:
            print("Invalid number")

    # Complete Task
    elif choice == "4":
        num = int(input("Enter task number: "))
        if 0 < num <= len(tasks):
            tasks[num-1] = tasks[num-1].replace("[ ]", "[x]")
            print("Task Completed ✔")
        else:
            print("Invalid number")

    # Edit Task
    elif choice == "5":
        num = int(input("Enter task number: "))
        if 0 < num <= len(tasks):
            new_task = input("Enter new task: ")
            tasks[num-1] = "[ ] " + new_task
            print("Task Updated")
        else:
            print("Invalid number")

    # Exit
    elif choice == "6":
        print(Fore.BLUE + "Tasks Saved. Goodbye 👋")
        break

    else:
        print(Fore.RED + "Invalid choice")