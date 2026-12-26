import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the local JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return []


def save_tasks(tasks):
    """Save tasks to the local JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def add_task(title, priority="Medium"):
    """Add a new task with a timestamp and priority level."""
    tasks = load_tasks()
    new_task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "priority": priority.capitalize(),
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"[+] Added: '{new_task['title']}' (Priority: {new_task['priority']})")


def list_tasks():
    """Display all saved tasks cleanly."""
    tasks = load_tasks()
    if not tasks:
        print("\nNo tasks found. Add one to get started!\n")
        return

    print("\n--- YOUR TASK LIST ---")
    for task in tasks:
        status = "DONE" if task["completed"] else "TODO"
        print(
            f"{task['id']}. [{status}] {task['title']} "
            f"| Priority: {task['priority']} | Added: {task['created_at']}"
        )
    print("----------------------\n")


def complete_task(task_id):
    """Mark a task as completed by its ID."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"[✓] Marked task #{task_id} as completed.")
            return
    print(f"[!] Task #{task_id} not found.")


def delete_task(task_id):
    """Delete a task and re-index remaining task IDs."""
    tasks = load_tasks()
    updated_tasks = [t for t in tasks if t["id"] != task_id]
    if len(updated_tasks) == len(tasks):
        print(f"[!] Task #{task_id} not found.")
        return

    for index, task in enumerate(updated_tasks, start=1):
        task["id"] = index

    save_tasks(updated_tasks)
    print(f"[-] Deleted task #{task_id}.")


def main():
    while True:
        print("\n=== TaskMaster CLI ===")
        print("1. View all tasks")
        print("2. Add a new task")
        print("3. Complete a task")
        print("4. Delete a task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            list_tasks()
        elif choice == "2":
            title = input("Enter task description: ")
            if not title.strip():
                print("[!] Task description cannot be empty.")
                continue
            priority = input("Priority (Low / Medium / High) [Medium]: ").strip()
            if priority.lower() not in {"low", "medium", "high"}:
                priority = "Medium"
            add_task(title, priority)
        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to complete: "))
                complete_task(task_id)
            except ValueError:
                print("[!] Please enter a valid number.")
        elif choice == "4":
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task(task_id)
            except ValueError:
                print("[!] Please enter a valid number.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("[!] Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
