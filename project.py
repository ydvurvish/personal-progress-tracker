import os
import csv
from datetime import date
from tabulate import tabulate


TASK_FILE = "tasks.csv"
PROGRESS_FILE = "progress.csv"


def main():
    print("\n--- Personal Progress Tracker ---\n")
    print("1. View all tasks")
    print("2. Add a new task")
    print("3. Remove an existing task")
    print("4. Nightly log")
    print("5. View progress")
    print("0. Exit\n")

    choice = input("Select an option: ").strip()
    print()

    match choice:
        case "1":
            view_tasks()
        case "2":
            add_task()
        case "3":
            remove_task()
        case "4":
            nightly_log()
        case "5":
            view_progress()
        case "0":
            print("Goodbye!")
        case _:
            print("Invalid selection!")


def view_tasks():
    if not os.path.exists(TASK_FILE):
        print("No task found!")
        return
    
    tasks = []
    with open(TASK_FILE, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            tasks.append(row)

    for i, task in enumerate(tasks):
        print(f"{i+1}. {task['task']} ({task['category']})")


def add_task():
    task_name = input("Task: ").strip().capitalize()
    category_name = input("Category: ").strip().capitalize()

    file_exists = os.path.exists(TASK_FILE)

    with open(TASK_FILE, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["task", "category"])
        if not file_exists:
            writer.writeheader()
        writer.writerow({"task": task_name, "category": category_name})

    print(f"Task added: {task_name}")


def remove_task():
    if not os.path.exists(TASK_FILE):
        print("No task found!")
        return
    
    tasks = []
    with open(TASK_FILE, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            tasks.append(row)

    for i, task in enumerate(tasks):
        print(f"{i+1}. {task['task']} ({task['category']})")

    try:
        choice = int(input("\nSelect which task should be removed: "))
        removed = tasks.pop(choice - 1)

        with open(TASK_FILE, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["task", "category"])
            writer.writeheader()
            writer.writerows(tasks)

        print(f"Task removed: {removed['task']}")

    except (ValueError, IndexError):
        print("Invalid selection!")


def nightly_log():
    if not os.path.exists(TASK_FILE):
        print("No task found!")
        return
    
    today = date.today().strftime("%Y-%m-%d")

    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['date'] == today:
                    print("You have already logged your progress for today!")
                    return
   
    daily = []
    with open(TASK_FILE, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            done = input(f"Did you '{row['task']}'? (y/n): ").strip().lower()
            if done == "y":
                status = 1
            else:
                status = 0
            daily.append({"date": today, "task": row['task'], "category": row['category'], "status": status})
    
    file_exists = os.path.exists(PROGRESS_FILE)
    with open(PROGRESS_FILE, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "task", "category", "status"])
        if not file_exists:
            writer.writeheader()
        writer.writerows(daily)

    print("\nLog complete!")


def view_progress():
    if not os.path.exists(PROGRESS_FILE):
        print("No logs found!")
        return
    
    data = []
    with open(PROGRESS_FILE, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)

    category_score = category_completion_rate(data)
    overall = overall_completion_rate(data)
    daily = daily_average(data)

    table = []
    for category, score in category_score.items():
        table.append([category, f"{score:.1f}%"])
    print(tabulate(table, headers=["Category", "Completion Rate"], tablefmt="grid"))

    print(f"Overall Completion Rate: {overall:.1f}%")
    print(f"On average, you are doing {daily:.2f} tasks/day")


def category_completion_rate(data):
    categories = {}
    for row in data:
        cat = row['category']
        if cat not in categories:
            categories[cat] = {'total': 0, 'completed': 0}
        categories[cat]['total'] += 1
        categories[cat]['completed'] += int(row['status'])

    results = {}
    for cat, val in categories.items():
        percent = (val['completed'] / val['total']) * 100
        results[cat] = percent

    return results


def overall_completion_rate(data):
    if not data:
        return 0.0
    
    completed = 0
    for row in data:
        if int(row['status']) == 1:
            completed += 1
    return (completed / len(data)) * 100


def daily_average(data):
    if not data:
        return 0.0
    
    unique = set()
    completed = 0
    for row in data:
        unique.add(row['date'])
        if int(row['status']) == 1:
            completed += 1
    return completed / len(unique)


if __name__ == "__main__":
    main()
