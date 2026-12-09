from task_manager import (
    initialize_storage,
    add_task,
    view_tasks,
    update_task,
    delete_task,
    search_tasks
)
from analytics import run_productivity_analysis


def display_menu():
    print("\n==============================================")
    print("   PYTHON PRODUCTIVITY MANAGEMENT SYSTEM")
    print("==============================================")
    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Update Task Status")
    print("4. Delete Task")
    print("5. Search Tasks")
    print("6. Analyze Productivity & Generate Charts")
    print("7. Exit")
    print("==============================================")


def main():
    initialize_storage()
    while True:
        display_menu()
        try:
            choice = input("Select an option (1-7): ").strip()
            if choice == "1":
                add_task()
            elif choice == "2":
                view_tasks()
            elif choice == "3":
                update_task()
            elif choice == "4":
                delete_task()
            elif choice == "5":
                search_tasks()
            elif choice == "6":
                run_productivity_analysis()
            elif choice == "7":
                print("Exiting Productivity Management System. Goodbye!")
                break
            else:
                print("[Invalid Choice] Please enter a number between 1 and 7.")
        except KeyboardInterrupt:
            print("\nProgram interrupted by user. Exiting safely...")
            break
        except Exception as e:
            print(f"[Unexpected Error] {e}")


if __name__ == "__main__":
    main()
