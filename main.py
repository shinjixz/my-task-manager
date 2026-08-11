# main.py
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
import task_data
import task_logic

def display_menu():
    print("\n--- Task Manager Menu ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")
    print("-------------------------")

def main():
    tasks = task_data.load_tasks()
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()
        if choice == '1':
            desc = input("Enter task description: ").strip()
            if desc: tasks = task_logic.add_task(tasks, desc)
        elif choice == '2':
            task_logic.list_tasks(tasks)
        elif choice == '3':
            try:
                t_id = int(input("Enter ID of task to complete: ").strip())
                tasks = task_logic.complete_task(tasks, t_id)
            except ValueError:
                print("Invalid input. Enter a number.")
        elif choice == '4':
            try:
                t_id = int(input("Enter ID of task to delete: ").strip())
                tasks = task_logic.delete_task(tasks, t_id)
            except ValueError:
                print("Invalid input. Enter a number.")
        elif choice == '5':
            print("Saving tasks and exiting. Goodbye!")
            task_data.save_tasks(tasks)
            break

if __name__ == "__main__":
    main()