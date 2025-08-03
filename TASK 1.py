# Simple To-Do List Manager

todo_list = []

def show_menu():
    print("\n===== To-Do List Menu =====")
    print("1. View To-Do List")
    print("2. Add Task")
    print("3. Mark Task as Done")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")

def view_tasks():
    if not todo_list:
        print("\nYour to-do list is empty.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(todo_list, start=1):
            status = "✓" if task['done'] else "✗"
            print(f"{i}. [{status}] {task['task']}")

def add_task():
    task = input("Enter the task: ")
    todo_list.append({'task': task, 'done': False})
    print("Task added.")

def mark_done():
    view_tasks()
    try:
        index = int(input("Enter the task number to mark as done: ")) - 1
        if 0 <= index < len(todo_list):
            todo_list[index]['done'] = True
            print("Task marked as done.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input.")

def update_task():
    view_tasks()
    try:
        index = int(input("Enter the task number to update: ")) - 1
        if 0 <= index < len(todo_list):
            new_task = input("Enter the new task description: ")
            todo_list[index]['task'] = new_task
            print("Task updated.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input.")

def delete_task():
    view_tasks()
    try:
        index = int(input("Enter the task number to delete: ")) - 1
        if 0 <= index < len(todo_list):
            removed = todo_list.pop(index)
            print(f"Deleted: {removed['task']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input.")

# Main loop
while True:
    show_menu()
    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        view_tasks()
    elif choice == '2':
        add_task()
    elif choice == '3':
        mark_done()
    elif choice == '4':
        update_task()
    elif choice == '5':
        delete_task()
    elif choice == '6':
        print("Exiting To-Do List Manager. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
