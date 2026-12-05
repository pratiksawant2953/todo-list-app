tasks = []

def show_menu():
    print("\n--- TO-DO LIST ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Mark task as done")
    print("5. Exit")

def add_task():
    task = input("Enter task: ")
    tasks.append({"task": task, "done": False})
    print("Task added!")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks yet!")
        return
    num = 1
    for t in tasks:
        if t["done"]:
            status = "Done"
        else:
            status = "Not done"
        print(num, ".", t["task"], "-", status)
        num = num + 1

def delete_task():
    if len(tasks) == 0:
        print("No tasks yet!")
        return
    view_tasks()
    num = int(input("Enter task number to delete: "))
    tasks.pop(num - 1)
    print("Task deleted!")

def mark_done():
    if len(tasks) == 0:
        print("No tasks yet!")
        return
    view_tasks()
    num = int(input("Enter task number to mark done: "))
    tasks[num - 1]["done"] = True
    print("Task marked as done!")

while True:
    show_menu()
    choice = input("Choose an option (1-5): ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        mark_done()
    elif choice == "5":
        print("Bye!")
        break
    else:
        print("Invalid choice, try again!")