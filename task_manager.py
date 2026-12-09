import csv
import os
from datetime import datetime

FILE_NAME = "tasks_data.csv"
HEADERS = ["task_id", "title", "category", "priority", "status", "hours_spent", "date"]
VALID_PRIORITIES = ["High", "Medium", "Low"]
VALID_STATUSES = ["Pending", "Completed"]


def initialize_storage():
    """Creates the CSV file with headers if it does not exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)


def load_tasks():
    """Reads all tasks from the CSV file and returns a list of dictionaries."""
    initialize_storage()
    tasks = []
    try:
        with open(FILE_NAME, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tasks.append(row)
    except Exception as e:
        print(f"[Error] Could not read file: {e}")
    return tasks


def save_tasks(tasks):
    """Writes the list of task dictionaries back to the CSV file."""
    try:
        with open(FILE_NAME, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=HEADERS)
            writer.writeheader()
            writer.writerows(tasks)
    except Exception as e:
        print(f"[Error] Could not save data: {e}")


def generate_next_id(tasks):
    """Generates a unique integer task ID."""
    if not tasks:
        return 101
    existing_ids = [int(t["task_id"]) for t in tasks if t["task_id"].isdigit()]
    return max(existing_ids) + 1 if existing_ids else 101


def add_task():
    """Adds a new task with input validation."""
    tasks = load_tasks()
    title = input("Enter task title: ").strip()
    if not title:
        print("[Invalid Input] Task title cannot be empty.")
        return

    category = input("Enter category (Academics/Coding/Projects/Health/Personal): ").strip() or "General"
    priority = input("Enter priority (High/Medium/Low): ").strip().capitalize()
    if priority not in VALID_PRIORITIES:
        print("[Warning] Invalid priority entered. Defaulting to 'Medium'.")
        priority = "Medium"

    try:
        hours = float(input("Enter estimated/spent hours (e.g., 1.5): ").strip())
        if hours < 0:
            raise ValueError("Hours cannot be negative.")
    except ValueError as ve:
        print(f"[Invalid Input] {ve}. Setting hours to 1.0.")
        hours = 1.0

    new_task = {
        "task_id": str(generate_next_id(tasks)),
        "title": title,
        "category": category,
        "priority": priority,
        "status": "Pending",
        "hours_spent": str(hours),
        "date": datetime.now().strftime("%Y-%m-%d")
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"[Success] Task '{title}' added with ID {new_task['task_id']}.")


def view_tasks(task_list=None):
    """Displays tasks in a clean formatted table."""
    tasks = task_list if task_list is not None else load_tasks()
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n" + "=" * 85)
    print(f"{'ID':<6} {'Title':<32} {'Category':<12} {'Priority':<10} {'Status':<11} {'Hours':<6}")
    print("=" * 85)
    for t in tasks:
        print(f"{t['task_id']:<6} {t['title'][:30]:<32} {t['category']:<12} {t['priority']:<10} {t['status']:<11} {t['hours_spent']:<6}")
    print("=" * 85)


def update_task():
    """Updates the status or priority of an existing task by ID."""
    tasks = load_tasks()
    view_tasks(tasks)
    task_id = input("Enter Task ID to update: ").strip()

    for t in tasks:
        if t["task_id"] == task_id:
            new_status = input("Enter new status (Pending/Completed): ").strip().capitalize()
            if new_status in VALID_STATUSES:
                t["status"] = new_status
                save_tasks(tasks)
                print(f"[Success] Task ID {task_id} updated to '{new_status}'.")
            else:
                print("[Invalid Input] Status must be 'Pending' or 'Completed'.")
            return
    print(f"[Not Found] No task found with ID {task_id}.")


def delete_task():
    """Deletes a task record by its ID."""
    tasks = load_tasks()
    view_tasks(tasks)
    task_id = input("Enter Task ID to delete: ").strip()

    updated_tasks = [t for t in tasks if t["task_id"] != task_id]
    if len(updated_tasks) == len(tasks):
        print(f"[Not Found] Task ID {task_id} does not exist.")
    else:
        save_tasks(updated_tasks)
        print(f"[Success] Task ID {task_id} deleted successfully.")


def search_tasks():
    """Searches tasks by keyword in title or category."""
    tasks = load_tasks()
    keyword = input("Enter keyword or category to search: ").strip().lower()
    if not keyword:
        print("[Invalid Input] Search keyword cannot be empty.")
        return

    matches = [
        t for t in tasks
        if keyword in t["title"].lower() or keyword in t["category"].lower()
    ]
    view_tasks(matches)
